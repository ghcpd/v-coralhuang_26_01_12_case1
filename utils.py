import json
import os

from log import logger
from errors import FakeUserAgentError

import json
import urllib.request
import urllib.parse
from typing import List, Dict, Optional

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


def _detect_os_from_ua(ua: str) -> str:
    ua = ua.lower()
    if 'windows' in ua or 'win64' in ua or 'win32' in ua:
        return 'win10'
    if 'mac os x' in ua or 'macintosh' in ua:
        return 'macos'
    if 'cros' in ua or 'chromeos' in ua:
        return 'chromeos'
    if 'android' in ua:
        return 'android'
    if 'linux' in ua:
        return 'linux'
    if 'iphone' in ua or 'ipad' in ua:
        return 'ios'
    return 'unknown'


def _parse_version_from_ua(ua: str, browser: str) -> Optional[float]:
    # crude parse: look for 'Chrome/123' or 'Firefox/123'
    try:
        token = browser.capitalize() + '/'
        idx = ua.find(token)
        if idx == -1:
            token = browser + '/'
            idx = ua.find(token)
        if idx == -1:
            return None
        start = idx + len(token)
        end = start
        while end < len(ua) and (ua[end].isdigit() or ua[end] == '.'):
            end += 1
        ver = ua[start:end].split('.')[0]
        return float(ver)
    except Exception:
        return None


def fetch_remote(browser: str, version: Optional[int] = None, limit: int = 5, endpoint: Optional[str] = None) -> List[Dict]:
    """Fetch user-agents from user-agents.net and normalize to local schema.

    This function is permissive: the remote source may return an array of strings
    or JSON objects. We normalize to dicts with keys: percent, useragent,
    system, browser, version, os.
    """
    if endpoint is None:
        raise FakeUserAgentError("No remote endpoint configured")

    params = {
        'browser': browser,
        'version': str(version) if version is not None else 'latest',
        'limit': str(int(limit)),
    }
    url = endpoint.format(browser=urllib.parse.quote(browser), version=params['version'], limit=params['limit'])

    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'fake-useragent-fetcher/1.0'})
        with urllib.request.urlopen(req, timeout=5) as resp:
            raw = resp.read().decode('utf-8')
    except Exception as exc:
        raise FakeUserAgentError(f"remote fetch failed: {exc}") from exc

    out: List[Dict] = []
    # Try parsing as JSON array
    try:
        parsed = json.loads(raw)
        if isinstance(parsed, list):
            items = parsed
        elif isinstance(parsed, dict) and 'data' in parsed and isinstance(parsed['data'], list):
            items = parsed['data']
        else:
            items = [parsed]
    except Exception:
        # fallback: assume newline-delimited JSON or plain lines
        items = []
        for line in raw.splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                items.append(json.loads(line))
            except Exception:
                items.append(line)

    # Normalize
    for item in items[:limit]:
        if isinstance(item, dict):
            ua = item.get('useragent') or item.get('ua') or item.get('string') or ''
        else:
            ua = str(item)

        if not ua:
            continue

        ver = None
        if version is not None:
            try:
                ver = float(version)
            except Exception:
                ver = None
        if ver is None:
            ver = _parse_version_from_ua(ua, browser) or 0.0

        out.append(
            {
                'percent': round(100.0 / max(1, min(len(items), limit)), 2),
                'useragent': ua,
                'system': f"{browser.capitalize()} {int(ver)}.0",
                'browser': browser,
                'version': float(ver),
                'os': _detect_os_from_ua(ua),
            }
        )

    if not out:
        raise FakeUserAgentError('remote source returned no usable user-agents')

    return out
