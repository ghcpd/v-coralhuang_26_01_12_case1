# Fix for Issue #287 — Modernize User-Agent Data and Add user-agents.net API Source

✅ **Summary**

This change addresses Issue #287 by:
- Updating bundled User-Agent strings and metadata to modern versions (Chrome baseline ≥ 121).
- Replacing outdated fallback UA (Chrome 114) with a modern fallback (Chrome 121).
- Adding support for the user-agents.net API (https://user-agents.net/download) as a data source.
- Ensuring backward-compatible fallback behavior when external API is unavailable.

🔧 **What was outdated**
- Multiple Chrome entries and the default fallback referenced older Chrome versions (114–117).
- The bundled `data/browsers.json` contained mid-2023 UA samples.

✅ **What was fixed**
- All Chrome references in bundled data bumped to a modern baseline (≥ 121).
- `fake.py` default fallback UA updated to Chrome 121 and fallback metadata now reports `version: 121.0` and `system: "Chrome 121.0 Win10"`.
- Implemented `fetch_from_api` in `utils.py` and `getBrowserFromAPI` in `FakeUserAgent` to fetch UAs from user-agents.net.
- Tests updated to check for modern Chrome versions and API method presence.

API integration details
- Configuration: `settings.USER_AGENTS_API` defaults to `https://user-agents.net/download`.
- Usage: `UserAgent().getBrowserFromAPI(browser, version=None, limit=50)` returns a single UA record (falls back to local data if the API is unreachable or returns no results).
- Because the external API doesn’t provide usage-frequency stats, entries are returned with `percent: 0.0` where necessary. This does not block usage.

📦 **Environment & tests**
- Added `requirements.txt` (requests) and run scripts:
  - Unix: `./run_tests.sh`
  - Windows: `run_tests.bat`

How to verify
1. Install requirements: `python -m pip install -r requirements.txt`.
2. Run tests: `python test_simple.py` or use `run_tests.sh`/`run_tests.bat`.
3. Check outputs; tests assert Chrome version >= 121 and presence of API support.

If you want to test the API fetch live, call:

```python
from fake import UserAgent
ua = UserAgent()
print(ua.getBrowserFromAPI('chrome', version=121, limit=5))
```

If network access is unavailable, `getBrowserFromAPI` will fall back to the local bundled data.

---

If you'd like, I can also add a small CLI helper to sample many UAs from the external API and persist them into `data/browsers.json` in a controlled way.
