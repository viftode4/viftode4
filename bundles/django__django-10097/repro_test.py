"""Reproduction for: URLValidator accepts unencoded ':', '@', '/' in username/password.

Exit 1 (AssertionError) while the bug is present; exit 0 once URLs whose
userinfo contains an unencoded '/' or '@' are rejected.
"""
import sys

import django
from django.conf import settings

if not settings.configured:
    settings.configure(USE_I18N=False)
django.setup()

from django.core.exceptions import ValidationError  # noqa: E402
from django.core.validators import URLValidator  # noqa: E402


def is_valid(url):
    try:
        URLValidator()(url)
    except ValidationError:
        return False
    return True


def main():
    # Invalid per RFC 1738 s3.1: '/' and '@' in the user/password field must be encoded.
    invalid = [
        "http://foo.com/bar@example.com",
        "http://foo.com/bar?m=foo@example.com",
        "http://user:pa/ss@example.com",
    ]
    for url in invalid:
        assert not is_valid(url), "URLValidator accepted invalid URL: %r" % url

    # Ordinary credentials must still be accepted.
    valid = [
        "http://user:pass@example.com/",
        "http://user@example.com/path?x=1",
    ]
    for url in valid:
        assert is_valid(url), "URLValidator rejected valid URL: %r" % url


if __name__ == "__main__":
    main()
    sys.exit(0)
