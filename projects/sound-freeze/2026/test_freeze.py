import unittest
import numpy as np
from freeze import freeze

class FreezeTests(unittest.TestCase):
    def test_length_and_finite(self):
        for mode in ("granular","spectral"):
            y=freeze(np.ones(8000),8000,.5,.3,mode)
            self.assertEqual(len(y),2400)
            self.assertTrue(np.isfinite(y).all())
    def test_silence(self):
        for mode in ("granular","spectral"):
            self.assertFalse(freeze(np.zeros(8000),8000,.5,.2,mode).any())
    def test_pitch(self):
        fs=48000
        x=np.sin(2*np.pi*440*np.arange(fs)/fs)
        y=freeze(x,fs,.5,1)
        peak=np.argmax(abs(np.fft.rfft(y*np.hanning(len(y)))))
        self.assertAlmostEqual(peak,440,delta=3)
    def test_determinism(self):
        x=np.random.default_rng(1).normal(size=8000)
        np.testing.assert_array_equal(freeze(x,8000,.5,.2),freeze(x,8000,.5,.2))
    def test_invalid(self):
        with self.assertRaises(ValueError): freeze([1],8000,1,1)
        with self.assertRaises(ValueError): freeze([1],8000,0,1,"bad")
        with self.assertRaises(ValueError): freeze([float("nan")],8000,0,1)

if __name__=="__main__": unittest.main()
