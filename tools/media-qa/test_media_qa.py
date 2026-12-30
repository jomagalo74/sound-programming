import contextlib
import io
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

import numpy as np
from scipy.io import wavfile

import media_qa as qa

SR = 48000


def tone(seconds=1.0, amp=0.5, freq=440.0, sr=SR):
    t = np.arange(int(seconds * sr)) / sr
    return amp * np.sin(2 * np.pi * freq * t)


class AudioChecks(unittest.TestCase):
    def test_clean_tone_passes(self):
        r = qa.analyze_audio(tone(), SR)
        self.assertAlmostEqual(r["peak_dbfs"], -6.02, places=1)
        self.assertAlmostEqual(r["rms_dbfs"], -9.03, places=1)
        self.assertEqual(qa.audio_failures(r, expect_rate=SR, expect_channels=1), [])

    def test_clipping_detected(self):
        x = np.clip(tone(amp=2.0), -1, 1)
        r = qa.analyze_audio(x, SR)
        self.assertGreater(r["clipped_runs"], 0)
        self.assertTrue(any("clipped" in m for m in qa.audio_failures(r)))

    def test_dc_offset_detected(self):
        r = qa.analyze_audio(tone(amp=0.3) + 0.1, SR)
        self.assertAlmostEqual(r["dc_offset"][0], 0.1, places=3)
        self.assertTrue(any("DC offset" in m for m in qa.audio_failures(r)))

    def test_dropout_and_silence(self):
        x = np.concatenate([np.zeros(SR // 2), tone(0.5), np.zeros(SR // 4), tone(0.5), np.zeros(SR)])
        r = qa.analyze_audio(x, SR)
        self.assertAlmostEqual(r["leading_silence_s"], 0.5, places=2)
        self.assertAlmostEqual(r["trailing_silence_s"], 1.0, places=2)
        self.assertAlmostEqual(r["longest_dropout_s"], 0.25, delta=0.01)
        self.assertTrue(qa.audio_failures(r, max_dropout_s=0.1))
        self.assertTrue(qa.analyze_audio(np.zeros(SR), SR)["is_silent"])

    def test_nan_detected(self):
        x = tone()
        x[100] = np.nan
        self.assertTrue(any("NaN" in m for m in qa.audio_failures(qa.analyze_audio(x, SR))))

    def test_wav_roundtrip_int16_multichannel(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "quad.wav"
            data = np.stack([tone(amp=a) for a in (0.1, 0.2, 0.3, 0.4)], axis=1)
            wavfile.write(p, SR, (data * 32767).astype(np.int16))
            r = qa.check_audio_file(p)
            self.assertEqual((r["channels"], r["sample_rate"], r["sample_format"]), (4, SR, "int16"))
            self.assertEqual(qa.main([str(p), "--expect-rate", "44100"]), 1)
            self.assertEqual(qa.main([str(p), "--expect-rate", str(SR), "--expect-channels", "4"]), 0)


    def test_unreadable_file_does_not_stop_the_batch(self):
        with tempfile.TemporaryDirectory() as d:
            bad, good = Path(d) / "bad.wav", Path(d) / "good.wav"
            bad.write_bytes(b"not a wav file")
            wavfile.write(good, SR, tone().astype(np.float32))
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = qa.main([str(bad), str(Path(d) / "missing.wav"), str(good)])
            self.assertEqual(code, 1)
            self.assertEqual([ln[:4] for ln in out.getvalue().splitlines() if ln[:4].strip()],
                             ["FAIL", "FAIL", "PASS"])


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "ffmpeg not installed")
class VideoChecks(unittest.TestCase):
    def render(self, path, audio_seconds):
        subprocess.run(["ffmpeg", "-v", "error", "-y",
                        "-f", "lavfi", "-i", "testsrc=size=320x240:rate=25:duration=2",
                        "-f", "lavfi", "-i", f"sine=frequency=440:sample_rate=48000:duration={audio_seconds}",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", str(path)], check=True)

    def test_matching_streams_pass(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "ok.mp4"
            self.render(p, 2)
            r = qa.probe_video(p)
            self.assertEqual((r["video"]["width"], r["video"]["height"], r["video"]["fps"]), (320, 240, 25.0))
            self.assertEqual(qa.video_failures(r, expect_fps=25, expect_size=(320, 240), require_audio=True,
                                               max_av_delta_s=0.1), [])

    def test_short_audio_is_flagged(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "short.mp4"
            self.render(p, 1.2)
            r = qa.probe_video(p)
            self.assertLess(r["av_duration_delta_s"], -0.5)
            self.assertTrue(any("duration" in m for m in qa.video_failures(r)))


    def test_audio_only_and_broken_containers(self):
        with tempfile.TemporaryDirectory() as d:
            p, bad = Path(d) / "tone.m4a", Path(d) / "bad.mp4"
            subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i",
                            "sine=frequency=440:sample_rate=48000:duration=1", "-c:a", "aac", str(p)], check=True)
            bad.write_bytes(b"not a video")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(qa.main([str(bad), str(p)]), 1)
            self.assertIn("audio only: aac, 48000 Hz, 1 ch", out.getvalue())
            self.assertNotIn("None", out.getvalue())


if __name__ == "__main__":
    unittest.main()
