# Phase Vocoder — 2026 prototype

AI-assisted new offline reference implementation for José Manuel García López's sound programming portfolio, inspired by historical computer music studies. Not a verified port of an original patch.

Uses Hann-window STFT, fractional analysis-frame interpolation, unwrapped phase increments and normalized inverse STFT to stretch mono audio without intentionally changing pitch.

## Usage
Install with `pip install -r requirements.txt`; run `python -m unittest -v`. Call `stretch(signal, factor, n_fft=2048, hop=512)`. Factor 2 doubles duration; 0.5 halves it. Run `python demo.py` to generate synthetic original and stretched WAV files.

## Limitations
Offline, mono, constant stretch factor. No transient preservation, phase locking, formant correction or real-time processing. Percussive material may smear. Author review remains pending.

## Validation

The unit tests in this folder run in [continuous integration](../../../.github/workflows/ci.yml) on every push; the demo output is also rendered there and checked with [`tools/media-qa`](../../../tools/media-qa) (format, clipping, DC offset, dropouts).

## Historical source

Original coursework this prototype is based on: [`pvoc_inside.maxpat`](../../../archive/T3-2010-11/informatica-3/studio/pvoc_inside.maxpat), [`pvoc_outside.maxpat`](../../../archive/T3-2010-11/informatica-3/studio/pvoc_outside.maxpat). See the [archive](../../../archive) for context.
