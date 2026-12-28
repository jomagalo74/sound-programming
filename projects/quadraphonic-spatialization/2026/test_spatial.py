import unittest
import numpy as np
from spatial import gains, spatialize

class SpatialTests(unittest.TestCase):
    def test_speaker_positions(self):
        np.testing.assert_allclose(gains([315,45,135,225]),np.eye(4),atol=1e-12)
    def test_constant_power(self):
        g=gains(np.linspace(-720,720,10001))
        np.testing.assert_allclose(np.sum(g*g,axis=1),1,atol=1e-12)
    def test_front_center(self):
        np.testing.assert_allclose(gains(0),[2**-.5,2**-.5,0,0])
    def test_wrap(self):
        np.testing.assert_allclose(gains([-1,359,719]),np.tile(gains(359),(3,1)))
    def test_signal(self):
        x=np.linspace(-1,1,100)
        y=spatialize(x,np.linspace(0,360,100))
        self.assertEqual(y.shape,(100,4))
        np.testing.assert_allclose(np.sum(y*y,axis=1),x*x,atol=1e-12)
    def test_invalid(self):
        with self.assertRaises(ValueError): spatialize([1,2],[0])
        with self.assertRaises(ValueError): gains(float("nan"))

if __name__=="__main__": unittest.main()
