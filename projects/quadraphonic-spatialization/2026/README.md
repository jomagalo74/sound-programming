# Quadraphonic Spatialization — 2026 prototype

AI-assisted modern reference implementation inspired by José Manuel García López's historical Pure Data spatialization work. This is a new design, not a verified port of the original patch.

A mono signal is distributed among four speakers using adjacent-pair constant-power panning. Channel order: front left, front right, rear right, rear left. Angle 0 degrees points forward, 90 right, 180 rear, 270 left. Speaker angles are 315, 45, 135 and 225 degrees respectively.

## Usage

Install dependencies with `pip install -r requirements.txt`. Run `python -m unittest -v`. Call `spatialize(signal, azimuth)` with a scalar angle or one angle per sample. The returned array has shape (samples, 4). The example command `python demo.py` writes a four-channel PCM WAV at 48 kHz using a synthetic tone rotating around the listener.

## Limitations

Offline amplitude panning only; no room correction, distance model, HRTF, real-time interface or speaker calibration. WAV channel order is defined by this project, not guaranteed by playback software. Tests are included but have not been executed in this publication session. Historical source attribution and runtime comparison remain pending.
