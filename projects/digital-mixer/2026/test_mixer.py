import unittest
import numpy as np
from mixer import Channel,mix
class MixerTests(unittest.TestCase):
    def test_pan_gain(self):
        for rate in (44100,48000,96000):
            x=np.ones(100)*.2
            for pan,expected in [(-1,[.1,0]),(0,[.1/np.sqrt(2)]*2),(1,[0,.1])]:
                y,_,_=mix([x],[Channel(gain_db=20*np.log10(.5),pan=pan)],rate,0)
                np.testing.assert_allclose(y,np.tile(expected,(100,1)),atol=1e-12)
    def test_solo_mute(self):
        x=np.ones(20)
        y,a,_=mix([x,x,x],[Channel(solo=True,pan=-1,aux=(1,0)),Channel(solo=True,mute=True),Channel()],48000,0)
        np.testing.assert_allclose(y[:,0],1); np.testing.assert_allclose(y[:,1],0); np.testing.assert_allclose(a[0],1)
    def test_aux(self):
        x=np.ones(20)
        y,a,_=mix([x],[Channel(gain_db=-20,aux=(.5,.25))],48000,0,(1,0))
        np.testing.assert_allclose(a[0],.5); np.testing.assert_allclose(a[1],.25); np.testing.assert_allclose(y,.6/np.sqrt(2))
    def test_overload(self):
        y,_,m=mix([np.ones(20)*2],[Channel(pan=-1)],48000,0)
        self.assertEqual(m['overload_samples'][0],20); self.assertEqual(m['peak'][0],2)
    def test_eq(self):
        for fs in (44100,48000,96000):
            t=np.arange(fs)/fs; x=np.sin(2*np.pi*20*t)
            y,_,_=mix([x],[Channel(pan=-1,eq_db=(6,0,0))],fs,0)
            self.assertGreater(np.std(y[fs//2:,0])/np.std(x[fs//2:]),1.8)
    def test_invalid(self):
        with self.assertRaises(ValueError): mix([[float('nan')]],[Channel()],48000)
if __name__=='__main__': unittest.main()
