# Digital Mixer 2026 — reference prototype

AI-assisted Python reimplementation inspired by José Manuel García López's 2011 Pure Data coursework at the Conservatorio di Firenze. Offline reference engine, not a faithful numerical port or real-time mixer.

## Run

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m unittest -v
```

Equal-length mono inputs, configurable gain and constant-power pan, mute/solo, two pre-fader post-EQ auxiliary buses, stereo output and peak/RMS/overload diagnostics. EQ uses dry-plus-filter stages, not calibrated parametric shelves. No GUI, live input, streaming state, limiter or granular synthesis. Original patches have not been run again in 2026. AI-assisted implementation awaits José's review.

## Validation

The unit tests in this folder run in [continuous integration](../../../.github/workflows/ci.yml) on every push.

## Historical source

Original coursework this prototype is based on: [`02-Garcia_Mixer.pd`](../../../archive/T3-2010-11/elaborazione-numerica-2/exam/02-Garcia_Mixer.pd), [`Mixer.pd`](../../../archive/T3-2010-11/elaborazione-numerica-2/Mixer.pd). See the [archive](../../../archive) for context.
