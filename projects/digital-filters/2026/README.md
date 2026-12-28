# Digital Filter Collection — 2026 prototype

AI-assisted independent DSP reference implementation for José Manuel García López's sound programming portfolio. Provides Butterworth lowpass, highpass, bandpass and bandstop filters in second-order sections, plus peaking EQ and frequency-response analysis.

Install with `pip install -r requirements.txt`. Run `python -m unittest -v` and `python demo.py`. Use `design(kind, cutoff, sample_rate, order=4)`, `peaking(frequency, gain_db, q, sample_rate)`, `apply(signal, sos)` and `response(sos, sample_rate)`. Cutoffs are in Hz; band filters require two increasing frequencies. Response returns frequency in Hz and complex gain.

Offline causal filtering with zero initial state; no streaming state, GUI, automatic gain compensation or limiter. The new design is not a verified port of historical patches. Tests have not been executed in this publication session. Historical comparison and author review remain pending.
