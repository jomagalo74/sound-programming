# Python Audio Validation Toolkit — 2026 prototype

AI-assisted independent reference tool for José Manuel García López's audio and AI evaluation portfolio. Analyzes WAV files and produces reproducible JSON reports: sample rate, channels, duration, sample peak, RMS, full-scale sample fraction, DC offset, quiet-frame fraction and spectral centroid per channel. Optional expected sample rate and channel count produce explicit format checks.

Install with `pip install -r requirements.txt`. Run `python -m unittest -v`. CLI: `python validate_audio.py input.wav --sample-rate 48000 --channels 2 --output report.json`. Exit code 1 indicates a format mismatch; 2 indicates unreadable or invalid input.

Metrics are descriptive, not a perceptual quality score. Full-scale samples indicate potential clipping, not proof of clipping; sample peak is not true peak, RMS is not LUFS, and quiet frames use a fixed threshold. Supports WAV PCM and floating-point samples, not arbitrary codecs. Author review remains pending.

## Validation

The unit tests in this folder run in [continuous integration](../../../.github/workflows/ci.yml) on every push.
