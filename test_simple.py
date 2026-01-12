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
    """Test that demonstrates outdated versions"""
    ua = UserAgent()
    
    chrome_info = ua.getChrome
    chrome_version = chrome_info['version']
    
    # As of Feb 2024, Chrome should be around version 121+
    # Ensure that the bundled data has been updated
    assert chrome_version >= 121.0, f"Chrome version {chrome_version} is outdated (expected >=121)"
    print(f"✓ Chrome version {chrome_version} is up to date!")


def test_api_support():
    """Test that API integration doesn't break local behavior and method exists."""
    ua = UserAgent(use_api=True)
    assert hasattr(ua, 'getBrowserFromAPI')
    info = ua.getChrome
    assert isinstance(info, dict)
    assert info['browser'] == 'chrome'
    assert info['version'] >= 121.0
    print("✓ API support smoke test passed!")


def test_fallback_metadata():
    """Test that fallback metadata is modern and used on error"""
    ua = UserAgent()
    # Request a non-existent browser to trigger fallback
    fb = ua.getBrowser('nonexistent')
    assert fb['browser'] == 'chrome'
    assert fb['version'] >= 121.0
    assert 'Chrome 121.0' in fb['system']
    print("✓ Fallback metadata test passed!")


if __name__ == "__main__":
    print("\nRunning tests for Issue #287...\n")
    test_basic()
    test_browser_info()
    test_outdated_versions()
    print("\nAll tests completed!\n")
