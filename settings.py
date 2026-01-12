__version__ = "1.4.0"  # Simplified for this reproduction

# External API for up-to-date user-agents
USER_AGENTS_API = "https://user-agents.net/download"
API_TIMEOUT = 5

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
