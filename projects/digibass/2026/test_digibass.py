import unittest
import numpy as np
from digibass import controls, render

class DigibassTests(unittest.TestCase):
    def test_pitch_range(self):
        c=controls([[-1,0,0],[1,0,0]])
        self.assertAlmostEqual(c[1,0]/c[0,0],4)
    def test_silence(self):
        self.assertFalse(render([[0,-1,0]]*100).any())
    def test_duration_and_bounds(self):
        a=np.random.default_rng(0).uniform(-1,1,(100,3))
        y=render(a)
        self.assertEqual(len(y),48000)
        self.assertTrue(np.isfinite(y).all())
        self.assertLessEqual(np.max(np.abs(y)),.8)
    def test_pitch(self):
        y=render([[-1,1,-1]]*200)
        peak=np.argmax(abs(np.fft.rfft(y*np.hanning(len(y)))))/2
        self.assertAlmostEqual(peak,65.406,delta=.5)
    def test_invalid(self):
        for a in ([[0,0]],[[2,0,0]],[[0,float("nan"),0]]):
            with self.assertRaises(ValueError): render(a)

if __name__=="__main__": unittest.main()
