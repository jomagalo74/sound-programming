"""Reproducible technical checks for rendered audio and video files.

Audio (WAV, read with SciPy): format, non-finite samples, peak and RMS level,
clipping runs, DC offset, leading/trailing silence and the longest internal dropout.
Video (any container ffprobe understands): stream layout, frame rate, resolution,
and audio/video duration and start-time mismatch, which are common symptoms of
broken A/V synchronization in rendering pipelines.

Each check returns a dictionary of measurements plus a list of failures against
optional expectations, so it can be used from Python, from the command line or in CI.
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.io import wavfile

FULL_SCALE_RATIO = 10 ** (-0.01 / 20)  # samples within 0.01 dB of full scale count as clipped


def _db(x: float) -> float:
    return float(20 * np.log10(x)) if x > 0 else float("-inf")


def _to_float(data: np.ndarray) -> np.ndarray:
    if data.dtype.kind == "f":
        return data.astype(np.float64)
    if data.dtype == np.uint8:
        return (data.astype(np.float64) - 128) / 128
    return data.astype(np.float64) / float(np.iinfo(data.dtype).max + 1)


def _runs(mask: np.ndarray) -> np.ndarray:
    """Lengths of consecutive True runs in a 1-D boolean array."""
    if not mask.any():
        return np.zeros(0, dtype=int)
    edges = np.diff(np.concatenate(([0], mask.astype(np.int8), [0])))
    return np.flatnonzero(edges == -1) - np.flatnonzero(edges == 1)


def analyze_audio(samples: np.ndarray, rate: int, silence_db: float = -60.0,
                  clip_run: int = 3) -> dict:
    x = samples.reshape(len(samples), -1)
    finite = np.isfinite(x)
    xf = np.where(finite, x, 0.0)
    absx = np.abs(xf)
    peak = float(absx.max()) if x.size else 0.0
    rms = float(np.sqrt(np.mean(xf ** 2))) if x.size else 0.0
    clipped = absx >= FULL_SCALE_RATIO
    clip_runs = [int(r) for ch in range(x.shape[1]) for r in _runs(clipped[:, ch]) if r >= clip_run]
    loud = absx.max(axis=1) > 10 ** (silence_db / 20) if x.size else np.zeros(0, bool)
    if loud.any():
        first, last = int(np.argmax(loud)), int(len(loud) - np.argmax(loud[::-1]) - 1)
        gaps = _runs(~loud[first:last + 1])
        longest_gap = int(gaps.max()) if gaps.size else 0
    else:
        first, last, longest_gap = len(loud), -1, 0
    return {
        "sample_rate": int(rate),
        "channels": int(x.shape[1]),
        "frames": int(x.shape[0]),
        "duration_s": round(x.shape[0] / rate, 6) if rate else 0.0,
        "non_finite_samples": int((~finite).sum()),
        "peak_dbfs": round(_db(peak), 3),
        "rms_dbfs": round(_db(rms), 3),
        "clipped_runs": len(clip_runs),
        "dc_offset": [round(float(v), 6) for v in xf.mean(axis=0)] if x.size else [],
        "leading_silence_s": round(first / rate, 6),
        "trailing_silence_s": round((len(loud) - 1 - last) / rate, 6) if loud.any() else round(len(loud) / rate, 6),
        "longest_dropout_s": round(longest_gap / rate, 6),
        "is_silent": bool(not loud.any()),
    }


def check_audio_file(path: str | Path, **kwargs) -> dict:
    rate, data = wavfile.read(str(path))
    report = analyze_audio(_to_float(data), rate, **kwargs)
    report["sample_format"] = str(data.dtype)
    report["path"] = str(path)
    return report


def audio_failures(r: dict, expect_rate=None, expect_channels=None, max_peak_dbfs=-0.1,
                   max_dc=0.01, max_dropout_s=None, min_duration_s=None, allow_silent=False) -> list[str]:
    f = []
    if expect_rate and r["sample_rate"] != expect_rate:
        f.append(f"sample rate {r['sample_rate']} != expected {expect_rate}")
    if expect_channels and r["channels"] != expect_channels:
        f.append(f"channels {r['channels']} != expected {expect_channels}")
    if r["non_finite_samples"]:
        f.append(f"{r['non_finite_samples']} NaN/Inf samples")
    if r["peak_dbfs"] > max_peak_dbfs:
        f.append(f"peak {r['peak_dbfs']} dBFS exceeds {max_peak_dbfs} dBFS")
    if r["clipped_runs"]:
        f.append(f"{r['clipped_runs']} clipped run(s) at full scale")
    if any(abs(v) > max_dc for v in r["dc_offset"]):
        f.append(f"DC offset above {max_dc}: {r['dc_offset']}")
    if r["is_silent"] and not allow_silent:
        f.append("file is silent")
    if max_dropout_s is not None and r["longest_dropout_s"] > max_dropout_s:
        f.append(f"dropout of {r['longest_dropout_s']} s exceeds {max_dropout_s} s")
    if min_duration_s is not None and r["duration_s"] < min_duration_s:
        f.append(f"duration {r['duration_s']} s shorter than {min_duration_s} s")
    return f


def probe_video(path: str | Path) -> dict:
    exe = shutil.which("ffprobe")
    if not exe:
        raise RuntimeError("ffprobe not found on PATH")
    run = subprocess.run([exe, "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)],
                         capture_output=True, text=True)
    if run.returncode:
        raise ValueError(f"ffprobe: {run.stderr.strip() or 'unreadable file'}")
    info = json.loads(run.stdout)
    streams = info.get("streams", [])
    v = next((s for s in streams if s.get("codec_type") == "video"), None)
    a = next((s for s in streams if s.get("codec_type") == "audio"), None)

    def num(s, key):
        try:
            return float(s.get(key))
        except (TypeError, ValueError):
            return None

    rep = {"path": str(path), "container_duration_s": num(info.get("format", {}), "duration"),
           "video": None, "audio": None}
    if v:
        fps = Fraction(v.get("avg_frame_rate", "0/1")) if v.get("avg_frame_rate", "0/0") != "0/0" else Fraction(0)
        rep["video"] = {"codec": v.get("codec_name"), "width": v.get("width"), "height": v.get("height"),
                        "fps": round(float(fps), 3), "duration_s": num(v, "duration"),
                        "start_s": num(v, "start_time"), "pix_fmt": v.get("pix_fmt")}
    if a:
        rep["audio"] = {"codec": a.get("codec_name"), "sample_rate": int(a.get("sample_rate", 0)),
                        "channels": a.get("channels"), "duration_s": num(a, "duration"),
                        "start_s": num(a, "start_time")}
    if v and a and rep["video"]["duration_s"] is not None and rep["audio"]["duration_s"] is not None:
        rep["av_duration_delta_s"] = round(rep["audio"]["duration_s"] - rep["video"]["duration_s"], 4)
        rep["av_start_delta_s"] = round((rep["audio"]["start_s"] or 0) - (rep["video"]["start_s"] or 0), 4)
    return rep


def video_failures(r: dict, expect_fps=None, expect_size=None, require_audio=False,
                   max_av_delta_s=0.05) -> list[str]:
    f = []
    v, a = r.get("video"), r.get("audio")
    if not v:
        return ["no video stream"]
    if expect_fps and abs(v["fps"] - expect_fps) > 0.01:
        f.append(f"frame rate {v['fps']} != expected {expect_fps}")
    if expect_size and (v["width"], v["height"]) != tuple(expect_size):
        f.append(f"resolution {v['width']}x{v['height']} != expected {expect_size[0]}x{expect_size[1]}")
    if require_audio and not a:
        f.append("no audio stream")
    if "av_duration_delta_s" in r and abs(r["av_duration_delta_s"]) > max_av_delta_s:
        f.append(f"audio/video duration differ by {r['av_duration_delta_s']} s")
    if "av_start_delta_s" in r and abs(r["av_start_delta_s"]) > max_av_delta_s:
        f.append(f"audio/video start times differ by {r['av_start_delta_s']} s")
    return f


AUDIO_EXT = {".wav", ".wave"}


def _media_summary(r: dict) -> str:
    v, a = r["video"], r["audio"]
    if v:
        text = f"{v['width']}x{v['height']} @ {v['fps']} fps"
        delta = r.get("av_duration_delta_s")
        return text + (f", A/V delta {delta} s" if delta is not None else "")
    if a:
        seconds = a["duration_s"] if a["duration_s"] is not None else r["container_duration_s"]
        return f"audio only: {a['codec']}, {a['sample_rate']} Hz, {a['channels']} ch, {seconds} s"
    return "no audio or video streams"


def _check(path: str, a: argparse.Namespace) -> tuple[dict, list[str], str]:
    if Path(path).suffix.lower() in AUDIO_EXT:
        r = check_audio_file(path)
        fails = audio_failures(r, a.expect_rate, a.expect_channels, a.max_peak_dbfs,
                               max_dropout_s=a.max_dropout, allow_silent=a.allow_silent)
        return r, fails, f"{r['sample_rate']} Hz, {r['channels']} ch, {r['duration_s']} s, peak {r['peak_dbfs']} dBFS"
    r = probe_video(path)
    fails = video_failures(r, a.expect_fps, a.expect_size, a.require_audio, a.max_av_delta)
    return r, fails, _media_summary(r)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Technical QA for audio and video files.")
    ap.add_argument("files", nargs="+", help="WAV files, or video files readable by ffprobe")
    ap.add_argument("--expect-rate", type=int, help="required WAV sample rate, Hz")
    ap.add_argument("--expect-channels", type=int, help="required WAV channel count")
    ap.add_argument("--max-peak-dbfs", type=float, default=-0.1,
                    help="highest allowed WAV sample peak (default: %(default)s)")
    ap.add_argument("--max-dropout", type=float, help="longest allowed internal silence, seconds")
    ap.add_argument("--allow-silent", action="store_true", help="do not fail silent WAV files")
    ap.add_argument("--expect-fps", type=float, help="required video frame rate")
    ap.add_argument("--expect-size", type=lambda s: tuple(int(v) for v in s.lower().split("x")), help="required video resolution, WxH")
    ap.add_argument("--require-audio", action="store_true", help="fail videos without an audio stream")
    ap.add_argument("--max-av-delta", type=float, default=0.05,
                    help="largest allowed audio/video duration or start difference, seconds (default: %(default)s)")
    ap.add_argument("--json", action="store_true", help="print full JSON reports")
    a = ap.parse_args(argv)
    failed = 0
    reports = []
    for path in a.files:
        try:
            r, fails, summary = _check(path, a)
        except Exception as exc:  # one bad file fails, the rest of the batch still runs
            r = {"path": str(path), "error": f"{type(exc).__name__}: {exc}"}
            fails, summary = [r["error"]], "could not be read"
        r["failures"] = fails
        reports.append(r)
        failed += bool(fails)
        if not a.json:
            print(f"{'FAIL' if fails else 'PASS'}  {path}  ({summary})")
            for msg in fails:
                print(f"      - {msg}")
    if a.json:
        print(json.dumps(reports, indent=1))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
