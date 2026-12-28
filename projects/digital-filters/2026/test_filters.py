import unittest
import numpy as np
from scipy.signal import sosfreqz
from filters import design, peaking, apply, response

class FilterTests(unittest.TestCase):
    def test_low_high(self):
        for kind in ("lowpass","highpass"):
            s=design(kind,1000,48000)
            _,h=sosfreqz(s,worN=[100,1000,10000],fs=48000)
            self.assertAlmostEqual(abs(h[1]),2**-.5,places=6)
            self.assertGreater(abs(h[0 if kind=="lowpass" else 2]),.99)
            self.assertLess(abs(h[2 if kind=="lowpass" else 0]),.01)
    def test_band(self):
        for kind in ("bandpass","bandstop"):
            _,h=sosfreqz(design(kind,[500,2000],48000),worN=[100,1000,8000],fs=48000)
            self.assertGreater(abs(h[1]) if kind=="bandpass" else abs(h[0]),.99)
            self.assertLess(abs(h[0]) if kind=="bandpass" else abs(h[1]),.01)
    def test_peaking(self):
        for db in (-12,0,12):
            _,h=sosfreqz(peaking(1000,db,1,48000),worN=[1000],fs=48000)
            self.assertAlmostEqual(20*np.log10(abs(h[0])),db,places=6)
    def test_impulse(self):
        for fs in (44100,48000,96000):
            x=np.zeros(8192); x[0]=1
            y=apply(x,design("lowpass",1000,fs))
            self.assertTrue(np.isfinite(y).all())
            self.assertAlmostEqual(y.sum(),1,places=6)
    def test_response(self):
        f,h=response(design("lowpass",1000,48000),48000)
        self.assertEqual(f.shape,h.shape)
        self.assertEqual(len(f),4096)
    def test_invalid(self):
        with self.assertRaises(ValueError): design("lowpass",25000,48000)
        with self.assertRaises(ValueError): design("bandpass",[2000,500],48000)
        with self.assertRaises(ValueError): peaking(1000,6,0,48000)

if __name__=="__main__": unittest.main()
