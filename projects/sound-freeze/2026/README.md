# Sound Freeze — 2026 prototype

AI-assisted independent offline reference implementation for José Manuel García López's sound programming portfolio. It provides two distinct freeze techniques: repeated windowed waveform grains and stationary spectral magnitudes with phase advancement estimated from adjacent analysis frames. It is not a verified port of the historical Pure Data work.

Install with `pip install -r requirements.txt`. Run `python -m unittest -v`. Call `freeze(signal, sample_rate, position, duration, mode="spectral")`, where position and duration are in seconds. The alternative mode is "granular". Run `python demo.py` to generate synthetic examples.

Limitations: mono, offline, fixed freeze position, no live capture or transient preservation. Spectral phase estimation may produce artifacts for complex signals. Output is not peak-normalized. Author review remains pending.

## Validation

The unit tests in this folder run in [continuous integration](../../../.github/workflows/ci.yml) on every push; the demo output is also rendered there and checked with [`tools/media-qa`](../../../tools/media-qa) (format, clipping, DC offset, dropouts).

## Historical source

Original coursework this prototype is based on: [`003_garcia_freeze1.pd`](../../../archive/T2-2009-10/elaborazione-numerica-1/studio/003_garcia_freeze1.pd), [`Freeze sonoro.pd`](../../../archive/T2-2009-10/elaborazione-numerica-1/studio/Freeze%20sonoro.pd). See the [archive](../../../archive) for context.
