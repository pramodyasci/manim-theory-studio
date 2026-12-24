import unittest
import math
from theory_studio.models import *

class MathematicalTests(unittest.TestCase):
    def test_secant_limit(self):
        for h in [0.5,0.1,0.001,-0.01]:
            self.assertAlmostEqual(secant_slope(1,h),(parabola(1+h)-parabola(1))/h,places=9)
        self.assertAlmostEqual(secant_slope(1,1e-8),1)
    def test_fourier_symmetry(self):
        for n in [1,3,15]:
            self.assertAlmostEqual(square_wave_partial(0,n),0)
            self.assertAlmostEqual(square_wave_partial(-0.7,n),-square_wave_partial(0.7,n))
        self.assertAlmostEqual(square_wave_partial(math.pi/2,100),1,places=2)
    def test_shear(self):
        self.assertEqual(shear(0,1,1),(1,1))
        self.assertEqual(shear(*shear(2,3,1.5),-1.5),(2,3))
    def test_wave_superposition(self):
        for x in [-1,0,0.2,2]:
            for t in [0,1,2.1]:
                self.assertAlmostEqual(right_wave(x,t)+left_wave(x,t),standing_wave(x,t))
    def test_lorentz_invariance(self):
        for beta in [-0.9,-0.4,0,0.3,0.9]:
            for x,ct in [(2,3),(1,1),(3,1)]:
                xp,ctp=lorentz_boost(x,ct,beta)
                self.assertAlmostEqual(interval_squared(x,ct),interval_squared(xp,ctp),places=10)
            self.assertRaises(ValueError,lorentz_boost,1,1,1)
    def test_well_density(self):
        for n in [1,2,3,5]:
            for L in [1,2]:
                N=10000
                integral=sum(well_probability((i+0.5)*L/N,n,L)*L/N for i in range(N))
                self.assertAlmostEqual(integral,1,places=10)
                self.assertAlmostEqual(well_probability(0,n,L),0)
                self.assertAlmostEqual(well_probability(L,n,L),0)
                self.assertEqual(well_probability(-L,n,L),0)

if __name__=="__main__": unittest.main()
