import unittest
import numpy as np
from granular import render

class GranularTests(unittest.TestCase):
    def test_shape_and_finite(self):
        for fs in (44100,48000,96000):
            y=render(np.arange(100)/100,fs,.1)
            self.assertEqual(y.shape,(round(fs*.1),2))
            self.assertTrue(np.isfinite(y).all())
    def test_seed(self):
        x=np.arange(100)/100
        np.testing.assert_array_equal(render(x,8000,.2,seed=1),render(x,8000,.2,seed=1))
        self.assertFalse(np.array_equal(render(x,8000,.2,seed=1),render(x,8000,.2,seed=2)))
    def test_silence(self):
        self.assertFalse(render(np.zeros(100),8000,.1).any())
    def test_center_and_bound(self):
        y=render(np.ones(100),8000,.2,spread=0,density=100)
        np.testing.assert_allclose(y[:,0],y[:,1])
        self.assertLessEqual(np.max(np.abs(y)),1)
    def test_pitch(self):
        fs=8000; x=np.sin(2*np.pi*200*np.arange(fs)/fs)
        y=render(x,fs,.2,grain_ms=200,density=1,semitones=12,jitter=0,spread=0)
        peak=np.argmax(abs(np.fft.rfft(y[:,0])))*fs/len(y)
        self.assertAlmostEqual(peak,400,delta=5)
    def test_end_has_no_click(self):
        fs=48000; x=.5*np.sin(2*np.pi*220*np.arange(fs)/fs)
        for density in (5,30,100,1000):
            for seed in range(5):
                y=render(x,fs,.5,density=density,seed=seed)
                self.assertLess(np.max(np.abs(y[-1])),1e-6)
                self.assertLess(np.max(np.abs(y[-48:])),.05)
    def test_complete_grain_is_not_faded(self):
        fs=8000; g=1600
        y=render(np.ones(fs),fs,.2,grain_ms=200,density=1,spread=0)
        np.testing.assert_allclose(y[:,0],np.hanning(g)*np.sqrt(.5),atol=1e-12)
    def test_invalid(self):
        with self.assertRaises(ValueError): render([1,2],8000,.1,density=0)
        with self.assertRaises(ValueError): render([1,float('nan')],8000,.1)

if __name__=='__main__': unittest.main()
