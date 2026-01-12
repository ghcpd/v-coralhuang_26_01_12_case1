# fake-useragent — Issue #287 fix

✅ What I changed

- Removed outdated Chrome 114/113 references from bundled data and code.
- Updated bundled Chrome user-agents to modern versions (≥ 121) and kept metadata consistent.
- Added opt-in support for fetching real-world User-Agent strings from the user-agents.net API.
- Preserved existing fallback behavior; fallback UA and metadata updated to a modern Chrome.
- Added tests that verify version updates, fallback behavior, and API integration.

Why

Issue #287 reported that the package ships with stale user-agents (Chrome 114) and the primary upstream data source is offline. This patch modernizes the bundled data and adds an alternative, usable API source.

Quick usage

- Use bundled data (default):

  from fake import UserAgent
  ua = UserAgent()
  print(ua.chrome)

- Use the user-agents.net API (opt-in):

  ua = UserAgent(use_api=True, api_version=125, api_limit=10)
  print(ua.getChrome)

Notes

- The remote source is opt-in and will not break existing behavior if unavailable — the code falls back to bundled data automatically.
- Because user-agents.net does not publish usage-frequency stats, fetched entries are normalized and assigned a sensible default `percent` so they can be used by filters.

How to run

Prereqs: Python 3.8+ (no non-stdlib runtime deps required for core functionality).

Install test deps:

    python -m pip install -r requirements.txt

Run tests (cross-platform):

- Unix/macOS: ./run_tests.sh
- Windows (cmd.exe): run_tests.bat

What to verify for Issue #287

- No Chrome 114 appears in the repository or runtime data.
- Bundled `getChrome` returns version >= 121.
- API usage (opt-in) returns remote user-agents when available and falls back silently when not.

Security & reliability

- Remote fetch is performed with a short timeout and errors are logged and ignored (local data used instead).
- The public API of `UserAgent` is unchanged; new options are opt-in.

Files changed (high level)

- `fake.py`, `utils.py`, `settings.py`, `data/browsers.json`, `test_simple.py`
- Added: `README.md`, `requirements.txt`, `run_tests.sh`, `run_tests.bat`

If you'd like, I can open a PR message and suggest a concise changelog for maintainers.