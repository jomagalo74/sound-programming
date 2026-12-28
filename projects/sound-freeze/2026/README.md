# Sound Freeze — 2026 prototype

AI-assisted independent offline reference implementation for José Manuel García López's sound programming portfolio. It provides two distinct freeze techniques: repeated windowed waveform grains and stationary spectral magnitudes with phase advancement estimated from adjacent analysis frames. It is not a verified port of the historical Pure Data work.

Install with `pip install -r requirements.txt`. Run `python -m unittest -v`. Call `freeze(signal, sample_rate, position, duration, mode="spectral")`, where position and duration are in seconds. The alternative mode is "granular". Run `python demo.py` to generate synthetic examples.

Limitations: mono, offline, fixed freeze position, no live capture or transient preservation. Spectral phase estimation may produce artifacts for complex signals. Output is not peak-normalized. Tests are included but not executed in this publication session. Historical comparison and author review remain pending.
