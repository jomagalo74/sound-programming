"""Static inspector for Pure Data (.pd) and Max (.maxpat, legacy .pat) patches.

Parses patch files without running them and reports object inventories,
signal-processing content, connections, subpatches, local abstractions,
unresolved objects and portability warnings such as hard-coded sample rates.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from dataclasses import asdict, dataclass, field
from pathlib import Path

# Checked against the class names registered in the Pure Data 0.57 source. "cnv", "hdl" and "vdl"
# are native GUI names; "graph" is the box Pd saves around arrays.
PD_VANILLA = set("""
abs abs~ adc~ append array atan atan2 bang bang~ bendin bendout biquad~ block~ bng bob~ bonk~ bp~
catch~ change clip clip~ clone cos cos~ cpole~ cputime ctlin ctlout czero~ czero_rev~ dac~ dbtopow
dbtopow~ dbtorms dbtorms~ declare del delay delread~ delread4~ delwrite~ div drawnumber env~ exp exp~
expr expr~ fexpr~ f float framp~ fft~ file filledcurve filledpolygon fiddle~ ftom ftom~ get getsize gatom hip~
hradio hsl hslider i ifft~ inlet inlet~ int key keyname keyup line line~ list loadbang log log~ lop~
makefilename makenote max max~ metro midiin midiout min min~ mod moses mtof mtof~ namecanvas netreceive
netsend noise~ notein noteout nbx osc~ outlet outlet~ openpanel pack pd pgmin pgmout phasor~ pipe plot
pointer poly polytouchin pow pow~ powtodb powtodb~ print q8_rsqrt~ q8_sqrt~ qlist random readsf~ realtime
receive receive~ r r~ rfft~ rifft~ rmstodb rmstodb~ route rpole~ rsqrt~ rzero~ rzero_rev~ s s~ samphold~
samplerate~ savepanel select sel send send~ set setsize sig~ sigmund~ snapshot~ soundfiler spigot sqrt
sqrt~ struct swap switch~ symbol sysexin t tabosc4~ tabplay~ tabread tabread~ tabread4~ tabreceive~
tabsend~ tabwrite tabwrite~ table tan tgl text textfile threshold~ throw~ timer toggle touchin touchout
trigger unpack until value v vcf~ vd~ vline~ vradio vsl vslider vsnapshot~ vu wrap wrap~ writesf~
cnv hdl vdl rdb radiobut radiobutton my_canvas my_numbox
b graph tabread4 stripnote polytouchout midirealtimein sin print~ slop~ lrshift~ loop~ pd~ pique savestate
pdcontrol trace bag choice fudiformat fudiparse oscformat oscparse drawcurve drawpolygon drawsymbol drawtext
element scalar stdout
+ - * / ** == != > < >= <= & && | || % << >> +~ -~ *~ /~ >~ <~ ==~ !=~
""".split())

DSP_RATE_LITERALS = {"22050", "32000", "44100", "48000", "88200", "96000"}


@dataclass
class Report:
    path: str
    format: str
    objects: int = 0
    messages: int = 0
    comments: int = 0
    connections: int = 0
    subpatches: int = 0
    signal_objects: int = 0
    audio_io: list[str] = field(default_factory=list)
    top_objects: list[tuple[str, int]] = field(default_factory=list)
    abstractions: list[str] = field(default_factory=list)
    unresolved: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    error: str | None = None


def _records(text: str) -> list[str]:
    """Split Pd/legacy-Max text into records terminated by unescaped semicolons."""
    out, buf = [], []
    i = 0
    while i < len(text):
        c = text[i]
        if c == "\\" and i + 1 < len(text):
            buf.append(text[i:i + 2]); i += 2; continue
        if c == ";":
            out.append(" ".join("".join(buf).split())); buf = []
        else:
            buf.append(c)
        i += 1
    if "".join(buf).strip():
        out.append(" ".join("".join(buf).split()))
    return out


def _finish(rep: Report, names: Counter, args_seen: list[str], local: set[str], known: set[str] | None):
    rep.objects = sum(names.values())
    rep.signal_objects = sum(n for k, n in names.items() if k.endswith("~"))
    rep.audio_io = sorted(k for k in names if k in {"adc~", "dac~", "ezadc~", "ezdac~", "readsf~", "writesf~", "sfplay~", "sfrecord~"})
    rep.top_objects = names.most_common(8)
    rep.abstractions = sorted(k for k in names if k in local)
    if known is not None:
        rep.unresolved = sorted(k for k in names if k not in known and k not in local
                                and not re.fullmatch(r"-?[\d.]+", k) and not k.lstrip("\\").startswith("$"))
    rates = sorted({a for a in args_seen if a in DSP_RATE_LITERALS})
    if rates:
        rep.warnings.append("hard-coded sample-rate literal(s): " + ", ".join(rates))
    if rep.signal_objects and not rep.audio_io and not rep.abstractions and rep.subpatches == 0:
        rep.warnings.append("signal objects without audio I/O (may be an abstraction or analysis-only patch)")
    if rep.objects and rep.connections == 0:
        rep.warnings.append("objects present but no connections")


def inspect_pd(path: Path, text: str) -> Report:
    rep = Report(str(path), "pd")
    local = {p.stem for p in path.parent.glob("*.pd")}
    names, args_seen, depth = Counter(), [], 0
    for rec in _records(text):
        tok = rec.split(" ")
        if not tok or len(tok) < 2:
            continue
        head = tok[0] + " " + tok[1]
        if head == "#N canvas":
            depth += 1
            if depth > 1:
                rep.subpatches += 1
        elif head == "#X restore":
            depth -= 1
            if len(tok) > 4:
                names[tok[4]] += 1          # the subpatch box itself, usually "pd"
        elif head == "#X obj" and len(tok) > 4:
            names[tok[4]] += 1; args_seen.extend(tok[5:])
        elif head == "#X msg":
            rep.messages += 1; args_seen.extend(tok[4:])
        elif head == "#X text":
            rep.comments += 1
        elif head == "#X connect":
            rep.connections += 1
        elif head == "#X array":
            names["array"] += 1
    _finish(rep, names, args_seen, local, PD_VANILLA)
    return rep


def _walk_max(patcher: dict, rep: Report, names: Counter, args_seen: list[str]):
    rep.connections += len(patcher.get("lines", []))
    for b in patcher.get("boxes", []):
        box = b.get("box", {})
        cls = box.get("maxclass", "")
        text = str(box.get("text", ""))
        if cls == "newobj" and text:
            parts = text.split()
            names[parts[0]] += 1; args_seen.extend(parts[1:])
        elif cls == "message":
            rep.messages += 1; args_seen.extend(text.split())
        elif cls == "comment":
            rep.comments += 1
        elif cls:
            names[cls] += 1
        if isinstance(box.get("patcher"), dict):
            rep.subpatches += 1
            _walk_max(box["patcher"], rep, names, args_seen)


def inspect_maxpat(path: Path, text: str) -> Report:
    rep = Report(str(path), "maxpat")
    data = json.loads(text)
    names, args_seen = Counter(), []
    _walk_max(data.get("patcher", {}), rep, names, args_seen)
    local = {p.stem for p in path.parent.glob("*.maxpat")} | {p.stem for p in path.parent.glob("*.pat")}
    _finish(rep, names, args_seen, local, None)
    return rep


def inspect_pat(path: Path, text: str) -> Report:
    rep = Report(str(path), "pat")
    names, args_seen, depth = Counter(), [], 0
    for rec in _records(text):
        tok = rec.split(" ")
        if len(tok) < 2:
            continue
        head = tok[0] + " " + tok[1]
        if head == "#N vpatcher":
            depth += 1
            if depth > 1:
                rep.subpatches += 1
        elif head == "#P pop":
            depth -= 1
        elif head == "#P newex" and len(tok) > 7:
            names[tok[7]] += 1; args_seen.extend(tok[8:])
        elif head == "#P message":
            rep.messages += 1
        elif head == "#P comment":
            rep.comments += 1
        elif head == "#P connect":
            rep.connections += 1
        elif head == "#P user" and len(tok) > 2:
            names[tok[2]] += 1
        elif tok[0] == "#P" and tok[1] in {"toggle", "button", "number", "flonum", "hslider", "slider"}:
            names[tok[1]] += 1
    local = {p.stem for p in path.parent.glob("*.pat")} | {p.stem for p in path.parent.glob("*.maxpat")}
    _finish(rep, names, args_seen, local, None)
    return rep


def inspect_pmax(path: Path, raw: bytes) -> Report:
    """Legacy binary Max patch ("pmax"). Only its symbol table is readable without Max."""
    rep = Report(str(path), "pat-binary")
    symbols = {s.decode("latin-1") for s in re.findall(rb"[\x20-\x7e]{2,}(?=\x00)", raw)}
    sig = sorted(s for s in symbols if re.fullmatch(r"[a-z][\w.]*~", s))
    rep.signal_objects = len(sig)
    rep.audio_io = sorted(s for s in sig if s in {"adc~", "dac~", "ezadc~", "ezdac~", "sfplay~", "sfrecord~"})
    rep.top_objects = [(s, 1) for s in sig[:8]]
    rep.warnings.append("binary legacy Max format: counts are estimated from the symbol table; "
                        "open and re-save in Max to convert to .maxpat")
    return rep


def inspect(path: str | Path) -> Report:
    path = Path(path)
    try:
        raw = path.read_bytes()
        if path.suffix == ".pat" and raw[4:8] == b"pmax":
            return inspect_pmax(path, raw)
        text = raw.decode("utf-8", errors="replace")
        if path.suffix == ".pd":
            return inspect_pd(path, text)
        if path.suffix == ".maxpat":
            return inspect_maxpat(path, text)
        if path.suffix == ".pat":
            return inspect_pat(path, text)
        raise ValueError(f"unsupported file type: {path.suffix}")
    except Exception as exc:  # report, never crash a batch run
        return Report(str(path), path.suffix.lstrip("."), error=f"{type(exc).__name__}: {exc}")


def collect(paths: list[str]) -> list[Report]:
    files = []
    for p in map(Path, paths):
        if p.is_dir():
            files += sorted(f for f in p.rglob("*") if f.suffix in {".pd", ".maxpat", ".pat"})
        else:
            files.append(p)
    return [inspect(f) for f in files]


def to_markdown(reports: list[Report], root: Path | None = None) -> str:
    rows = ["| Patch | Format | Objects | Signal | Conn. | Sub | Audio I/O | Notes |",
            "| --- | --- | ---: | ---: | ---: | ---: | --- | --- |"]
    for r in reports:
        name = str(Path(r.path).relative_to(root)) if root else r.path
        notes = r.error or "; ".join(r.warnings + ([f"unresolved: {', '.join(r.unresolved)}"] if r.unresolved else []))
        rows.append(f"| `{name}` | {r.format} | {r.objects} | {r.signal_objects} | {r.connections} | "
                    f"{r.subpatches} | {', '.join(r.audio_io) or '—'} | {notes or '—'} |")
    return "\n".join(rows) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("paths", nargs="+", help="patch files or directories")
    ap.add_argument("--format", choices=["md", "json"], default="md")
    ap.add_argument("--root", help="make paths in the Markdown table relative to this directory")
    ap.add_argument("--strict", action="store_true", help="exit 1 if any file fails to parse")
    a = ap.parse_args(argv)
    reps = collect(a.paths)
    if a.format == "json":
        print(json.dumps([asdict(r) for r in reps], indent=1, ensure_ascii=False))
    else:
        sys.stdout.write(to_markdown(reps, Path(a.root) if a.root else None))
    return 1 if a.strict and any(r.error for r in reps) else 0


if __name__ == "__main__":
    raise SystemExit(main())
