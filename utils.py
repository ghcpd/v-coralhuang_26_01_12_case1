import json
import os

from log import logger
from errors import FakeUserAgentError

str_types = (str,)


# Load all lines from browser.json file
# Returns array of objects
def load():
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


def fetch_from_api(browser, version=None, limit=100, timeout=5):
    """Fetch user-agent data from the configured external API.
    Returns a list of dicts containing at least 'useragent' key.
    Raises FakeUserAgentError on unrecoverable errors."""
    try:
        try:
            import requests
        except Exception as exc:
            logger.warning("The 'requests' package is required to use the API.", exc_info=exc)
            raise FakeUserAgentError("The 'requests' package is required to use the API") from exc

        params = {"browser": browser, "limit": limit}
        if version:
            params["version"] = version
        api_url = getattr(__import__('settings'), 'USER_AGENTS_API', "https://user-agents.net/download")
        resp = requests.get(api_url, params=params, timeout=timeout)
        resp.raise_for_status()
        # Try JSON response
        try:
            data = resp.json()
            if isinstance(data, list):
                return data
            if isinstance(data, dict):
                # find first list value
                for v in data.values():
                    if isinstance(v, list):
                        return v
                return []
        except ValueError:
            # Not JSON; parse lines (newline-delimited JSON or raw UAs)
            lines = [line.strip() for line in resp.text.splitlines() if line.strip()]
            results = []
            import json
            for line in lines:
                try:
                    results.append(json.loads(line))
                except Exception:
                    results.append({"useragent": line})
            return results
    except Exception as exc:
        logger.warning("Failed to fetch from user-agents API.", exc_info=exc)
        raise
