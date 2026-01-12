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
    """Test that demonstrates outdated versions and enforces the fix."""
    ua = UserAgent()

    chrome_info = ua.getChrome
    chrome_version = chrome_info["version"]

    # Enforce the baseline: Chrome should be >= 121 (Feb 2024 baseline)
    assert chrome_version >= 121.0, (
        f"Chrome version {chrome_version} is outdated — expected 121+ (Issue #287)"
    )


def test_user_agents_net_api_exists():
    """Verify that the user-agents.net API integration is available and builds correct URLs.

    This test intentionally does not perform a network request; it only checks that the
    helper builds the expected endpoint so tests can run offline.
    """
    from utils import fetch_from_user_agents_net

    url = fetch_from_user_agents_net("chrome", 121, limit=5, do_request=False)
    assert isinstance(url, str)
    assert "user-agents.net/download" in url
    assert "browser=chrome" in url
    assert "version=121" in url
    assert "limit=5" in url



if __name__ == "__main__":
    print("\nRunning tests for Issue #287...\n")
    test_basic()
    test_browser_info()
    test_outdated_versions()
    print("\nAll tests completed!\n")
