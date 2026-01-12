import json
import os

from log import logger
from errors import FakeUserAgentError
import settings


def fetch_remote(browser, version=None, limit=5, timeout=5):
    """Fetch user-agent strings from the user-agents.net API.

    Returns a list of either strings or dicts depending on API response.
    """
    try:
        import requests
    except Exception as exc:  # pragma: no cover - missing optional dependency
        logger.warning("requests package is not installed; cannot fetch remote user-agents", exc_info=exc)
        raise FakeUserAgentError("requests package not available") from exc

    url = settings.USER_AGENTS_API_URL.format(browser=browser, version=version or "", limit=limit)
    try:
        resp = requests.get(url, timeout=timeout)
        resp.raise_for_status()
        # Try JSON first
        try:
            data = resp.json()
            if isinstance(data, list):
                return data
        except Exception:
            # Fallback to newline-delimited payload or plain text lines
            lines = resp.text.splitlines()
            results = []
            for line in lines:
                line = line.strip()
                if not line:
                    continue
                try:
                    results.append(json.loads(line))
                except Exception:
                    results.append(line)
            return results
    except Exception as exc:
        logger.warning("Unable to fetch remote user-agents API", exc_info=exc)
        raise FakeUserAgentError("Unable to fetch remote user-agents API") from exc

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
