# Troubleshooting

## Scrapy: "ModuleNotFoundError: No module named scrapy"

Install Scrapy:
```
pip install scrapy
```

## DrissionPage: "WebPage initialization failed"

Causes:
- CloakBrowser path is wrong → check CLOAK_BROWSER_PATH env var or settings.py
- Another Chrome instance is using the same user data dir → use auto_port()
- Chrome version incompatible → update Chrome/CloakBrowser

Fix:
```python
co = ChromiumOptions()
co.auto_port()  # let DrissionPage pick a free port
```

## DrissionPage: "Page is blank / No elements found"

1. Check if the page needs JS rendering → switch to d-mode
2. Check if selectors are correct → inspect in browser DevTools
3. Increase wait timeout:
```python
page.wait.load_complete()
page("#my-element", timeout=10)  # wait up to 10s
```
4. Try s_ele() for faster parsing from HTML source:
```python
page.s_ele("#my-element")  # uses lxml, no browser needed
```

## Scrapy: "Spider not found"

Make sure:
- Your spider inherits from scrapy.Spider (or BigFeetSpider)
- The spider class has a `name` attribute
- Run from the project root directory

## CloakBrowser: "Failed to launch browser"

- Ensure CloakBrowser.exe path is correct
- Try running CloakBrowser manually first to test
- Check antivirus isn't blocking it
- Try: `co.set_argument("--no-sandbox")` if running as admin

## Slow crawling

- Use s-mode for list pages, d-mode only for detail pages needing JS
- Set `CONCURRENT_REQUESTS` higher in settings.py
- Use `DOWNLOAD_TIMEOUT = 15` to avoid hanging on slow pages
- Disable images: `co.no_imgs(True)`

## Captcha or IP blocked

Big-feet does NOT solve captchas. Options:
1. Use a proxy pool
2. Add longer delays
3. Manual solve → save cookies → reuse via page.cookies_to_session()
4. Use external captcha-solving service
5. Route to spider-king if the captcha is part of an anti-bot protocol

## The site detects automation despite CloakBrowser

- Verify CloakBrowser is up to date (check GitHub releases)
- Try non-headless mode for debugging: `co.set_headless(False)`
- Some sites use advanced behavioral detection (mouse movement, scroll patterns)
  that a headless browser cannot fully emulate
- If the site has an API, try extracting data directly from the API (s-mode)