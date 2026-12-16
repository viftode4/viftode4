"""Reproduce: ascii.cds (MRT) reader mis-parses composite units.

Expected: the units of the table columns equal the units written in the
MRT byte-by-byte description (10+3J/m/s/kpc2 and 10-7J/s/kpc2).
Exit code 1 (AssertionError / exception) while the bug is present, 0 once fixed.
"""
import os
import sys
import tempfile

from astropy import units as u
from astropy.table import Table

MRT = """Title:
Authors:
Table:
================================================================================
Byte-by-byte Description of file: tab.txt
--------------------------------------------------------------------------------
   Bytes Format Units          \t\tLabel      Explanations
--------------------------------------------------------------------------------
   1- 10 A10    ---            \t\tID         ID
  12- 21 F10.5  10+3J/m/s/kpc2    \tSBCONT     Cont surface brightness
  23- 32 F10.5  10-7J/s/kpc2 \t\tSBLINE     Line surface brightness
--------------------------------------------------------------------------------
ID0001     70.99200   38.51040
ID0001     13.05120   28.19240
ID0001     3.83610    10.98370
ID0001     1.99101    6.78822
ID0001     1.31142    5.01932
"""

# Units as the MRT file states them, in plain SI / astropy terms.
# 10+3 J/m/s/kpc2  ->  1e3 J / (m s kpc^2)
EXPECTED_SBCONT = (1e3 * u.J) / (u.m * u.s * u.kpc**2)
# 10-7 J/s/kpc2    ->  1e-7 J / (s kpc^2)
EXPECTED_SBLINE = (1e-7 * u.J) / (u.s * u.kpc**2)


def same_unit(actual, expected):
    """True if actual and expected are the same unit, including scale."""
    ratio = (actual / expected).decompose()
    return ratio.bases == [] and abs(ratio.scale - 1.0) < 1e-9


def main():
    fd, path = tempfile.mkstemp(suffix=".txt")
    try:
        with os.fdopen(fd, "w") as fh:
            fh.write(MRT)
        dat = Table.read(path, format="ascii.cds")
    finally:
        os.remove(path)

    sbcont = dat["SBCONT"].unit
    sbline = dat["SBLINE"].unit

    assert sbcont is not None, "SBCONT has no unit"
    assert sbline is not None, "SBLINE has no unit"
    assert same_unit(sbcont, EXPECTED_SBCONT), (
        f"SBCONT unit wrong: got {sbcont!r}, expected {EXPECTED_SBCONT.unit!r}"
    )
    assert same_unit(sbline, EXPECTED_SBLINE), (
        f"SBLINE unit wrong: got {sbline!r}, expected {EXPECTED_SBLINE.unit!r}"
    )


if __name__ == "__main__":
    try:
        main()
    except AssertionError as exc:
        print("BUG PRESENT:", exc)
        sys.exit(1)
    print("OK: MRT units parsed correctly")
    sys.exit(0)
