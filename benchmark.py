"""Six audit tables for the Gaia DR4 dust-map abstract."""
import gaiadustmap_lab as g


def main():
    print("1) Grid census (HEALPix nside=1024 assumed: pixel "
          f"{g.healpix_pixel_arcmin():.3f}' vs printed 3.44')")
    print(f"   pixels={g.healpix_pixels():,} shells={g.SHELLS} "
          f"voxels={g.voxels():,}")
    print(f"   stars={g.STARS:,} stars/voxel="
          f"{float(g.stars_per_voxel()):.4f} "
          f"voxels/star={1 / float(g.stars_per_voxel()):.2f} "
          f"stars/pixel-column={float(g.stars_per_pixel_column()):.2f}")

    print("2) Radial shells: ratio "
          f"{g.shell_ratio():.6f} (+{(g.shell_ratio() - 1) * 100:.3f}%/shell)")
    for d in (50, 1_250, 5_000, 12_000):
        print(f"   at {d:>6,} pc: shell#{g.shells_to(d):6.1f} "
              f"thickness={g.shell_thickness_pc(d):7.2f} pc "
              f"transverse={g.transverse_pc(d):6.2f} pc")
    print(f"   radial/transverse = {g.radial_to_transverse():.2f} "
          "(constant); first shell 0-50 pc vs 0.05 pc transverse")

    print("3) Reach mismatch: grid 12 kpc, study 5 kpc")
    print(f"   volume share studied = {g.study_volume_fraction()} = "
          f"{float(g.study_volume_fraction()) * 100:.2f}%")
    print(f"   shells inside 5 kpc: {g.shells_to(5_000):.0f}/512; "
          f"inside 1.25 kpc: {g.shells_to(1_250):.0f}/512")

    print("4) Validation samples")
    print(f"   test {g.TEST_STARS:,} = "
          f"{float(g.test_fraction()) * 100:.3f}% of stars; "
          f"near {g.NEAR_STARS:,} = "
          f"{float(g.near_share_of_test()) * 100:.1f}% of test "
          "(if subset; abstract does not say)")

    print("5) Bias vs scatter")
    print(f"   median excess {float(g.MEDIAN_EXCESS_MMAG)} mmag vs "
          f"NMAD {g.NMAD_MMAG} mmag: ratio "
          f"{float(g.nmad_over_median()):.1f}x")
    print(f"   flux: median {g.flux_change(0.94) * 100:.4f}%, "
          f"NMAD {g.flux_change(24) * 100:.3f}%")
    se = g.median_standard_error_mmag(g.TEST_STARS)
    print(f"   illustrative median SE at n=3.05M: {se:.4f} mmag; "
          f"0.94 mmag = {float(g.MEDIAN_EXCESS_MMAG) / se:.0f} SE")

    print("6) What the abstract does not print")
    print("   calibration sample size (LAMOST pairs), NMAD of the "
          "other 4 maps / winning margin, error vs distance, "
          "density units or typical values, voxel occupancy, "
          "whether 2.80M is a subset of 3.05M, CIs")


if __name__ == "__main__":
    main()
