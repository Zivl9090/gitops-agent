"""Regression test ensuring `requests` is pinned to a non-vulnerable version.

requests==2.19.0 is affected by known CVEs (e.g. CVE-2018-18074). This test
fails against the original vulnerable pin and passes once requirements.txt
pins requests to a patched release.
"""
import re
from pathlib import Path

from packaging.version import Version

REQUIREMENTS_PATH = Path(__file__).resolve().parents[1] / "requirements.txt"

# Highest known-vulnerable release line; any pinned version at or below this
# is considered insecure for this regression test.
MIN_SAFE_REQUESTS_VERSION = Version("2.31.0")


def _get_requests_pin(requirements_text: str) -> str:
    for line in requirements_text.splitlines():
        line = line.strip()
        match = re.match(r"^requests==([\w.]+)$", line)
        if match:
            return match.group(1)
    raise AssertionError("requests==<version> pin not found in requirements.txt")


def test_requests_is_not_pinned_to_vulnerable_version():
    requirements_text = REQUIREMENTS_PATH.read_text()
    pinned_version = Version(_get_requests_pin(requirements_text))

    assert pinned_version >= MIN_SAFE_REQUESTS_VERSION, (
        f"requests is pinned to {pinned_version}, which is a known-vulnerable "
        f"release; expected at least {MIN_SAFE_REQUESTS_VERSION}"
    )
