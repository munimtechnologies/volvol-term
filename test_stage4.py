# Copyright 2026 Munim, Inc. Licensed under the Apache License, Version 2.0 (Apache-2.0).
"""Offline tests for stage4.py and job4.py (no network). Expected values are closed forms named in each test."""

import math
import unittest

import job4
import stage4 as s4
import volvol as vv


class IncompleteGammaTest(unittest.TestCase):
    def test_a_one_is_exponential(self):
        # gamma(1, z) = 1 - e^(-z), on both sides of the series / continued-fraction switch (z = a + 1 = 2).
        for z in (0.3, 1.999, 2.5, 40.0, 900.0):
            self.assertAlmostEqual(s4.lower_gamma(1.0, z), -math.expm1(-z), places=12)

    def test_a_half_is_erf(self):
        # gamma(1/2, z) = sqrt(pi) erf(sqrt(z)).
        for z in (1e-8, 0.2, 1.4999, 1.5001, 7.0, 60.0):
            self.assertAlmostEqual(s4.lower_gamma(0.5, z), math.sqrt(math.pi) * math.erf(math.sqrt(z)), places=12)

    def test_recurrence(self):
        # gamma(a + 1, z) = a gamma(a, z) - z^a e^(-z), checked for small a on both branches.
        for a in (0.05, 0.3, 0.9):
            for z in (0.5, a + 1.0 + 1e-9, 3.0, 25.0):
                lhs = s4.lower_gamma(a + 1.0, z)
                rhs = a * s4.lower_gamma(a, z) - z ** a * math.exp(-z)
                self.assertAlmostEqual(lhs, rhs, places=11)

    def test_continuity_at_switch(self):
        a = 0.3
        lo, hi = s4.lower_gamma(a, a + 1.0 - 1e-10), s4.lower_gamma(a, a + 1.0 + 1e-10)
        self.assertAlmostEqual(lo, hi, places=9)

    def test_domain(self):
        self.assertEqual(s4.lower_gamma(0.4, 0.0), 0.0)
        with self.assertRaises(ValueError):
            s4.lower_gamma(0.0, 1.0)


class GammaKernelTest(unittest.TestCase):
    def test_small_lam_is_power(self):
        for H in (-0.3, 0.0, 0.1, 0.4):
            G0, G1 = vv.power_G(H), s4.gamma_G(H, 1e-10)
            for x in (0.01, 1.0, 5.0):
                self.assertAlmostEqual(G1(x) / G0(x), 1.0, places=7)
        self.assertEqual(s4.gamma_G(0.1, 0.0)(3.0), vv.power_G(0.1)(3.0))

    def test_derivative_is_kernel(self):
        for H, lam, x in ((0.1, 0.1, 3.0), (-0.2, 0.02, 40.0), (0.3, 0.5, 2.5)):
            G = s4.gamma_G(H, lam)
            h = 1e-4 * x
            numeric = (G(x + h) - G(x - h)) / (2.0 * h)
            exact = x ** (H - 0.5) * math.exp(-lam * x)
            self.assertAlmostEqual(numeric / exact, 1.0, places=6)

    def test_h_half_is_exponential_kernel(self):
        # H = 1/2 makes the gamma kernel exp(-lam x): the stage-1 closed form must come back.
        for lam, Delta, delta in ((0.1, 10.0, 1.0), (0.02, 1.0, 1.0), (0.005, 93.0, 1.0)):
            I, C1 = s4.moments_gamma(0.5, lam, Delta, delta)
            I_exact, C1_exact = vv.exp_moments_closed(lam, Delta, delta)
            self.assertAlmostEqual(I / I_exact, 1.0, places=4)
            self.assertAlmostEqual(C1 / C1_exact, 1.0, places=4)

    def test_cutoff_steepens_long_end(self):
        # With 1/lam = 50 days the 184 -> 365 day decay is steeper than the pure power law's.
        H = 0.1
        p = [s4.moments_power(H, t, 1.0)[0] for t in (184.0, 365.0)]
        g = [s4.moments_gamma(H, 0.02, t, 1.0)[0] for t in (184.0, 365.0)]
        self.assertLess(g[1] / g[0], p[1] / p[0])


