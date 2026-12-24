import unittest, math
from theory_studio.camera_plan import Shot3D,SHOTS,smootherstep,nearest_azimuth,fit_width
from theory_studio.cinema_models import (saddle_height,bloch_vector,bloch_probability_zero,
                                        wave_height,light_cone_point,null_interval_xyz)
class ShotTests(unittest.TestCase):
    def test_presets(self):
        self.assertEqual(len(SHOTS),6)
        for key,shot in SHOTS.items(): self.assertEqual(shot.name,key)
        for phi in (0,180,float("nan")):
            with self.assertRaises(ValueError): Shot3D("invalid",phi,0)
        with self.assertRaises(ValueError): Shot3D("invalid",60,0,zoom=0)
    def test_shortest_azimuth(self):
        self.assertEqual(nearest_azimuth(350,10),370)
        self.assertEqual(nearest_azimuth(-170,170),-190)
        for a in range(-720,721,30):
            for b in range(-360,361,30):
                r=nearest_azimuth(a,b)
                self.assertLessEqual(abs(r-a),180)
                self.assertAlmostEqual((r-b)%360,0)
    def test_ease(self):
        xs=[smootherstep(i/100) for i in range(101)]
        self.assertEqual((xs[0],xs[-1]),(0,1))
        self.assertTrue(all(a<=b for a,b in zip(xs,xs[1:])))
        self.assertLess(smootherstep(1e-3)/1e-3,1e-4)
    def test_fit(self):
        for w,h in ((1,5),(5,1),(0,0),(4,4)):
            v=fit_width(w,h,16/9,0.25)
            self.assertGreaterEqual(v,w+0.5)
            self.assertGreaterEqual(v/(16/9)+1e-12,h+0.5)
        with self.assertRaises(ValueError): fit_width(1,1,0)
class GeometryTests(unittest.TestCase):
    def test_saddle(self):
        self.assertAlmostEqual(saddle_height(2,0),1.2)
        self.assertAlmostEqual(saddle_height(0,2),-1.2)
        self.assertEqual(saddle_height(2,2),0)
    def test_bloch(self):
        for polar in (0,0.4,math.pi/2,math.pi):
            for phase in (0,1.7,2*math.pi):
                x,y,z=bloch_vector(polar,phase)
                self.assertAlmostEqual(x*x+y*y+z*z,1)
                self.assertAlmostEqual(bloch_probability_zero(polar),(1+z)/2)
    def test_wave_snapshot(self):
        self.assertAlmostEqual(wave_height(math.pi/2,math.pi/2),1.3)
        self.assertAlmostEqual(wave_height(math.pi/2,-math.pi/2),0)
    def test_light_cone(self):
        for d in (-1,1):
            for r in (0,0.5,2):
                for a in (0,1.2,math.pi):
                    self.assertAlmostEqual(null_interval_xyz(*light_cone_point(r,a,d)),0)
