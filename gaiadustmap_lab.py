"""Exact-arithmetic audit of the Gaia DR4 3D dust-map abstract.

Source: Bingqiu Chen, Haibo Yuan, Jian Gao, "Three-dimensional dust
density map of the Milky Way from Gaia DR4 XP reddenings",
arXiv:2612.46992 (submitted 29 Dec 2026). Abstract only; this lab does
not rerun the original Bayesian reconstruction. Quantities are
fractions.Fraction where exact, float where logarithms/roots enter.
"""
from fractions import Fraction
from math import log, pi, sqrt

STARS = 504_000_000            # "about 504 million stars"
GRID_REACH_PC = 12_000         # grid extends to 12 kpc
STUDY_REACH_PC = 5_000         # structures studied within 5 kpc
PIXEL_ARCMIN = Fraction(344, 100)   # 3.44 arcmin angular grid
SHELLS = 512
FIRST_SHELL_PC = 50            # first shell 0-50 pc, rest log-spaced
TEST_STARS = 3_050_000         # final test sample
MEDIAN_EXCESS_MMAG = Fraction(94, 100)   # reddenings exceed map by 0.94
NEAR_STARS = 2_800_000         # within 1.25 kpc
NEAR_REACH_PC = 1_250
NMAD_MMAG = 24                 # closest of five maps compared
MAPS_COMPARED = 5


def healpix_pixels(nside=1024):
    """Pixels of a HEALPix grid; nside=1024 gives 3.435' pixels,
    matching the printed 3.44' (the abstract does not name HEALPix)."""
    return 12 * nside * nside


def healpix_pixel_arcmin(nside=1024):
    return sqrt(4 * pi / healpix_pixels(nside)) * 180 / pi * 60


def voxels(nside=1024):
    return healpix_pixels(nside) * SHELLS


def stars_per_voxel(nside=1024):
    return Fraction(STARS, voxels(nside))


def stars_per_pixel_column(nside=1024):
    return Fraction(STARS, healpix_pixels(nside))


def shell_ratio():
    """Growth factor between successive log shells, 50 pc -> 12 kpc
    over the remaining 511 shells."""
    return (GRID_REACH_PC / FIRST_SHELL_PC) ** (1 / (SHELLS - 1))


def shells_to(reach_pc):
    """Shell index (float) at which the grid reaches reach_pc."""
    return 1 + (SHELLS - 1) * log(reach_pc / FIRST_SHELL_PC) / log(
        GRID_REACH_PC / FIRST_SHELL_PC)


def pixel_rad():
    return float(PIXEL_ARCMIN) / 60 * pi / 180


def transverse_pc(distance_pc):
    return distance_pc * pixel_rad()


def shell_thickness_pc(distance_pc):
    return distance_pc * (shell_ratio() - 1)


def radial_to_transverse():
    """Constant for log shells: thickness / transverse pixel size."""
    return (shell_ratio() - 1) / pixel_rad()


def study_volume_fraction():
    """(5/12)^3: share of the grid sphere the paper studies."""
    return Fraction(STUDY_REACH_PC, GRID_REACH_PC) ** 3


def test_fraction():
    return Fraction(TEST_STARS, STARS)


def near_share_of_test():
    """2.80M / 3.05M, if the near sample is a subset of the test one
    (the abstract does not say)."""
    return Fraction(NEAR_STARS, TEST_STARS)


def nmad_over_median():
    return Fraction(NMAD_MMAG, 1) / MEDIAN_EXCESS_MMAG


def flux_change(mmag):
    """Fractional flux change corresponding to a magnitude offset."""
    return 10 ** (-0.4 * mmag / 1000) - 1


def median_standard_error_mmag(n, sigma_mmag=NMAD_MMAG):
    """Asymptotic SE of a sample median, 1.2533*sigma/sqrt(n).
    Illustrative: NMAD is already a sigma-like scale, and the two
    printed statistics come from (possibly) different samples."""
    return 1.2533 * sigma_mmag / sqrt(n)
