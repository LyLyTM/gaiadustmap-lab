import unittest
from fractions import Fraction

import gaiadustmap_lab as g


class TestGrid(unittest.TestCase):
    def test_healpix_pixel_matches_printed(self):
        self.assertAlmostEqual(g.healpix_pixel_arcmin(), 3.44, places=2)

    def test_voxels(self):
        self.assertEqual(g.voxels(), 6_442_450_944)

    def test_stars_per_voxel_below_tenth(self):
        self.assertLess(g.stars_per_voxel(), Fraction(1, 10))
        self.assertAlmostEqual(float(g.stars_per_voxel()), 0.0782, places=4)

    def test_stars_per_column(self):
        self.assertAlmostEqual(float(g.stars_per_pixel_column()), 40.05,
                               places=2)

    def test_shell_ratio(self):
        self.assertAlmostEqual(g.shell_ratio(), 1.010783, places=6)
        self.assertAlmostEqual(g.shell_ratio() ** 511, 240.0, places=6)

    def test_shells_to_reaches(self):
        self.assertAlmostEqual(g.shells_to(12_000), 512.0, places=6)
        self.assertAlmostEqual(g.shells_to(5_000), 430.37, places=2)
        self.assertAlmostEqual(g.shells_to(1_250), 301.12, places=2)

    def test_radial_elongation(self):
        self.assertAlmostEqual(g.radial_to_transverse(), 10.78, places=2)
        # elongation is distance-independent for log shells
        for d in (50, 1_250, 5_000, 12_000):
            self.assertAlmostEqual(
                g.shell_thickness_pc(d) / g.transverse_pc(d),
                g.radial_to_transverse(), places=9)

    def test_transverse_sizes(self):
        self.assertAlmostEqual(g.transverse_pc(1_250), 1.25, places=2)
        self.assertAlmostEqual(g.transverse_pc(12_000), 12.01, places=2)
        self.assertAlmostEqual(g.shell_thickness_pc(12_000), 129.40,
                               places=2)

    def test_study_volume_fraction(self):
        self.assertEqual(g.study_volume_fraction(), Fraction(125, 1728))
        self.assertAlmostEqual(float(g.study_volume_fraction()), 0.0723,
                               places=4)


class TestValidation(unittest.TestCase):
    def test_test_fraction(self):
        self.assertAlmostEqual(float(g.test_fraction()) * 100, 0.605,
                               places=3)

    def test_near_share(self):
        self.assertAlmostEqual(float(g.near_share_of_test()), 0.918,
                               places=3)

    def test_nmad_over_median(self):
        self.assertEqual(g.nmad_over_median(), Fraction(1200, 47))
        self.assertAlmostEqual(float(g.nmad_over_median()), 25.53, places=2)

    def test_flux(self):
        self.assertAlmostEqual(g.flux_change(24) * 100, -2.186, places=3)
        self.assertAlmostEqual(g.flux_change(0.94) * 100, -0.0865, places=4)

    def test_median_se(self):
        se = g.median_standard_error_mmag(g.TEST_STARS)
        self.assertAlmostEqual(se, 0.0172, places=4)
        # printed median excess is ~55 such SEs: systematics, not noise
        self.assertGreater(float(g.MEDIAN_EXCESS_MMAG) / se, 50)


if __name__ == "__main__":
    unittest.main()
