import requests

def test_requests_version():
    version = requests.__version__
    assert version >= '2.26.0', f"Requests version {version} is outdated"
