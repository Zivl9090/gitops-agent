"""Regression test ensuring `requests` is pinned to a patched, non-vulnerable version.

The original requirements.txt pinned requests==2.19.0, which is affected by
several known CVEs (e.g. CVE-2018-18074, CVE-2023-32681, CVE-2024-35195).
This test fails against the vulnerable pin and passes once requests is
upgraded to a fixed release.
"""
import re
from pathlib import Path

from packaging.version import Version

REPO_ROOT = Path(__file__).resolve().parent.parent
REQUIREMENTS_FILE = REPO_ROOT / "requirements.txt"

# Last known vulnerable release; any version <= this is considered insecure.
MIN_SAFE_REQUESTS_VERSION = Version("2.32.0")


def _get_pinned_requests_version() -> Version:
    content = REQUIREMENTS_FILE.read_text()
    for line in content.splitlines():
        line = line.strip()
        match = re.match(r"^requests==([\w.]+)$", line)
        if match:
            return Version(match.group(1))
    raise AssertionError("requests pin not found in requirements.txt")


def test_requests_version_is_not_pinned_to_vulnerable_release():
    version = _get_pinned_requests_version()
    assert version > MIN_SAFE_REQUESTS_VERSION, (
        f"requests is pinned to {version}, which is a known-vulnerable "
        f"release (<= {MIN_SAFE_REQUESTS_VERSION}). Upgrade to a patched "
        "version."
    )
