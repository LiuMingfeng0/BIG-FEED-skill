# Anti-Detection Guide

## Big Feet Philosophy

When using CloakBrowser, DrissionPage does NOT add extra anti-detection flags.
CloakBrowser handles all fingerprint spoofing internally.

```python
# Correct: only set path, headless, and proxy
co = ChromiumOptions()
co.set_browser_path(r"C:\CloakBrowser\CloakBrowser.exe")
co.set_headless(True)
# NO anti-detection flags needed
page = WebPage(chromium_options=co)
```

## Detection Vectors CloakBrowser Handles

| Vector              | Description                     | CloakBrowser? |
|---------------------|---------------------------------|:---:|
| navigator.webdriver | Flags automated browser         | Yes |
| chrome.runtime      | Detects Chrome automation       | Yes |
| plugins / mimeTypes | Fake plugin detection           | Yes |
| canvas fingerprint  | Canvas rendering differences    | Yes |
| WebGL fingerprint   | GPU / renderer info             | Yes |
| Font fingerprint    | Installed font enumeration      | Yes |
| AudioContext        | Audio stack fingerprint         | Yes |
| screen resolution   | Viewport / screen dimensions    | Yes |
| timezone / locale   | System locale consistency       | Yes |
| User-Agent          | Consistent UA with fingerprint  | Yes |

## When CloakBrowser Is Not Available

If CloakBrowser is not installed, DrissionPage falls back to system Chrome.
In that case, you can enable basic anti-detection via DrissionPage settings:

```python
co = ChromiumOptions()
co.set_argument("--disable-blink-features=AutomationControlled")
co.set_user_agent("Mozilla/5.0 (Windows NT 10.0; Win64; x64) ...")
```

But this is much weaker than CloakBrowser.

## Rate Limiting

```python
# In Scrapy settings.py:
DOWNLOAD_DELAY = 2.0          # wait 2 seconds between requests
RANDOMIZE_DOWNLOAD_DELAY = True  # randomize ±50%
AUTOTHROTTLE_ENABLED = True      # auto-adjust based on response times
AUTOTHROTTLE_MAX_DELAY = 10.0
```

## Proxy

```python
# In settings.py:
DRISSIONPAGE_CONFIG["proxy"] = "http://user:pass@proxy:8080"

# Or per-spider:
co = ChromiumOptions()
co.set_proxy("http://proxy:8080")
```

## Cookie Management

```python
# Rotate between multiple sessions to avoid tracking
# 1. Login once in d-mode
page.cookies_to_session()   # copy browser cookies to session
page.change_mode("s")       # continue as different connection
# 2. The session keeps the login state without browser fingerprint
```