class HyperRoughTest(unittest.TestCase):
    def test_negative_H_is_finite_and_falls(self):
        values = [s4.moments_power(-0.2, t, 1.0)[0] for t in (1.0, 9.0, 30.0, 93.0, 184.0, 365.0)]
        self.assertTrue(all(math.isfinite(v) and v > 0 for v in values))
        self.assertTrue(all(a > b for a, b in zip(values, values[1:])))

    def test_negative_H_short_step_power_law(self):
        # For delta << Delta, I ~ delta * Delta^(2H - 1) / (H + 1/2)^2; for H < 0 the leading correction is of
        # order (delta / Delta)^(H + 1/2), about 1% here, so the check is loose.
        H, delta, Delta = -0.2, 1e-5, 100.0
        I, _ = s4.moments_power(H, Delta, delta)
        expected = delta * Delta ** (2 * H - 1) / (H + 0.5) ** 2
        self.assertAlmostEqual(I / expected, 1.0, delta=0.05)

    def test_hyper_rough_long_end_is_steeper(self):
        # Long-tenor slope of the sd (0.5 ln I) tends to H - 1/2, so H = -0.1 decays faster than H = 0.01.
        def slope(H):
            a, b = (0.5 * math.log(s4.moments_power(H, t, 1.0)[0]) for t in (184.0, 365.0))
            return (b - a) / math.log(365.0 / 184.0)
        self.assertLess(slope(-0.1), slope(0.01))
        self.assertLess(slope(-0.1), -0.5)


class GridAndReadingTest(unittest.TestCase):
    def test_grids(self):
        self.assertEqual(len(s4.P_H_GRID), 95)
        self.assertEqual((s4.P_H_GRID[0], s4.P_H_GRID[-1]), (-0.45, 0.49))
        self.assertIn(0.0, s4.P_H_GRID)
        self.assertEqual((s4.G_H_GRID[0], s4.G_H_GRID[-1]), (-0.4, 0.48))
        self.assertAlmostEqual(s4.G_LAM_GRID[0], 10 ** -2.7, places=12)  # 0.0020
        self.assertAlmostEqual(s4.G_LAM_GRID[-1], 10 ** -0.3, places=12)  # 0.501
        self.assertEqual(len(s4.G_LAM_GRID), 13)
        self.assertTrue(s4.on_edge(-0.45, s4.P_H_GRID) and s4.on_edge(0.49, s4.P_H_GRID))
        self.assertFalse(s4.on_edge(0.0, s4.P_H_GRID))

    def test_slopes(self):
        tenors = [1.0, 9.0, 30.0]
        y = [0.0, -0.4 * math.log(9.0), -0.4 * math.log(9.0) - 0.6 * math.log(30.0 / 9.0)]
        sl = s4.local_slopes(y, tenors)
        self.assertAlmostEqual(sl[0], -0.4)
        self.assertAlmostEqual(sl[1], -0.6)
        self.assertAlmostEqual(s4.chord_slope(y, tenors, 0, 1), -0.4)

    def test_readings(self):
        self.assertTrue(s4.holdout_reading({"p05": -0.2, "p95": -0.01}).startswith("the rough kernel with"))
        self.assertTrue(s4.holdout_reading({"p05": 0.01, "p95": 0.2}).startswith("the two-factor"))
        self.assertEqual(s4.holdout_reading({"p05": -0.1, "p95": 0.1}), "no clear winner at the one-day end")
        self.assertTrue(s4.long_end_reading({"p05": -0.2, "p95": -0.01}).startswith("long end steeper"))
        self.assertTrue(s4.long_end_reading({"p05": 0.01, "p95": 0.2}).startswith("long end consistent"))
        self.assertEqual(s4.long_end_reading({"p05": -0.1, "p95": 0.1}), "long end compatible with H = 0")
        self.assertTrue(s4.steepening_reading({"p05": -0.2, "p95": -0.01}).endswith("steepens beyond three months"))
        self.assertTrue(s4.steepening_reading({"p05": 0.01, "p95": 0.2}).endswith("flattens beyond three months"))


class JobTest(unittest.TestCase):
    def test_predictions_and_edges(self):
        point = {"dow_power_long_H": -0.05, "dow_power_H": 0.0, "dow_gamma_H": 0.08, "dow_gamma_lam": 0.01,
                 "dow_gamma_sse": 0.001, "dow_power_sse": 0.01, "dow_err1_gamma": 0.02, "dow_err1_power": -0.1,
                 "dow_err1_exp2": 0.05}
        boot = {"dow_power_long_H": {"p95": -0.01}, "dow_steepening": {"p95": -0.05}}
        p = job4.predictions(point, boot)
        self.assertTrue(all(p.values()), p)
        self.assertEqual(job4.edge_notes(point), [])
        point["dow_gamma_lam"] = s4.G_LAM_GRID[0]
        self.assertFalse(job4.predictions(point, boot)["S3_gamma_fit_interior"])
        self.assertEqual(len(job4.edge_notes(point)), 1)
        self.assertIn("error", job4.predictions({}, boot))


if __name__ == "__main__":
    unittest.main()
