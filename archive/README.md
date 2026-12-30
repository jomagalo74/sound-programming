# Original coursework archive (2008–2011)

Max/MSP and Pure Data patches written by José Manuel García López during the three-year
**Music and New Technologies** programme (*Musica e Nuove Tecnologie*) at the Conservatorio
"Luigi Cherubini", Florence. They are published as historical source material: the 2026
Python projects in [`../projects`](../projects) are new reference implementations inspired by them.

132 patches: 82 Pure Data, 48 Max (`.maxpat`) and 2 legacy binary Max (`.pat`).
A machine-generated object inventory for every file is in [INVENTORY.md](INVENTORY.md).

| Year | Course | Folder | Patches | Highlights |
| --- | --- | --- | ---: | --- |
| T1 2008–09 | Informatica I | [`T1-2008-09/informatica-1`](T1-2008-09/informatica-1) | 5 | First Max studies, aleatoric pianist, exam of 13 July 2009 (noise gate with band-pass filter) |
| T2 2009–10 | Elaborazione numerica I | [`T2-2009-10/elaborazione-numerica-1`](T2-2009-10/elaborazione-numerica-1) | 43 | Pd fundamentals, additive synthesis, aleatoric melodies, delay/feedback, sound freeze, sample scratching |
| T2 2009–10 | Informatica musicale II | [`T2-2009-10/informatica-musicale-2`](T2-2009-10/informatica-musicale-2) | 25 | FIR/IIR, one-pole, biquad, all-pass, comb and flanger filters built from delay lines in MSP; AM/FM studies |
| T2 2009–10 | Composizione II | [`T2-2009-10/composizione-2`](T2-2009-10/composizione-2) | 1 | Parametric band-pass patch |
| T2 2009–10 | Linguaggi di programmazione | [`T2-2009-10/linguaggi-di-programmazione`](T2-2009-10/linguaggi-di-programmazione) | 18 | **Digibass**: Arduino accelerometer controller driving a Pd synth and mixer; looping sampler for live performance |
| T3 2010–11 | Elaborazione numerica II | [`T3-2010-11/elaborazione-numerica-2`](T3-2010-11/elaborazione-numerica-2) | 22 | **Exam project**: modular Pd mixer (channel strips, 3-band EQ, mute/solo, pan, master), granular sampler and four-speaker spatialization (group work) |
| T3 2010–11 | Informatica III | [`T3-2010-11/informatica-3`](T3-2010-11/informatica-3) | 17 | Spectral processing in MSP: FFT filtering, windowing, phase vocoder, channel vocoder, harmonizer, sample-and-hold |
| T3 2010–11 | Composizione 3 | [`T3-2010-11/composizione-3`](T3-2010-11/composizione-3) | 1 | Convolution of rhythmic material with noise |

## Relation to the 2026 Python projects

| Python project | Historical source in this archive |
| --- | --- |
| [Digital filters](../projects/digital-filters/2026) | `T2-2009-10/informatica-musicale-2/filters/`, `…/studio/FIR.maxpat`, `IIR*.maxpat` |
| [Sound freeze](../projects/sound-freeze/2026) | `T2-2009-10/elaborazione-numerica-1/studio/003_garcia_freeze*.pd`, `Freeze sonoro.pd` |
| [Digibass](../projects/digibass/2026) | `T2-2009-10/linguaggi-di-programmazione/accelerometer/` |
| [Digital mixer](../projects/digital-mixer/2026) | `T3-2010-11/elaborazione-numerica-2/Mixer.pd`, `…/exam/02-Garcia_Mixer.pd` and its channel, EQ, mute/solo, pan and master abstractions |
| [Granular synthesis](../projects/granular-synthesis/2026) | `T3-2010-11/elaborazione-numerica-2/exam/synth.pd` |
| [Quadraphonic spatialization](../projects/quadraphonic-spatialization/2026) | `T3-2010-11/elaborazione-numerica-2/exam/01_Garcia_Spazializzazione 4 casse.pd`, `…/studio/spazializzazionejm.pd` |
| [Phase vocoder](../projects/phase-vocoder/2026) | `T3-2010-11/informatica-3/studio/pvoc_inside.maxpat`, `pvoc_outside.maxpat`, `pvocx.maxpat` |
| [Channel vocoder](../projects/channel-vocoder/2026) | `T3-2010-11/informatica-3/studio/Channel Vocoder.maxpat`, `vocx.maxpat` |

The Python code is not a numerical port: it was redesigned with configurable sample rates,
explicit parameters and automated tests. Static inspection of the originals (see INVENTORY.md)
is what documents the differences, for example the hard-coded 44.1 kHz scaling found in several
Pd patches.

## What was selected and changed

- Only the author's own study and exam folders are included, plus the group work he took
  part in (marked below). Teachers' lesson patches and classmates' own exam patches present in
  the personal archive were left out. The `studio` folders are personal studies and experiments
  written while learning each topic.
- Files are byte-for-byte copies, with one exception: in 17 Pure Data files the sample data that Pd
  saves inside arrays (`#A` records: recorded or loaded audio, up to 800 KB per file) was removed.
  Array definitions remain, so the patches still open; the tables start empty and must be refilled
  (record or load a sound) before playback.
- macOS resource-fork files (`._*`, `.DS_Store`) were dropped.

### Provenance notes

These files are included but are not entirely individual original work:

| File | Note |
| --- | --- |
| `T2-2009-10/elaborazione-numerica-1/studio/008_garcia_alien.pd` | adapted from a Johannes Kreidler pd-tutorial example (credited in the patch) |
| `T2-2009-10/elaborazione-numerica-1/studio/scratch osc.pd` | adapted from a Johannes Kreidler pd-tutorial example (credited in the patch) |
| `T2-2009-10/elaborazione-numerica-1/studio/accordo variabile nel tempo.pd` | adapted from a Johannes Kreidler pd-tutorial example (credited in the patch) |
| `T2-2009-10/informatica-musicale-2/filters/IIR_COMB.maxpat` | group exercise (classmates named in a comment) |
| `T2-2009-10/linguaggi-di-programmazione/accelerometer/digibass/syn-cz10.pd` | includes comments from Pd documentation examples |
| `T3-2010-11/informatica-3/studio/Sah.maxpat` | personal study based on the Max help file for `sah~` |
| `T3-2010-11/elaborazione-numerica-2/studio/spazializzazionejm.pd` | four-speaker spatialization: group work |
| `T3-2010-11/elaborazione-numerica-2/exam/01_Garcia_Spazializzazione 4 casse.pd` | four-speaker spatialization: group work |
| `T2-2009-10/linguaggi-di-programmazione/accelerometer/chelli.pd` | shared with a classmate |

## License

The repository's MIT License does not cover this folder. The patches are published for reference;
several are group work or adapted from tutorials (see the provenance notes above).

## Opening the patches

- Pure Data: Pd vanilla 0.5x opens all `.pd` files. Some use externals of the time
  (Gem for `scratch/scratch.pd`, OSC and serial objects for the Digibass Arduino link).
- Max: `.maxpat` files open in Max 5 and later. The two `.pat` files use the binary format of
  Max 4 and earlier.
- None of the patches has been run again in 2026; INVENTORY.md is a static analysis only.
