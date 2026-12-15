"""Reproduce: a structured np.ndarray added to a Table is auto-converted to NdarrayMixin.

The issue asks that this automatic transform be removed, so that a structured
array becomes a regular Column (the user must wrap it in Column to get a mixin).
Exit 1 while the structured array is silently turned into NdarrayMixin;
exit 0 once it is stored as a Column.
"""
import sys
import warnings

import numpy as np

from astropy.table import Column, NdarrayMixin, Table


def main():
    data = np.array([(1, 1.5), (2, 2.5)], dtype=[("a", "i4"), ("b", "f8")])

    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        t = Table()
        t["s"] = data
        col = t["s"]

    assert not isinstance(col, NdarrayMixin), (
        "structured ndarray was auto-transformed into NdarrayMixin; "
        "expected a Column"
    )
    assert isinstance(col, Column), (
        f"structured ndarray stored as {type(col).__name__}; expected Column"
    )


if __name__ == "__main__":
    try:
        main()
    except AssertionError as exc:
        print(f"BUG PRESENT: {exc}")
        sys.exit(1)
    print("OK: structured array stored as Column")
    sys.exit(0)
