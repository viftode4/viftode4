"""Reproduce: float16 quantities get upgraded to float64 automatically.

Expected (after fix): multiplying a np.float16 scalar by a unit keeps float16,
as float32 / float64 / float128 already do.
Exit 1 while the bug is present, exit 0 when the behaviour is fixed.
"""
import sys

import numpy as np
import astropy.units as u


def main():
    # Control cases the issue says already behave correctly.
    assert (np.float32(1) * u.km).dtype == np.float32, "float32 should be kept"
    assert (np.float64(1) * u.km).dtype == np.float64, "float64 should be kept"

    # The reported bug: float16 is silently upgraded to float64.
    q16 = np.float16(1) * u.km
    assert q16.dtype == np.float16, (
        f"float16 quantity upgraded to {q16.dtype}, expected float16"
    )

    # Direct construction from a float16 array should also keep float16.
    arr = u.Quantity(np.array([1, 2], dtype=np.float16), u.km)
    assert arr.dtype == np.float16, (
        f"Quantity(float16 array) gave {arr.dtype}, expected float16"
    )


if __name__ == "__main__":
    try:
        main()
    except AssertionError as exc:
        print(f"BUG PRESENT: {exc}", file=sys.stderr)
        sys.exit(1)
    print("OK: float16 quantities keep float16")
    sys.exit(0)
