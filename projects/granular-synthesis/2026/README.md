# Granular Synthesis Engine (2026)

AI-assisted offline reference implementation inspired by the 2011 Pure Data patch `T3/Elaborazione Numerica 2/Patch esame JM/synth.pd` in José Manuel García López's academic archive.

Static inspection of the historical patch identifies microphone capture, local sample and envelope tables, interpolated reads, two phase-offset grain voices, randomized positions and hard-coded 44.1 kHz scaling. This new implementation is not a numerical port: it uses configurable sample rates, Hann windows, linear interpolation, circular source addressing, seeded position jitter, pitch transposition and constant-power stereo panning.

## Usage

Install NumPy and run `python -m unittest -v` in this directory. Use `render(source, sample_rate, duration, grain_ms=80, density=30, semitones=0, position=.5, jitter=.1, spread=1, seed=0)`. Source is a finite mono NumPy array; output is stereo floating point. Position and jitter are fractions of source length. Density is grains per second. Spread ranges from mono center (0) to full stereo (1). Output uses overlap-weight normalization with a floor of one; no limiter is applied.

## Limitations

Offline only; no live recording, GUI, anti-aliasing for upward pitch shifts, or historical patch equivalence claim. Original patch is not redistributed pending attribution and embedded audio review. Tests are supplied but execution of this published revision is not yet verified. AI-assisted code awaits José's review.
