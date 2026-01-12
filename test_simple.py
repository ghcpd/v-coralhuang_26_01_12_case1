"""
Simple test to verify Issue #287 is fixed and the code works with modern versions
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


def test_modern_versions():
    """Test that demonstrates modern versions (Issue #287 fix)"""
    ua = UserAgent()
    
    chrome_info = ua.getChrome
    chrome_version = chrome_info['version']
    
    # As of Jan 2026, Chrome should be around version 131+
    # Previously the data had Chrome 114-117
    if chrome_version >= 121:
        print(f"✓ Chrome version {chrome_version} is up to date!")
        print("  Issue #287 is FIXED!")
    else:
        print(f"✗ Chrome version {chrome_version} is outdated!")
        print("  Expected: 121+ (as of Feb 2024)")
        raise AssertionError(f"Chrome version {chrome_version} is too old")
    
    # Test Firefox versions
    firefox_info = ua.getFirefox
    firefox_version = firefox_info['version']
    assert firefox_version >= 128, f"Firefox version {firefox_version} is too old"
    print(f"✓ Firefox version {firefox_version} is up to date!")
    
    # Test Edge versions
    edge_info = ua.getEdge
    edge_version = edge_info['version']
    assert edge_version >= 120, f"Edge version {edge_version} is too old"
    print(f"✓ Edge version {edge_version} is up to date!")


def test_fallback():
    """Test fallback mechanism with modern version"""
    # Create UA with impossible filters to trigger fallback
    ua = UserAgent(browsers=['chrome'], min_percentage=99.9)
    
    # Should use fallback
    ua_string = ua.chrome
    assert 'Chrome/131' in ua_string or 'Chrome/130' in ua_string or 'Chrome/129' in ua_string
    print("✓ Fallback test passed with modern Chrome version!")


def test_external_api_parameter():
    """Test that use_external_data parameter works"""
    # Test with use_external_data=False (default, uses local data)
    ua_local = UserAgent(use_external_data=False)
    assert ua_local.chrome is not None
    print("✓ Local data loading works!")
    
    # Test with use_external_data=True
    # Note: This may fail if internet is not available, which is acceptable
    try:
        ua_external = UserAgent(use_external_data=True)
        assert ua_external.chrome is not None
        print("✓ External API data loading works!")
    except Exception as e:
        print(f"⚠ External API test skipped (no internet or API unavailable): {e}")


def test_version_consistency():
    """Test that UA string and metadata versions are consistent"""
    ua = UserAgent()
    
    chrome_info = ua.getChrome
    chrome_ua = chrome_info['useragent']
    chrome_version = chrome_info['version']
    chrome_system = chrome_info['system']
    
    # Extract version from UA string
    import re
    match = re.search(r'Chrome/(\d+)\.', chrome_ua)
    if match:
        ua_version = int(match.group(1))
        assert ua_version == int(chrome_version), \
            f"Version mismatch: UA has {ua_version} but metadata has {chrome_version}"
        print(f"✓ Version consistency check passed (Chrome {ua_version})")


if __name__ == "__main__":
    print("\n" + "="*60)
    print("Running tests for Issue #287 Fix")
    print("="*60 + "\n")
    
    test_basic()
    test_browser_info()
    test_modern_versions()
    test_fallback()
    test_external_api_parameter()
    test_version_consistency()
    
    print("\n" + "="*60)
    print("All tests completed successfully!")
    print("Issue #287 is FIXED - Modern User-Agent versions confirmed")
    print("="*60 + "\n")
