"""
Simple test to verify the issue exists and the code works
"""

from fake import UserAgent


def test_basic():
    """Test that UserAgent class works"""
    ua = UserAgent()
    
    # Test various browsers
    assert ua.chrome is not None
    assert isinstance(ua.chrome, str)
    assert 'Mozilla' in ua.chrome
    
    assert ua.firefox is not None
    assert isinstance(ua.firefox, str)
    
    assert ua.edge is not None
    assert isinstance(ua.edge, str)
    
    assert ua.safari is not None
    assert isinstance(ua.safari, str)
    
    assert ua.random is not None
    assert isinstance(ua.random, str)
    
    print("✓ All basic tests passed!")


def test_browser_info():
    """Test getBrowser methods"""
    ua = UserAgent()
    
    chrome_info = ua.getChrome
    assert isinstance(chrome_info, dict)
    assert 'useragent' in chrome_info
    assert 'browser' in chrome_info
    assert 'version' in chrome_info
    assert chrome_info['browser'] == 'chrome'
    
    print("✓ Browser info tests passed!")


def test_outdated_versions():
    """Assert bundled Chrome versions are modern (>= 121)."""
    ua = UserAgent()

    chrome_info = ua.getChrome
    chrome_version = chrome_info['version']

    assert isinstance(chrome_version, (int, float))
    assert chrome_version >= 121.0, (
        f"Bundled Chrome version is outdated: {chrome_version} (expected >= 121)"
    )


def test_api_source_integration(monkeypatch):
    """When configured to use the user-agents.net source, returned UAs come from the API."""
    sample = [
        {
            'percent': 10.0,
            'useragent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36',
            'system': 'Chrome 130.0 Win10',
            'browser': 'chrome',
            'version': 130.0,
            'os': 'win10',
        }
    ]

    # monkeypatch the remote fetch to return our controlled sample
    import utils

    monkeypatch.setattr(utils, 'fetch_remote', lambda **kw: sample)

    ua = UserAgent(use_api=True, api_version=130)
    chrome_info = ua.getChrome

    assert chrome_info['version'] == 130.0
    assert 'Chrome/130' in chrome_info['useragent']


def test_fallback_metadata_updated():
    """Fallback values and metadata no longer reference Chrome 114."""
    ua = UserAgent()
    # force the data list empty to trigger fallback path
    ua.data_browsers = []

    info = ua.getBrowser('chrome')
    assert '114' not in info['useragent']
    assert info['version'] >= 121.0
    assert '114' not in ua.fallback
    assert 'Chrome' in ua.fallback

if __name__ == "__main__":
    print("\nRunning tests for Issue #287...\n")
    test_basic()
    test_browser_info()
    test_outdated_versions()
    print("\nAll tests completed!\n")
