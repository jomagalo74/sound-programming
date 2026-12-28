# media-qa

Pass/fail technical checks for rendered audio and video, designed to run in CI after a render.
Where [`audio-validation`](../../projects/audio-validation/2026) describes a WAV file with
metrics, `media-qa` gates a pipeline: it compares measurements with expectations and exits
non-zero on failure.

**Audio (WAV):** sample rate and channel count against expectations, NaN/Inf samples, sample
peak and RMS in dBFS, runs of consecutive full-scale samples (clipping), DC offset per channel,
leading and trailing silence, and the longest internal dropout.

**Video (via `ffprobe`):** codec, resolution, frame rate, pixel format, and the duration and
start-time difference between the audio and video streams, a common sign of broken A/V sync
in rendering and transcoding pipelines.

```sh
pip install -r requirements.txt                     # numpy, scipy; FFmpeg for video checks
python media_qa.py out/*.wav --expect-rate 48000 --max-dropout 0.5
python media_qa.py render.mp4 --expect-fps 25 --expect-size 1920x1080 --require-audio
python media_qa.py file.wav --json                  # full report
python -m unittest -v                               # video tests are skipped without FFmpeg
```

The tests build their own fixtures: synthetic tones with clipping, DC offset, NaN and dropouts,
a four-channel 16-bit WAV, and two FFmpeg renders (one with matching streams, one with audio
0.8 s shorter than the video).

## Limitations

Sample peak, not true peak; RMS, not LUFS; silence is a fixed threshold (-60 dBFS). Video checks
read container and stream metadata; they do not decode frames or measure audio/video offset
from content.
