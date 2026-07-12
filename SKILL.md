---
name: big-feet
description: >-
  Automate web crawling with Scrapy + DrissionPage + CloakBrowser.
  Use when users describe a data-crawl task.
  Generates a complete Scrapy project scaffold with DrissionPage as the page-control
  layer and CloakBrowser as the anti-detection browser engine.
  Does NOT handle protocol reverse engineering.
---

# Big Feet (大脚)

## Role

Automate web crawling with a three-layer stack:

```
Scrapy          — URL scheduling, dedup, retries, pipelines, output
DrissionPage    — page control (d-mode via CDP, s-mode via requests)
CloakBrowser    — anti-detection Chromium engine (fingerprint spoofing)
```

Default posture:

1. understand what the user wants to crawl
2. classify the pattern (list+detail, single-page, or interactive)
3. scaffold a complete Scrapy project with DrissionPage integration
4. customize the spider, items, and pipelines
5. the user gets a `scrapy crawl spider_name` command that just works

## When to Use This Skill

- user describes a web-crawling or data-collection task
- the target is a standard website (HTML tables, lists, API responses)
- the site has simple anti-crawling (rate limiting, UA checks) — big-feet handles it
- the site needs JS rendering (dynamic content, SPAs) — CloakBrowser handles it
- the site has browser-fingerprint detection — CloakBrowser handles it
- the site has login/authentication (form-login, OAuth) — DrissionPage handles it

## When NOT to Use This Skill (delegate to spider-king instead)

- the target uses request signing, token generation, or encrypted responses
- the transport is WebSocket, protobuf, msgpack, or custom protocol
- the page explicitly checks for automation (navigator.webdriver, CDP detection)
- the site loads a challenge-gated bootstrap before the real API is reachable
- you need to reverse-engineer a mobile app API

## Environment Check

Before scaffolding, run:

```
python scripts/check_env.py
```

This checks:
- Scrapy is installed
- DrissionPage is installed
- CloakBrowser path exists

## CloakBrowser Setup

CloakBrowser is a modified Chromium that spoofs browser fingerprints:

1. download from https://github.com/CloakHQ/CloakBrowser/releases
2. extract to a stable path (e.g. C:\CloakBrowser\)
3. point DrissionPage via ChromiumOptions.set_browser_path()
4. verify with check_env.py

**Important**: DrissionPage should NOT add its own anti-detection flags when using CloakBrowser. Only set browser path, headless mode, and proxy (if needed).

## Workflow

### Step 1 — Analyze

Ask clarifying questions to determine:
- target URL(s) or starting point
- what data fields to extract
- does the site require login?
- does the site use JS rendering?
- estimated scale (pages, rate limits, concurrency)
- output format (CSV, JSON Lines, Excel)

### Step 2 — Classify

Pick one pattern:

| Pattern      | Description                                    | Default Mode  |
|------------- |------------------------------------------------|---------------|
| list+detail  | crawl a list/index page, then each detail      | s / d         |
| single-page  | one page, extract fields                       | s or d        |
| interactive  | search / forms / load-more / infinite scroll   | d (browser)   |

### Step 3 — Scaffold

```
python scripts/scaffold_project.py --name my_crawler --pattern list_detail --url https://example.com
```

This creates a directory with the full Scrapy project structure.

### Step 4 — Customize

Fill in:
- spiders/main.py — selectors, extraction logic, pagination rules
- items.py — field definitions
- pipelines.py — data cleaning, Excel export
- settings.py — CloakBrowser path, download delays, concurrency

### Step 5 — Run

```
cd my_crawler
scrapy crawl list_detail -o output.jsonlines
```

## DrissionPage Usage Rules

1. **Browser mode (d-mode)**: Use for JS-rendered pages, interactions, login flows. Backed by CloakBrowser.
2. **Session mode (s-mode)**: Use for simple HTML pages, API responses. Much faster.
3. **Mixed mode**: Start in d-mode for login, then `change_mode('s')` for fast data fetching.
4. **Element access**:
   - `page('@class=item')` — first match
   - `page.eles('tag:a')` — all matching
   - `page.eles('css:.title')` — CSS selector
5. **Clean up**: Call `page.quit()` when done.

## Output Pipelines

The scaffold includes three pipelines:
1. CSV — Scrapy built-in CsvItemExporter
2. JSON Lines — Scrapy built-in JsonLinesItemExporter
3. Excel — Custom pipeline using openpyxl

## Pagination Patterns

1. URL pattern (e.g. `?page=N`): yield Request for each page — use s-mode
2. Next button: click via d-mode, extract, loop
3. Infinite scroll: `page.scroll.down()` in d-mode
4. API JSON pagination: detect `has_more` in response

## Error Handling Rules

1. Retries: `default_retry_times` in DRISSIONPAGE_CONFIG
2. Download delay: `DOWNLOAD_DELAY` setting
3. Captcha: log URL and skip — big-feet does not solve captchas
4. Element not found: use `.ele()` with timeout param

## Boundaries with spider-king

| Situation                     | Route                                          |
|------------------------------|------------------------------------------------|
| Standard website             | big-feet (s-mode + DOWNLOAD_DELAY)             |
| Login-required site          | big-feet (d-mode login → s-mode crawl)         |
| JS-rendered SPA              | big-feet (d-mode + CloakBrowser)               |
| Fingerprint detection        | big-feet (CloakBrowser handles it)             |
| Signed API requests          | spider-king                                    |
| Encrypted responses          | spider-king                                    |
| WebSocket / protobuf         | spider-king                                    |
| Challenge-gated bootstrap    | spider-king                                    |
| Captcha-solving              | neither (manual or external service)           |

## Key Assumptions

- CloakBrowser is a Chromium fork supporting CDP
- DrissionPage controls CloakBrowser via set_browser_path()
- CloakBrowser handles all fingerprint spoofing
- Scrapy is installed by the user
- Python 3.10+ with DrissionPage 4.x