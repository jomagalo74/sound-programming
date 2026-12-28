# Sound Programming

[![CI](https://github.com/jomagalo74/sound-programming/actions/workflows/ci.yml/badge.svg)](https://github.com/jomagalo74/sound-programming/actions/workflows/ci.yml)

Audio programming, digital signal processing and media validation by José Manuel García López.

This repository brings together three things:

1. **[archive/](archive)**: 132 original Max/MSP and Pure Data patches from my Music and New
   Technologies degree at the Conservatorio "Luigi Cherubini" in Florence (2008–2011).
2. **[projects/](projects)**: 2026 Python reference implementations of the techniques in those
   patches, each with unit tests and, where useful, a demo that renders audio.
3. **[tools/](tools)**: media tooling used to check both of the above: a static analyzer for
   Pd/Max patches and a pass/fail QA gate for rendered audio and video.

Everything runs in [continuous integration](.github/workflows/ci.yml) on every push: all test
suites, every demo render, media QA on the rendered files, and a check that the archive
inventory matches the patches.

## Tools

| Tool | What it does |
| --- | --- |
| [patch-inspector](tools/patch-inspector) | Parses `.pd`, `.maxpat` and legacy binary `.pat` files without running them: object inventory, signal chain, subpatches, abstractions, unresolved externals, hard-coded sample rates |
| [media-qa](tools/media-qa) | Pass/fail checks for WAV (format, clipping runs, DC offset, NaN, silence and dropouts) and for video via `ffprobe` (resolution, frame rate, audio/video duration and start offset) |
| [audio-validation](projects/audio-validation/2026) | Descriptive WAV metrics as a JSON report: peak, RMS, full-scale fraction, DC offset, quiet frames, spectral centroid |

## DSP projects

| Project | Technical focus | Historical source |
| --- | --- | --- |
| [Digital filters](projects/digital-filters/2026) | Butterworth SOS filters, peaking EQ, frequency response | T2 Max FIR/IIR/biquad filters |
| [Sound freeze](projects/sound-freeze/2026) | Granular and spectral freeze | T2 Pd freeze patches |
| [Digibass](projects/digibass/2026) | Accelerometer-to-synth mapping with simulated sensor data | T2 Arduino + Pd instrument (group project) |
| [Digital mixer](projects/digital-mixer/2026) | Gain, EQ, constant-power pan, mute/solo, aux buses, metering | T3 Pd exam mixer |
| [Granular synthesis](projects/granular-synthesis/2026) | Windowed grains, interpolation, transposition, stereo spread | T3 Pd exam sampler |
| [Quadraphonic spatialization](projects/quadraphonic-spatialization/2026) | Four-speaker pair-wise constant-power panning | T3 Pd four-speaker patch (group work) |
| [Phase vocoder](projects/phase-vocoder/2026) | STFT, phase propagation, time stretching | T3 MSP pfft phase vocoder |
| [Channel vocoder](projects/channel-vocoder/2026) | Band-pass filter banks, envelope following | T3 MSP channel vocoder |

The archive README maps each project to the exact patches it is based on.

## Run everything locally

```sh
pip install "numpy>=1.24" "scipy>=1.10"     # plus FFmpeg for the video checks
scripts/check_all.sh
```

The script runs 65 tests across 11 suites, renders 13 demo WAV files into `build/`, checks them
with media-qa and regenerates the patch inventory. Each project can also be tested on its own with
`python -m unittest -v` inside its folder.

## Authorship

- The patches in `archive/` are my coursework: personal studies, exams and two group projects
  (Digibass and the four-speaker spatialization). Teachers' lesson patches and classmates' own
  work were left out; group work and files adapted from tutorials are listed in the archive README.
- The Python code in `projects/` and `tools/` was written in 2026 with AI assistance, under my
  direction and with automated tests. It is a new implementation, not a numerical port of the
  patches.
- Known limitations are listed in each project's README.

[Professional profile](https://github.com/jomagalo74)
