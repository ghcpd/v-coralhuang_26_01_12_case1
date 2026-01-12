import json
import os
import re
import urllib.request
import urllib.error

from log import logger
from errors import FakeUserAgentError

str_types = (str,)


str_types = (str,)


def parse_useragent(ua_string):
    """Parse user agent string to extract browser, version, os"""
    ua_lower = ua_string.lower()
    
    # Extract browser and version
    browser = "unknown"
    version = 1.0
    os_name = "unknown"
    
    if "chrome" in ua_lower and "edg/" not in ua_lower and "opr/" not in ua_lower:
        browser = "chrome"
        # Find Chrome/version
        import re
        match = re.search(r'chrome/(\d+)\.(\d+)\.(\d+)\.(\d+)', ua_lower)
        if match:
            version = float(f"{match.group(1)}.{match.group(2)}")
    elif "firefox" in ua_lower:
        browser = "firefox"
        match = re.search(r'firefox/(\d+)\.(\d+)', ua_lower)
        if match:
            version = float(f"{match.group(1)}.{match.group(2)}")
    elif "edg/" in ua_lower:
        browser = "edge"
        match = re.search(r'edg/(\d+)\.(\d+)\.(\d+)\.(\d+)', ua_lower)
        if match:
            version = float(f"{match.group(1)}.{match.group(2)}")
    elif "safari" in ua_lower and "chrome" not in ua_lower:
        browser = "safari"
        # Safari version is tricky, often 605.1.15
        version = 1.0
    
    # Extract OS
    if "windows nt" in ua_lower:
        os_name = "win10"  # Assume Win10
    elif "macintosh" in ua_lower:
        os_name = "macos"
    elif "linux" in ua_lower:
        os_name = "linux"
    
    # System string
    system = f"{browser.capitalize()} {version} {os_name.capitalize()}"
    
    return {
        "browser": browser,
        "version": version,
        "os": os_name,
        "system": system
    }


def fetch_from_api(browser="chrome", version="121", limit=50):
    """Fetch user agents from user-agents.net API"""
    url = f"https://user-agents.net/download?browser={browser}&version={version}&limit={limit}"
    try:
        with urllib.request.urlopen(url) as response:
            data = response.read().decode('utf-8')
            ua_list = data.strip().split('\n')
            
        ret = []
        for ua in ua_list:
            if ua.strip():
                parsed = parse_useragent(ua)
                ret.append({
                    "percent": 1.0,  # Dummy percent since API doesn't provide
                    "useragent": ua,
                    "system": parsed["system"],
                    "browser": parsed["browser"],
                    "version": parsed["version"],
                    "os": parsed["os"]
                })
        return ret
    except urllib.error.URLError as e:
        logger.warning(f"Failed to fetch from API: {e}")
        return []


# Load all lines from browser.json file
# Returns array of objects
def load(use_api=False, browser="chrome", version="121", limit=50):
    if use_api:
        data = fetch_from_api(browser, version, limit)
        if data:
            return data
        # Fallback to local if API fails
    
    data, ret = [], None
    try:
        # For this reproduction, we'll load from the local data directory
        data_path = os.path.join(os.path.dirname(__file__), "data", "browsers.json")
        with open(data_path, 'r', encoding='utf-8') as file:
            json_lines = file.read()
            for line in json_lines.splitlines():
                if line.strip():  # Skip empty lines
                    data.append(json.loads(line))
        ret = data
    except Exception as exc:
        logger.warning(
            "Unable to find local data/json file or could not parse the contents.",
            exc_info=exc,
        )
        raise

    if not ret:
        raise FakeUserAgentError("Data list is empty", ret)

    if not isinstance(ret, list):
        raise FakeUserAgentError("Data is not a list ", ret)
    
    return ret
