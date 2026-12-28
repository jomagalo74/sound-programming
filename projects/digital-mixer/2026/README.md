# Digital Mixer 2026 — reference prototype

AI-assisted Python reimplementation inspired by José Manuel García López's 2011 Pure Data coursework at the Conservatorio di Firenze. Offline reference engine, not a faithful numerical port or real-time mixer.

## Run

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m unittest -v
```

Equal-length mono inputs, configurable gain and constant-power pan, mute/solo, two pre-fader post-EQ auxiliary buses, stereo output and peak/RMS/overload diagnostics. EQ uses dry-plus-filter stages, not calibrated parametric shelves. Six tests passed locally, including checks at 44.1, 48 and 96 kHz. No GUI, live input, streaming state, limiter or granular synthesis. Original patches have not been runtime validated; attribution review is pending. AI-assisted implementation awaits José's review.
