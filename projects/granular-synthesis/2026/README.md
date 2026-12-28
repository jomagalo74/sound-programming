# Granular Synthesis Engine (2026)

AI-assisted offline reference implementation inspired by the 2011 Pure Data patch `T3/Elaborazione Numerica 2/Patch esame JM/synth.pd` in José Manuel García López's academic archive.

Static inspection of the historical patch identifies microphone capture, local sample and envelope tables, interpolated reads, two phase-offset grain voices, randomized positions and hard-coded 44.1 kHz scaling. This new implementation is not a numerical port: it uses configurable sample rates, Hann windows, linear interpolation, circular source addressing, seeded position jitter, pitch transposition and constant-power stereo panning.

## Usage

Install with `pip install -r requirements.txt` and run `python -m unittest -v` in this directory. Run `python demo.py` to generate `source.wav` and `granular.wav`, or listen to the [committed examples](../../../examples/granular-synthesis). Use `render(source, sample_rate, duration, grain_ms=80, density=30, semitones=0, position=.5, jitter=.1, spread=1, seed=0)`. Source is a finite mono NumPy array; output is stereo floating point. Position and jitter are fractions of source length. Density is grains per second. Spread ranges from mono center (0) to full stereo (1). Output uses overlap-weight normalization with a floor of one; no limiter is applied. When the end of the buffer cuts a grain, the output gets a fade-out of up to 10 ms to avoid a click.

## Limitations

Offline only; no live recording, GUI, anti-aliasing for upward pitch shifts, or historical patch equivalence claim. The original patch is now published in the archive with its embedded audio tables removed. AI-assisted code awaits José's review.

## Validation

The unit tests in this folder run in [continuous integration](../../../.github/workflows/ci.yml) on every push; the demo output is also rendered there and checked with [`tools/media-qa`](../../../tools/media-qa) (format, clipping, DC offset, dropouts).

## Historical source

Original coursework this prototype is based on: [`synth.pd`](../../../archive/T3-2010-11/elaborazione-numerica-2/exam/synth.pd). See the [archive](../../../archive) for context.
