# patch-inspector

Static analysis for Pure Data (`.pd`) and Max (`.maxpat`, legacy `.pat`) patches. It reads patch
files without running them and reports, per file:

- objects, messages, comments, patch cords and subpatches (nested subpatchers included);
- signal (`~`) objects and audio I/O objects (`adc~`, `dac~`, `ezdac~`, `readsf~`, …);
- local abstractions resolved from the patch's own folder;
- **unresolved objects** in Pd patches: names that are neither Pd vanilla objects nor local
  abstractions, such as externals (Gem, cyclone, OSC) or Max object names typed into Pd;
- **portability warnings**: hard-coded sample-rate literals (44100, 48000, …), signal patches
  without audio I/O, objects with no connections, unreadable files.

Legacy binary Max patches (`pmax` format, Max 4 and earlier) are recognised; only their symbol
table can be read without Max, so their counts are estimates.

No dependencies beyond the Python 3.10+ standard library.

```sh
python patch_inspector.py PATCH_OR_FOLDER ...            # Markdown table
python patch_inspector.py ../../archive --format json    # full JSON report
python patch_inspector.py ../../archive --strict         # exit 1 if any file fails to parse
python -m unittest -v
```

The [archive inventory](../../archive/INVENTORY.md) is generated with this tool, and CI fails if
it falls out of date.

## What it found in the 2008–2011 archive

Running it over the 128 archived patches surfaced real issues, not just counts:

- Max object names inside Pd patches (`cycle`, `cycle~`), which Pd cannot create;
- objects from external libraries that a plain Pd vanilla install lacks (`unsig~`, `pink~`, Gem, `sendOSC`, `comport`);
- 44.1 kHz hard-coded in sample-length and time-scaling arithmetic, which breaks at 48 kHz.

## Limitations

Static only: it does not instantiate objects, evaluate `$` arguments, follow `declare` search
paths or check Max externals against an installed Max. The Pd vanilla object list is built in
and approximate.
