import unittest
import tempfile
from pathlib import Path
import numpy as np
from scipy.io.wavfile import write
from validate_audio import analyze, inspect, normalize

class AudioTests(unittest.TestCase):
    def test_silence(self):
        m=analyze(np.zeros(4800),48000)["channel_metrics"][0]
        self.assertIsNone(m["peak_dbfs"])
        self.assertEqual(m["quiet_frame_fraction"],1)
    def test_tone(self):
        fs=48000
        x=.5*np.sin(2*np.pi*440*np.arange(fs)/fs)
        m=analyze(x,fs)["channel_metrics"][0]
        self.assertAlmostEqual(m["peak_dbfs"],-6.0206,places=3)
        self.assertAlmostEqual(m["rms_dbfs"],-9.0309,places=3)
        self.assertAlmostEqual(m["spectral_centroid_hz"],440,delta=1)
    def test_pcm(self):
        np.testing.assert_allclose(normalize(np.array([0,128,255],dtype=np.uint8)),[-1,0,127/128])
        np.testing.assert_allclose(normalize(np.array([-32768,0,16384],dtype=np.int16)),[-1,0,.5])
    def test_full_scale(self):
        m=analyze(np.array([-1.,0,1.,0]),8000)["channel_metrics"][0]
        self.assertEqual(m["full_scale_fraction"],.5)
    def test_format(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"test.wav"
            write(p,48000,np.zeros((480,2),dtype=np.int16))
            self.assertTrue(inspect(p,48000,2)["format_pass"])
            self.assertFalse(inspect(p,44100,1)["format_pass"])
    def test_invalid(self):
        with self.assertRaises(ValueError): analyze([float("nan")],48000)
        with self.assertRaises(ValueError): analyze(np.zeros(10),0)

if __name__=="__main__": unittest.main()
