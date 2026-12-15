"""Reproduce: FITS Card round-trip mangles a trailing null string ('').

A card value ending in two single quotes ('') is written to the card image
with each quote doubled, and read back. Depending on the length of the value
(and whether '' sits in the middle of the value), the parsed value loses a
quote. Exit 1 while the bug is present, exit 0 once every value round-trips.
"""

from astropy.io import fits


def roundtrip_ok(value):
    card1 = fits.Card("CONFIG", value)
    card2 = fits.Card.fromstring(str(card1))
    return card1.value == card2.value, card1.value, card2.value


def main():
    failures = []

    # Case 1: value ends with a null string.
    for n in range(60, 70):
        ok, v1, v2 = roundtrip_ok("x" * n + "''")
        if not ok:
            failures.append(("trailing ''", n, v1, v2))

    # Case 2: null string in the middle of a longer value.
    for n in range(50, 70):
        ok, v1, v2 = roundtrip_ok("x" * n + "''" + "x" * 10)
        if not ok:
            failures.append(("embedded ''", n, v1, v2))

    for kind, n, v1, v2 in failures:
        print(f"{kind} n={n}: written {v1!r} read back {v2!r}")

    assert not failures, f"{len(failures)} card values did not round-trip"
    print("all card values round-trip")


if __name__ == "__main__":
    main()
