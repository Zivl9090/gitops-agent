"""Regression test ensuring `requests` is pinned to a non-vulnerable version.

`requests==2.19.0` is affected by several publicly known CVEs (e.g.
CVE-2018-18074, CVE-2023-32681). This test fails if requirements.txt pins
`requests` to a version older than the first release containing the fixes
for those CVEs, and passes once it is upgraded to a patched release.
"""
import re
from pathlib import Path

from packaging.version import Version

REQUIREMENTS_PATH = Path(__file__).resolve().parent.parent / "requirements.txt"

# 2.31.0 is the first release fixing CVE-2023-32681 (the most recent known
# vulnerability affecting `requests` at the time this test was written).
MIN_SAFE_REQUESTS_VERSION = Version("2.31.0")


def _get_pinned_requests_version() -> Version:
    contents = REQUIREMENTS_PATH.read_text()
    match = re.search(r"^requests==([\w.]+)\s*$", contents, re.MULTILINE)
    assert match, f"Could not find a pinned `requests` version in {REQUIREMENTS_PATH}"
    return Version(match.group(1))


def test_requests_version_is_not_vulnerable():
    pinned_version = _get_pinned_requests_version()
    assert pinned_version >= MIN_SAFE_REQUESTS_VERSION, (
        f"requests=={pinned_version} in requirements.txt is a known-vulnerable "
        f"version; it must be upgraded to at least {MIN_SAFE_REQUESTS_VERSION}"
    )
