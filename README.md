# Fake UserAgent Package - Issue #287 Fix

## Overview

This package provides fake User-Agent strings for web scraping and testing purposes. This version fixes Issue #287 by updating outdated User-Agent data and adding support for fetching real-world User-Agents from the user-agents.net API.

## Issue #287 Background

The original package contained severely outdated User-Agent strings:
- Chrome version 114 (from mid-2023)
- Firefox and other browsers similarly outdated
- Data source `techblog.willshouse.com` was offline
- Bundled data was from mid-2023

## What Was Fixed

### Version Updates
- **Chrome**: Updated from 114 to 121+ (Feb 2024 baseline)
- **Firefox**: Updated to 122+
- **Edge**: Updated to 121+
- **Safari**: Updated to modern versions
- All fallback User-Agent strings and metadata updated consistently

### API Support
Added support for fetching up-to-date User-Agents from `user-agents.net` API:
- Endpoint: `https://user-agents.net/download?browser={browser}&version={version}&limit={limit}`
- Allows specifying browser and version for targeted fetching
- Fallback to bundled data if API is unavailable
- No usage-frequency statistics required

## Installation

```bash
pip install -r requirements.txt
```

No external dependencies required - uses only Python standard library.

## Usage

### Basic Usage
```python
from fake import UserAgent

ua = UserAgent()
print(ua.chrome)    # Random Chrome UA
print(ua.firefox)   # Random Firefox UA
print(ua.random)    # Random UA from any browser
```

### API Usage
```python
# Use API for fresh User-Agents
ua = UserAgent(use_api=True, api_browser="chrome", api_version="121", api_limit=50)
print(ua.chrome)
```

### Advanced Options
```python
ua = UserAgent(
    browsers=['chrome', 'firefox'],  # Limit to specific browsers
    os=['windows', 'linux'],         # Limit to specific OS
    min_percentage=1.0,              # Minimum usage percentage
    use_api=True,                    # Enable API fetching
    api_browser="chrome",            # API browser filter
    api_version="121",               # API version filter
    api_limit=100                    # Max UAs to fetch
)
```

## Testing

### Run Tests
```bash
# Windows
run_tests.bat

# Unix-like
./run_tests.sh
```

Or manually:
```bash
python test_simple.py
```

### Test Coverage
- Basic functionality (all browsers work)
- Browser info objects
- Version validation (Chrome >= 121)
- API support (when network available)

## Environment Setup

1. Clone/download the code
2. Install requirements: `pip install -r requirements.txt`
3. Run tests: `python test_simple.py`

## Files Structure

```
fake.py          # Main UserAgent class
utils.py         # Data loading and API functions
settings.py      # Configuration constants
errors.py        # Custom exceptions
log.py           # Logging setup
test_simple.py   # Basic tests
data/
  browsers.json  # Bundled User-Agent data
requirements.txt # Dependencies
README.md        # This file
run_tests.*      # Test runners
```

## API Details

The user-agents.net API provides real-world User-Agent strings without usage statistics. When enabled:

1. Attempts to fetch UAs from API
2. Parses UA strings to extract browser/version/OS info
3. Assigns dummy percentages (1.0) since API doesn't provide them
4. Falls back to bundled data if API fails

## Verification

After running tests, you should see:
- ✓ All basic tests passed
- ✓ Browser info tests passed
- ✓ Chrome version X is up to date (X >= 121)
- ✓ API support test passed (or warning if network unavailable)

## Compatibility

- Python 3.6+
- Windows, macOS, Linux
- No external dependencies