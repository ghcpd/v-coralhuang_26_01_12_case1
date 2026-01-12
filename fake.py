import random

import settings
from errors import FakeUserAgentError
from log import logger
from utils import load, str_types


class FakeUserAgent:
    def __init__(
        self,
        browsers=["chrome", "edge", "firefox", "safari"],
        os=["windows", "macos", "linux"],
        min_percentage=0.0,
        fallback="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
        safe_attrs=tuple(),
        use_api=False,
        api_version=None,
        api_limit=5,
        api_endpoint=None,
    ):
        # Check inputs
        assert isinstance(browsers, (list, str)), "browsers must be list or string"
        if isinstance(browsers, str):
            browsers = [browsers]
        self.browsers = browsers

        assert isinstance(os, (list, str)), "OS must be list or string"
        if isinstance(os, str):
            os = [os]
        # OS replacement (windows -> [win10, win7])
        self.os = []
        for os_name in os:
            if os_name in settings.OS_REPLACEMENTS:
                self.os.extend(settings.OS_REPLACEMENTS[os_name])
            else:
                self.os.append(os_name)

        assert isinstance(
            min_percentage, float
        ), "Minimum usage percentage must be float"
        self.min_percentage = min_percentage

        assert isinstance(fallback, str), "fallback must be string"
        self.fallback = fallback

        assert isinstance(
            safe_attrs, (list, set, tuple)
        ), "safe_attrs must be list\\tuple\\set of strings or unicode"

        if safe_attrs:
            str_types_safe_attrs = [isinstance(attr, str_types) for attr in safe_attrs]

            assert all(
                str_types_safe_attrs
            ), "safe_attrs must be list\\tuple\\set of strings or unicode"
        self.safe_attrs = set(safe_attrs)

        # API / remote options (opt-in)
        self.use_api = bool(use_api)
        self.api_version = api_version
        self.api_limit = int(api_limit)
        self.api_endpoint = api_endpoint or settings.USER_AGENTS_NET_URL

        # Next, load our local data file into memory (browsers.json)
        self.data_browsers = load()

    # This method will return an object
    # Usage: ua.getBrowser('firefox')
    def getBrowser(self, request):
        try:
            # Handle request value
            for value, replacement in settings.REPLACEMENTS.items():
                request = request.replace(value, replacement)
            request = request.lower()
            request = settings.SHORTCUTS.get(request, request)

            # If API usage is enabled, attempt to fetch fresh data from the remote source.
            source_list = []
            if self.use_api:
                try:
                    source_list = load_remote = __import__("utils").fetch_remote(
                        browser=request,
                        version=self.api_version,
                        limit=self.api_limit,
                        endpoint=self.api_endpoint,
                    ) or []
                except Exception as exc:  # fallback to local data on any remote failure
                    logger.warning(
                        "remote user-agent source failed, falling back to bundled data",
                        exc_info=exc,
                    )
                    source_list = []

            # If remote source provided usable entries, prefer it exclusively for
            # the requested browser so API-backed retrieval is deterministic and
            # testable. Otherwise fall back to the bundled dataset.
            source = source_list if source_list else self.data_browsers

            if request == "random":
                filtered_browsers = list(
                    filter(
                        lambda x: x["browser"] in self.browsers
                        and x["os"] in self.os
                        and x.get("percent", 0) >= self.min_percentage,
                        source,
                    )
                )
            else:
                filtered_browsers = list(
                    filter(
                        lambda x: x["browser"] == request
                        and x["os"] in self.os
                        and x.get("percent", 0) >= self.min_percentage,
                        source,
                    )
                )

            # Pick a random browser user-agent from the filtered browsers
            # And return the full dict
            return random.choice(filtered_browsers)  # noqa: S311
        except (KeyError, IndexError):
            if self.fallback is None:
                raise FakeUserAgentError(
                    f"Error occurred during getting browser: {request}"
                )  # noqa
            else:
                logger.warning(
                    f"Error occurred during getting browser: {request}, "
                    "but was suppressed with fallback.",
                )
                # Return fallback object
                return {
                    "useragent": self.fallback,
                    "system": "Chrome 124.0 Win10",
                    "browser": "chrome",
                    "version": 124.0,
                    "os": "win10",
                }

    # This method will use the method below, returning a string
    # Usage: ua['random']
    def __getitem__(self, attr):
        return self.__getattr__(attr)

    # This method will returns a string
    # Usage: ua.random
    def __getattr__(self, attr):
        if attr in self.safe_attrs:
            return super(UserAgent, self).__getattr__(attr)

        try:
            # Handle input value
            for value, replacement in settings.REPLACEMENTS.items():
                attr = attr.replace(value, replacement)
            attr = attr.lower()
            attr = settings.SHORTCUTS.get(attr, attr)

            # Remote-first merge (if enabled) — same behavior as getBrowser
            source_list = []
            if self.use_api:
                try:
                    source_list = __import__("utils").fetch_remote(
                        browser=attr,
                        version=self.api_version,
                        limit=self.api_limit,
                        endpoint=self.api_endpoint,
                    ) or []
                except Exception as exc:
                    logger.warning(
                        "remote user-agent source failed, falling back to bundled data",
                        exc_info=exc,
                    )
                    source_list = []

            merged = source_list + self.data_browsers

            if attr == "random":
                filtered_browsers = list(
                    filter(
                        lambda x: x["browser"] in self.browsers
                        and x["os"] in self.os
                        and x.get("percent", 0) >= self.min_percentage,
                        merged,
                    )
                )
            else:
                filtered_browsers = list(
                    filter(
                        lambda x: x["browser"] == attr
                        and x["os"] in self.os
                        and x.get("percent", 0) >= self.min_percentage,
                        merged,
                    )
                )

            # Pick a random browser user-agent from the filtered browsers
            # And return the useragent string.
            return random.choice(filtered_browsers).get("useragent")  # noqa: S311
        except (KeyError, IndexError):
            if self.fallback is None:
                raise FakeUserAgentError(
                    f"Error occurred during getting browser: {attr}"
                )  # noqa
            else:
                logger.warning(
                    f"Error occurred during getting browser: {attr}, "
                    "but was suppressed with fallback.",
                )

                return self.fallback

    @property
    def chrome(self):
        return self.__getattr__("chrome")

    @property
    def googlechrome(self):
        return self.chrome

    @property
    def edge(self):
        return self.__getattr__("edge")

    @property
    def firefox(self):
        return self.__getattr__("firefox")

    @property
    def ff(self):
        return self.firefox

    @property
    def safari(self):
        return self.__getattr__("safari")

    @property
    def random(self):
        return self.__getattr__("random")

    # The following 'get' methods return an object rather than only the UA string
    @property
    def getFirefox(self):
        return self.getBrowser("firefox")

    @property
    def getChrome(self):
        return self.getBrowser("chrome")

    @property
    def getEdge(self):
        return self.getBrowser("edge")

    @property
    def getSafari(self):
        return self.getBrowser("safari")

    @property
    def getRandom(self):
        return self.getBrowser("random")


# common alias
UserAgent = FakeUserAgent
