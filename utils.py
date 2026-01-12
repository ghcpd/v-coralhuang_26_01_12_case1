import json
import os
import urllib.request
import urllib.error

from log import logger
from errors import FakeUserAgentError

str_types = (str,)


# Load all lines from browser.json file
# Returns array of objects
def load(use_external_data=False):
    data, ret = [], None
    
    # Try to load from external API if requested
    if use_external_data:
        try:
            data = load_from_external_api()
            if data:
                ret = data
                logger.info("Successfully loaded data from user-agents.net API")
        except Exception as exc:
            logger.warning(
                "Unable to fetch data from external API, falling back to local data.",
                exc_info=exc,
            )
    
    # Fall back to local data if external data not requested or failed
    if not ret:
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


def load_from_external_api():
    """
    Load User-Agent data from user-agents.net API
    
    The API endpoint is: https://user-agents.net/download
    Query parameters:
    - browser: chrome, firefox, edge, safari, etc.
    - version: version number (e.g., 121, 131)
    - limit: number of results to return
    
    Returns a list of user agent dictionaries compatible with the internal format.
    """
    browsers_config = [
        {"browser": "chrome", "version": 131, "limit": 15},
        {"browser": "firefox", "version": 133, "limit": 10},
        {"browser": "edge", "version": 131, "limit": 8},
        {"browser": "safari", "version": 18, "limit": 7},
    ]
    
    all_data = []
    
    for config in browsers_config:
        browser = config["browser"]
        version = config["version"]
        limit = config["limit"]
        
        try:
            url = f"https://user-agents.net/download?browser={browser}&version={version}&limit={limit}"
            
            # Make the request with a timeout
            req = urllib.request.Request(
                url,
                headers={"User-Agent": "fake-useragent-python/1.4.0"}
            )
            
            with urllib.request.urlopen(req, timeout=10) as response:
                content = response.read().decode('utf-8')
                
                # Parse the response - each line is a user agent string
                user_agents = [line.strip() for line in content.splitlines() if line.strip()]
                
                # Convert to our internal format
                for idx, ua in enumerate(user_agents):
                    # Determine OS from the UA string
                    os_name = detect_os_from_ua(ua)
                    
                    # Create a percentage distribution (higher for earlier entries)
                    percent = max(0.5, 5.0 - (idx * 0.3))
                    
                    entry = {
                        "percent": round(percent, 1),
                        "useragent": ua,
                        "system": f"{browser.capitalize()} {version}.0 {os_name}",
                        "browser": browser,
                        "version": float(version),
                        "os": os_name.lower(),
                    }
                    all_data.append(entry)
                    
        except urllib.error.URLError as e:
            logger.warning(f"Failed to fetch {browser} v{version} from API: {e}")
        except Exception as e:
            logger.warning(f"Error processing {browser} v{version} from API: {e}")
    
    return all_data


def detect_os_from_ua(ua_string):
    """Detect OS from user agent string"""
    ua_lower = ua_string.lower()
    
    if "windows nt 10" in ua_lower or "win64" in ua_lower:
        return "win10"
    elif "windows nt 6.1" in ua_lower:
        return "win7"
    elif "macintosh" in ua_lower or "mac os x" in ua_lower:
        return "macos"
    elif "linux" in ua_lower or "x11" in ua_lower:
        return "linux"
    elif "cros" in ua_lower:
        return "chromeos"
    else:
        return "unknown"
