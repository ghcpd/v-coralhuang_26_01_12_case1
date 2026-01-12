__version__ = "1.4.0"  # Simplified for this reproduction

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

# API endpoint template for user-agents.net
USER_AGENTS_API_URL = "https://user-agents.net/download?browser={browser}&version={version}&limit={limit}"

# Minimum Chrome baseline used by the library (e.g., Feb 2024 baseline)
MIN_CHROME_VERSION = 121.0
