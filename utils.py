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


def fetch_from_user_agents_net(browser, version, limit=10, do_request=False):
    """Builds (and optionally performs) a request to the user-agents.net download API.

    The API endpoint used is:
      https://user-agents.net/download?browser={browser}&version={version}&limit={limit}

    If do_request is False the function only returns the fully-formed URL (safe for unit tests
    and offline runs). If do_request is True the function will perform a simple HTTP GET and
    return a list of user-agent strings (one per non-empty line).
    """
    # Basic validation
    if not browser or not version:
        raise FakeUserAgentError("browser and version are required")

    browser = str(browser).lower()
    version = str(version)
    limit = int(limit)

    base = "https://user-agents.net/download"
    params = {"browser": browser, "version": version, "limit": limit}

    # Build URL
    import urllib.parse
    import urllib.request
    from urllib.error import URLError

    url = base + "?" + urllib.parse.urlencode(params)

    if not do_request:
        return url

    # Perform request and return parsed lines
    try:
        with urllib.request.urlopen(url, timeout=10) as resp:
            data = resp.read().decode("utf-8", errors="ignore")
            lines = [line.strip() for line in data.splitlines() if line.strip()]
            if not lines:
                raise FakeUserAgentError("No user-agents returned from remote API")
            return lines
    except URLError as exc:
        logger.warning("Unable to fetch data from user-agents.net", exc_info=exc)
        raise FakeUserAgentError("Error fetching remote user-agents") from exc
