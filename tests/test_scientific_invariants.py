"""Independent invariant and edge-case checks; no Manim or rendering required.

These tests verify the scientific model, not label positions, displayed
coordinates, video timing or the final rendered scene.
"""
import math
import unittest

from theory_studio.cinema_models import light_cone_point, null_interval_xyz
from theory_studio.models import lorentz_boost, interval_squared


class LightConeInvariantTests(unittest.TestCase):
    def assert_close(self, actual, expected, tol=1e-9):
        self.assertTrue(
            math.isclose(actual, expected, rel_tol=tol, abs_tol=tol),
            f"{actual!r} != {expected!r}",
        )

    def test_null_radius_and_time_orientation(self):
        """Check geometric norm + direction, independently of interval implementation."""
        for radius in (0.01, 0.25, 1.0, 2.0, 20.0):
            for direction in (-1, 1):
                for angle in (-math.pi, -0.2, 0, math.pi / 2, 2.3, 2 * math.pi):
                    with self.subTest(radius=radius, direction=direction, angle=angle):
                        x, y, ct = light_cone_point(radius, angle, direction)
                        self.assert_close(math.hypot(x, y), radius)
                        self.assert_close(math.hypot(x, y), abs(ct))
                        self.assertGreater(ct * direction, 0)
                        self.assert_close(null_interval_xyz(x, y, ct), 0)

    def test_nontrivial_generator_coordinates(self):
        # Coordinate checks distinguish a genuine 2D cone from a constant ray.
        self.assertEqual(light_cone_point(2, 0, 1), (2, 0, 2))
        x, y, ct = light_cone_point(2, math.pi / 2, -1)
        self.assert_close(x, 0)
        self.assert_close(y, 2)
        self.assert_close(ct, -2)

    def test_examples_independent_squared_intervals_and_speed(self):
        # Known 3-4-5 radial geometry after scaling. The signs and the
        # ratios r/ct are evaluated independently, not copied from the model.
        samples = (
            ((0.6, 0.8, 2), 3.0, 0.5),
            ((1.2, 1.6, 2), 0.0, 1.0),
            ((1.2, 1.6, 1), -3.0, 2.0),
        )
        for (x, y, ct), expected_interval, expected_v_over_c in samples:
            with self.subTest(event=(x, y, ct)):
                self.assert_close(null_interval_xyz(x, y, ct), expected_interval)
                self.assert_close(math.hypot(x, y) / ct, expected_v_over_c)
                self.assertEqual(
                    expected_interval > 0, expected_v_over_c < 1
                )
                self.assertEqual(
                    expected_interval < 0, expected_v_over_c > 1
                )

    def test_portrait_storyboard_marker_set(self):
        # Independent exact reference points from the scene's common ct=1.5
        # slice: these deliberately exercise three different causal classes.
        for x, y, expected_r, expected_i, speed_ratio in (
            (0.4, 0.3, 0.5, 2.0, 1/3),
            (1.2, 0.9, 1.5, 0.0, 1.0),
            (-1.6, -1.2, 2.0, -1.75, 4/3),
        ):
            ct = 1.5
            with self.subTest(event=(x, y, ct)):
                self.assert_close(math.hypot(x, y), expected_r)
                self.assert_close(null_interval_xyz(x, y, ct), expected_i)
                self.assert_close(math.hypot(x, y)/ct, speed_ratio)

    def test_rotations_of_spatial_axes_preserve_interval(self):
        for x, y, ct in ((1.2, -0.6, 2), (2.2, 1.4, 0.5), (3, 4, 5)):
            initial = null_interval_xyz(x, y, ct)
            for angle in (-2.3, 0.3, math.pi / 2, math.pi):
                xp = x * math.cos(angle) - y * math.sin(angle)
                yp = x * math.sin(angle) + y * math.cos(angle)
                self.assert_close(math.hypot(xp, yp), math.hypot(x, y))
                self.assert_close(null_interval_xyz(xp, yp, ct), initial)

    def test_2_plus_1_boost_invariance(self):
        # Boost along x with transverse coordinate y fixed.
        # Uses separately implemented Lorentz boost and 2+1D interval.
        for x, y, ct in (
            (0.6, 0.8, 2), (1.2, 1.6, 2), (1.2, 1.6, 1),
            (-0.6, 0.8, -2), (-1.2, -1.6, -2),
        ):
            expected = null_interval_xyz(x, y, ct)
            for beta in (-0.95, -0.6, 0.0, 0.6, 0.95):
                xp, ctp = lorentz_boost(x, ct, beta)
                transformed = null_interval_xyz(xp, y, ctp)
                self.assert_close(transformed, expected)
                self.assert_close(interval_squared(xp, ctp) - y*y, expected)

    def test_causal_time_orientation_invariant_not_spacelike_order(self):
        # Future/past direction is invariant for nonzero null/timelike events.
        for x, y, ct in ((0.6, 0.8, 2), (1.2, 1.6, 2), (0.6, 0.8, -2), (1.2, 1.6, -2)):
            for beta in (-0.97, -0.4, 0, 0.4, 0.97):
                _, ctp = lorentz_boost(x, ct, beta)
                self.assertGreater(ctp * ct, 0)
        # Spacelike example: an x boost with beta > ct/x reverses time order;
        # the interval remains spacelike. It must not be treated as causal.
        x, y, ct = 2.0, 0.0, 1.0
        xp, ctp = lorentz_boost(x, ct, 0.75)
        self.assertGreater(ct, 0)
        self.assertLess(ctp, 0)
        self.assert_close(null_interval_xyz(xp, y, ctp), -3.0)

    def test_origin_is_degenerate_and_bad_model_inputs_rejected(self):
        for direction in (-1, 1):
            p = light_cone_point(0, 1.3, direction)
            self.assertEqual(p, (0, 0, 0))
            self.assertEqual(null_interval_xyz(*p), 0)
        # Coincident events have no finite speed ratio; no signal claim.
        for radius, direction in ((-1, 1), (1, 0), (1, 2)):
            with self.assertRaises(ValueError):
                light_cone_point(radius, 0, direction)
        for beta in (-2, -1, 1, 2):
            with self.assertRaises(ValueError):
                lorentz_boost(1, 2, beta)


if __name__ == "__main__":
    unittest.main()
