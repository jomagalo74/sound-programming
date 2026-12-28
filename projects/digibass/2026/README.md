# Digibass — 2026 prototype

AI-assisted independent reference design for José Manuel García López's interactive music technology portfolio. This prototype explores accelerometer-driven bass synthesis using simulated three-axis sensor samples. It is not a verified port of the historical Digibass instrument.

The controller maps normalized X acceleration to a quantized minor-pentatonic pitch, Y to amplitude and Z to harmonic brightness. A phase-continuous oscillator and smoothed controls render mono audio offline.

Install with `pip install -r requirements.txt`. Run `python -m unittest -v` for tests and `python demo.py` for a synthetic gesture-driven WAV. Sensor rows represent equally spaced samples at the specified control rate, with each axis in normalized units [-1,1]. 

Limitations: no physical sensor calibration, serial/MIDI/OSC integration, live audio, or hardware validation. The gesture mapping is a new design choice, not a claim about the original instrument. Tests have not been executed in this publication session. Historical comparison and author review remain pending.
