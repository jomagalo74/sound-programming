import unittest
import numpy as np
from vocoder import vocode

class VocoderTests(unittest.TestCase):
    def test_shape_finite(self):
        for fs in (44100,48000,96000):
            t=np.arange(fs//10)/fs
            y=vocode(np.sin(2*np.pi*500*t),np.sin(2*np.pi*500*t),fs)
            self.assertEqual(y.shape,t.shape)
            self.assertTrue(np.isfinite(y).all())
    def test_silence(self):
        x=np.ones(4000)
        self.assertFalse(vocode(x*0,x,48000).any())
        self.assertFalse(vocode(x,x*0,48000).any())
    def test_linearity_carrier(self):
        x=np.random.default_rng(1).normal(size=8000)
        np.testing.assert_allclose(vocode(x,2*x,48000),2*vocode(x,x,48000))
    def test_band_selectivity(self):
        fs=48000; t=np.arange(fs)/fs
        a=np.sin(2*np.pi*500*t); b=np.sin(2*np.pi*4000*t)
        same=vocode(a,a,fs); other=vocode(a,b,fs)
        self.assertGreater(np.std(same[fs//2:]),5*np.std(other[fs//2:]))
    def test_invalid(self):
        with self.assertRaises(ValueError): vocode([1],[1,2],48000)
        with self.assertRaises(ValueError): vocode([1],[1],48000,high=30000)
        with self.assertRaises(ValueError): vocode([float("nan")],[1],48000)

if __name__=="__main__": unittest.main()
