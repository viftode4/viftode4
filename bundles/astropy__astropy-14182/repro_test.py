"""Reproduce: ascii.rst writer should accept header_rows (astropy issue 14182).

Exit 1 (AssertionError / exception) while the bug is present;
exit 0 once tbl.write(..., format="ascii.rst", header_rows=[...]) works.
"""
import io
import sys

import astropy.units as u
from astropy.table import QTable


def main():
    tbl = QTable({"wave": [350, 950] * u.nm, "response": [0.7, 1.2] * u.count})

    # Baseline from the issue: plain RST output still works.
    plain = io.StringIO()
    tbl.write(plain, format="ascii.rst")
    assert "wave" in plain.getvalue(), plain.getvalue()

    # The requested behaviour: header_rows must be accepted by the RST writer
    # and emitted as extra header lines (unit row) inside the RST table.
    out = io.StringIO()
    tbl.write(out, format="ascii.rst", header_rows=["name", "unit"])
    text = out.getvalue()
    lines = [ln for ln in text.splitlines() if ln.strip()]

    assert any("wave" in ln and "response" in ln for ln in lines), text
    assert any("nm" in ln and "ct" in ln for ln in lines), text
    assert any("350.0" in ln for ln in lines), text
    # RST table borders must still frame the header.
    assert lines[0].startswith("====="), text

    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:  # noqa: BLE001 - any failure means bug present
        print(f"{type(exc).__name__}: {exc}", file=sys.stderr)
        sys.exit(1)
