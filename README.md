Issue #287 — Fix outdated bundled user-agents and add modern API source

Overview

This small reproduction updates the bundled user-agent data (previously stale: Chrome 114–117, older Firefox/Safari/Edge entries) and adds support for the user-agents.net download API so callers can fetch real-world, up-to-date user-agent strings by browser/version.

What was outdated

- The bundled dataset contained many Chrome entries at 114–117 and older Firefox/Safari/Edge entries.
- The default fallback user-agent in `fake.py` used Chrome 114.

What was fixed

- All bundled Chrome entries were bumped to modern values (121+ baseline) and other browsers were updated to recent versions.
- The default fallback UA and fallback metadata in `fake.py` now use Chrome 121.0.
- A helper `fetch_from_user_agents_net` was added to `utils.py` to construct (and optionally perform) requests to:
  `https://user-agents.net/download?browser={browser}&version={version}&limit={limit}`
- Tests were updated to enforce the Chrome >= 121 baseline and to verify the API helper builds correct URLs.

How the user-agents.net API support works

- Use `from utils import fetch_from_user_agents_net`.
- Call `fetch_from_user_agents_net("chrome", 121, limit=10, do_request=False)` to get the fully formed URL (safe for offline or unit tests).
- Set `do_request=True` to perform a simple HTTP GET and receive a list of user-agent strings (one per non-empty line). Network failures are converted to `FakeUserAgentError`.

Environment & quick setup

- This project uses only Python standard library modules; no additional packages are required to run the tests.
- If you want to fetch from the remote API during development, ensure the host has network access.

Run tests

- From the repository root run (POSIX):
  ./run_tests.sh

- On Windows (PowerShell / cmd):
  run_tests.bat

Files added/modified

- Modified: `fake.py`, `utils.py`, `data/browsers.json`, `test_simple.py`
- Added: `README.md`, `run_tests.sh`, `run_tests.bat`, `requirements.txt`

Verification

- Run the test script. The updated tests assert Chrome >= 121 and verify the API URL builder.
- Optionally, try fetching live data:

  from utils import fetch_from_user_agents_net
  fetch_from_user_agents_net("chrome", 125, limit=5, do_request=True)

If the network is available the call will return a list of user-agent strings from user-agents.net.