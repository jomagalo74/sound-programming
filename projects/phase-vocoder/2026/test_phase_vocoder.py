import unittest
import numpy as np
from phase_vocoder import stretch

class PhaseVocoderTests(unittest.TestCase):
    def test_duration(self):
        x=np.ones(12000)
        for f in (.5,1,1.5,2):
            y=stretch(x,f)
            self.assertEqual(len(y),round(len(x)*f))
            self.assertTrue(np.isfinite(y).all())
    def test_identity(self):
        x=np.random.default_rng(0).normal(size=5000)
        np.testing.assert_array_equal(stretch(x,1),x)
    def test_silence(self):
        self.assertFalse(stretch(np.zeros(5000),2).any())
    def test_pitch(self):
        fs=48000
        x=np.sin(2*np.pi*440*np.arange(fs)/fs)
        for f in (.5,2):
            y=stretch(x,f)
            peak=np.argmax(np.abs(np.fft.rfft(y*np.hanning(len(y)))))*fs/len(y)
            self.assertAlmostEqual(peak,440,delta=3)
    def test_short(self):
        self.assertEqual(len(stretch([1,0,0],2)),6)
    def test_invalid(self):
        with self.assertRaises(ValueError): stretch([1],0)
        with self.assertRaises(ValueError): stretch([float("nan")],2)
        with self.assertRaises(ValueError): stretch([1],2,hop=2048)

if __name__=="__main__": unittest.main()
