# DrissionPage Usage Patterns

## Core Classes

| Class       | Description                              |
|-------------|------------------------------------------|
| WebPage     | Dual-mode page: d (CDP) + s (requests)  |
| ChromiumPage| Pure browser mode (CDP)                  |
| SessionPage | Pure HTTP requests mode                  |
| MixTab      | Tab-level dual-mode (inside WebPage)     |

## Mode Selection

### Session Mode (s-mode) — Fast, lightweight

```python
page = WebPage(mode="s")
page.get("https://example.com")
print(page.html)       # full HTML
print(page.json)       # if response is JSON
print(page.title)      # page title
print(page.url)        # final URL (after redirects)
```

Best for:
- Static HTML pages
- REST API responses (JSON)
- List pages with pagination
- Pages behind simple auth

### Browser Mode (d-mode) — Full browser, JS rendering

```python
co = ChromiumOptions()
co.set_browser_path(r"C:\CloakBrowser\CloakBrowser.exe")
co.set_headless(True)
page = WebPage(chromium_options=co)
page.get("https://example.com")
print(page.html)       # rendered HTML (post-JS)
```

Best for:
- SPAs and JS-heavy pages
- Interactive elements (click, scroll, type)
- Login flows and form submissions
- Sites with anti-bot JS challenges

### Mixed Mode — Best of both

```python
page = WebPage(mode="d", chromium_options=co)
page.get("https://example.com/login")
# ... login ...
page.change_mode("s")  # switch to requests, cookies carried over
page.get("https://example.com/api/data")
print(page.json)
page.change_mode("d")  # back to browser if needed
```

## Element Location

| Syntax              | Example                      | Description                |
|---------------------|------------------------------|----------------------------|
| `tag:name`          | `page("tag:a")`              | By tag name                |
| `#id`               | `page("#content")`           | By ID (CSS)                |
| `.class`            | `page(".item")`              | By class (CSS)             |
| `@attr=value`       | `page("@href")`              | By attribute               |
| `css:selector`      | `page("css:div.item > a")`   | CSS selector               |
| `xpath:expr`        | `page("xpath://div[@id]")`   | XPath                      |
| `text:content`      | `page("text:Hello")`         | By text content            |

### Element methods

```python
# Single element
el = page("#title")
el.text         # inner text
el.html         # inner HTML
el.attr("href") # attribute value
el.tag          # tag name

# Multiple elements
els = page.eles(".item")
len(els)

# s_ele / s_eles — parse current HTML without browser (fast)
els = page.s_eles(".item")
```

## Waiting

```python
page.wait.load_complete()     # wait for page load
page.wait.ele_displayed("#id") # wait for element to appear
page.wait(2.5)                 # fixed wait (seconds)
page.wait.ele_deleted("#id")   # wait for element to disappear
```

## Scrolling

```python
page.scroll.down(500)    # scroll down 500px
page.scroll.to_bottom()  # scroll to bottom
page.scroll.up(200)      # scroll up 200px
```

## Cookies

```python
# Get all cookies
cookies = page.cookies()

# Copy browser cookies to session
page.cookies_to_session()

# Copy session cookies to browser
page.cookies_to_browser()
```

## Screenshots (d-mode only)

```python
page.get_screenshot(path="page.png", full_page=True)
```