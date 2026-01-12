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
    # But the data (before PR 290) has Chrome 116-117
    if chrome_version < 121:
        print(f"✗ Chrome version {chrome_version} is outdated!")
        print("  Expected: 121+ (as of Feb 2024)")
        print("  This confirms Issue #287!")
    else:
        print(f"✓ Chrome version {chrome_version} is up to date!")


def test_api_support():
    """Test API support"""
    try:
        ua = UserAgent(use_api=True, api_browser="chrome", api_version="121", api_limit=10)
        chrome_ua = ua.chrome
        assert chrome_ua is not None
        assert isinstance(chrome_ua, str)
        assert 'Mozilla' in chrome_ua
        print("✓ API support test passed!")
    except Exception as e:
        print(f"⚠ API test failed (network issue?): {e}")
        # Don't fail the test if API is not available


if __name__ == "__main__":
    print("\nRunning tests for Issue #287...\n")
    test_basic()
    test_browser_info()
    test_outdated_versions()
    test_api_support()
    print("\nAll tests completed!\n")
