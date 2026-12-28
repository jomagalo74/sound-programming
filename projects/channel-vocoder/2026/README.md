# Channel Vocoder — 2026 prototype

AI-assisted new reference implementation for the sound programming portfolio of José Manuel García López. Inspired by the historical computer music coursework; not a verified port of an original patch.

A bank of Butterworth bandpass filters separates a mono modulator and carrier into logarithmically spaced bands. Rectification and low-pass smoothing extract the modulator envelopes, which control the corresponding carrier bands. The outputs are summed without automatic normalization or clipping.

## Usage

Install dependencies with `pip install -r requirements.txt`, then run `python -m unittest -v`. Call `vocode(modulator, carrier, sample_rate)` with equal-length mono arrays. The optional `bands`, `low`, `high` and `envelope_hz` parameters control spectral resolution and envelope tracking. `python demo.py` generates a synthetic demonstration WAV at 48 kHz.

## Limitations

Offline causal processing with filter startup transients; no live interface, unvoiced excitation detector, calibrated filter-bank reconstruction or limiter. Author review remains pending. AI-assisted implementation awaits José's review.

## Validation

The unit tests in this folder run in [continuous integration](../../../.github/workflows/ci.yml) on every push; the demo output is also rendered there and checked with [`tools/media-qa`](../../../tools/media-qa) (format, clipping, DC offset, dropouts).

## Historical source

Original coursework this prototype is based on: [`Channel Vocoder.maxpat`](../../../archive/T3-2010-11/informatica-3/studio/Channel%20Vocoder.maxpat). See the [archive](../../../archive) for context.
