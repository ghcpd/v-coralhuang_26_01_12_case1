__version__ = "1.4.0"  # Simplified for this reproduction

# Remote user-agents.net endpoint (opt-in). The format supports
# browser, version and limit placeholders.
USER_AGENTS_NET_URL = (
    "https://user-agents.net/download?browser={browser}&version={version}&limit={limit}"
)

REPLACEMENTS = {
    " ": "",
    "_": "",
}

OS_REPLACEMENTS = {
    "windows": ["win10", "win7"],
}

SHORTCUTS = {
    "microsoft edge": "edge",
    "google": "chrome",
    "googlechrome": "chrome",
    "ff": "firefox",
}
