# Digibass — 2026 prototype

AI-assisted independent reference design for José Manuel García López's interactive music technology portfolio. This prototype explores accelerometer-driven bass synthesis using simulated three-axis sensor samples. It is not a verified port of the historical Digibass instrument.

The controller maps normalized X acceleration to a quantized minor-pentatonic pitch, Y to amplitude and Z to harmonic brightness. A phase-continuous oscillator and smoothed controls render mono audio offline.

Install with `pip install -r requirements.txt`. Run `python -m unittest -v` for tests and `python demo.py` for a synthetic gesture-driven WAV. Sensor rows represent equally spaced samples at the specified control rate, with each axis in normalized units [-1,1]. 

Limitations: no physical sensor calibration, serial/MIDI/OSC integration, live audio, or hardware validation. The gesture mapping is a new design choice, not a claim about the original instrument. Author review remains pending.

## Validation

The unit tests in this folder run in [continuous integration](../../../.github/workflows/ci.yml) on every push; the demo output is also rendered there and checked with [`tools/media-qa`](../../../tools/media-qa) (format, clipping, DC offset, dropouts).

## Historical source

Original coursework this prototype is based on (a group project): [`accelerometer/`](../../../archive/T2-2009-10/linguaggi-di-programmazione/accelerometer/). See the [archive](../../../archive) for context.
