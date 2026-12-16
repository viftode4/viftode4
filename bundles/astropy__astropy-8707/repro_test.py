"""Reproduce astropy issue: Header.fromstring (and Card.fromstring) reject
Python 3 bytes objects.

Exit code 1 (AssertionError or exception) while the bug is present,
exit code 0 once Header.fromstring / Card.fromstring accept bytes.
"""
import sys

from astropy.io import fits


def card(text):
    # FITS cards are exactly 80 characters.
    return text.ljust(80)


HEADER_TEXT = (
    card("SIMPLE  =                    T")
    + card("BITPIX  =                    8")
    + card("NAXIS   =                    0")
    + card("END")
).ljust(2880)

CARD_TEXT = "BITPIX  =                    8"


def main():
    # Control: the str path is documented to work and must keep working.
    hdr_str = fits.Header.fromstring(HEADER_TEXT)
    assert hdr_str["BITPIX"] == 8, "str input control failed"

    # The issue: bytes input should be accepted on Python 3.
    hdr_bytes = fits.Header.fromstring(HEADER_TEXT.encode("ascii"))
    assert hdr_bytes["BITPIX"] == 8, "bytes input gave wrong BITPIX"
    assert hdr_bytes["SIMPLE"] is True, "bytes input gave wrong SIMPLE"

    # The issue also says Card.fromstring likely needs the same treatment.
    card_obj = fits.Card.fromstring(CARD_TEXT.encode("ascii"))
    assert card_obj.keyword == "BITPIX", "Card.fromstring(bytes) keyword wrong"
    assert card_obj.value == 8, "Card.fromstring(bytes) value wrong"


if __name__ == "__main__":
    try:
        main()
    except AssertionError as exc:
        print("BUG PRESENT:", exc)
        sys.exit(1)
    except Exception as exc:  # e.g. TypeError from bytes input
        print("BUG PRESENT (exception):", type(exc).__name__, exc)
        sys.exit(1)
    print("OK: Header/Card.fromstring accept bytes")
    sys.exit(0)
