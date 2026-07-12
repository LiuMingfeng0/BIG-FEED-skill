# CloakBrowser Setup Guide

## What is CloakBrowser?

CloakBrowser is a modified Chromium browser designed to bypass browser fingerprint detection.
It spoofs common tracking parameters: canvas fingerprint, WebGL, fonts, audio context,
navigator properties, and WebDriver flags.

## Download & Install

1. Go to https://github.com/CloakHQ/CloakBrowser/releases
2. Download the latest Windows release (CloakBrowser-x.x.x-win64.zip or similar)
3. Extract to a stable path, e.g.:
   - `C:\CloakBrowser\`
   - `D:\Tools\CloakBrowser\`
4. Verify the executable `CloakBrowser.exe` exists

## Configure DrissionPage to Use CloakBrowser

In your Scrapy settings.py or BigFeetSpider:

```python
from DrissionPage import ChromiumOptions, WebPage

co = ChromiumOptions()
co.set_browser_path(r"C:\CloakBrowser\CloakBrowser.exe")
co.set_headless(True)  # or False for debugging

# Do NOT add anti-detection flags:
#   - disable-blink-features=AutomationControlled
#   - disable-web-security
# CloakBrowser handles these itself.

page = WebPage(chromium_options=co)
```

## Environment Variable

Set `CLOAK_BROWSER_PATH` to avoid hardcoding:

```powershell
[Environment]::SetEnvironmentVariable(
    "CLOAK_BROWSER_PATH",
    "C:\CloakBrowser\CloakBrowser.exe",
    "User"
)
```

## Verify

Run `python scripts/check_env.py` to confirm detection.

## Notes

- CloakBrowser is a portable app — no installation needed, just unzip.
- Keep it updated for latest fingerprint spoofing.
- If CloakBrowser is not available, DrissionPage falls back to system Chrome
  (anti-detection will be weaker).