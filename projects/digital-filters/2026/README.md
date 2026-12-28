# Digital Filter Collection — 2026 prototype

AI-assisted independent DSP reference implementation for José Manuel García López's sound programming portfolio. Provides Butterworth lowpass, highpass, bandpass and bandstop filters in second-order sections, plus peaking EQ and frequency-response analysis.

Install with `pip install -r requirements.txt`. Run `python -m unittest -v` and `python demo.py`. Use `design(kind, cutoff, sample_rate, order=4)`, `peaking(frequency, gain_db, q, sample_rate)`, `apply(signal, sos)` and `response(sos, sample_rate)`. Cutoffs are in Hz; band filters require two increasing frequencies. Response returns frequency in Hz and complex gain.

Offline causal filtering with zero initial state; no streaming state, GUI, automatic gain compensation or limiter. The new design is not a verified port of historical patches. Author review remains pending.

## Validation

The unit tests in this folder run in [continuous integration](../../../.github/workflows/ci.yml) on every push; the demo output is also rendered there and checked with [`tools/media-qa`](../../../tools/media-qa) (format, clipping, DC offset, dropouts).

## Historical source

Original coursework this prototype is based on: [`filters/`](../../../archive/T2-2009-10/informatica-musicale-2/filters/), [`FIR.maxpat`](../../../archive/T2-2009-10/informatica-musicale-2/studio/FIR.maxpat). See the [archive](../../../archive) for context.
