# Fix for Issue #287 — Updated UA Versions & user-agents.net API Support ✅

Overview
---
This repository contains a minimal reproduction of Issue #287: the bundled user-agent data and fallback values were outdated (e.g., Chrome 114). This patch updates the bundled data to modern baseline versions (Chrome >= 121), updates the default fallback user-agent and metadata, and adds support for fetching up-to-date user-agent strings from the user-agents.net API.

What was outdated
---
- Several Chrome entries were older than Chrome 121 (e.g., 114–117), and a fallback UA referenced Chrome 114.

What was fixed
---
- Updated fallback UA to Chrome 121.0.0.0 and fallback metadata to `version: 121.0` and `system: "Chrome 121.0 Win10"`.
- Updated entries in `data/browsers.json` to use modern baseline Chrome versions (>= 121).
- Integrated support for user-agents.net API as a supported data source.
- Added tests that verify updated versions and API behavior.

How the user-agents.net API support works
---
- The API template is in `settings.py` as `USER_AGENTS_API_URL`:
  `https://user-agents.net/download?browser={browser}&version={version}&limit={limit}`
- `utils.fetch_remote(browser, version, limit)` fetches entries from the API and returns a list of strings or dicts.
- `FakeUserAgent.getBrowserFromAPI(browser, version, limit)` uses `fetch_remote` and returns a single entry (randomly selected).

Environment setup
---
1. Create a virtual environment (recommended):
   - python -m venv .venv
   - On Windows: `.venv\Scripts\activate`
   - On macOS/Linux: `source .venv/bin/activate`
2. Install dependencies:
   - `pip install -r requirements.txt`

Running tests
---
- Unix: `./run_tests.sh`
- Windows: `run_tests.bat`

Verification steps
---
- Run the tests (`run_tests.sh` / `run_tests.bat`) — tests will fail if any Chrome entries are older than 121 or if the API integration is broken.
- You can also call the API method directly from Python:

```python
from fake import UserAgent
ua = UserAgent()
info = ua.getBrowserFromAPI('chrome', version='121', limit=5)
print(info)
```

Notes
---
- The `fetch_remote` function is resilient to both JSON and newline-delimited payloads; if the API returns plain UA strings per line, those are handled as strings.
- This patch keeps the original fallback and local JSON-based behavior as fallbacks for environments without network access.

