# Spider Templates

## Template A: List + Detail

Best for: news sites, product listings, blog archives, forums.

```
List Page (s-mode)
   ├─ Item 1 URL ──→ Detail Page (d-mode) → Extract fields
   ├─ Item 2 URL ──→ Detail Page (d-mode) → Extract fields
   ├─ Item 3 URL ──→ ...
   └─ Next Page ──→ List Page (s-mode)
```

Key decisions:
- List page: use s-mode (fast HTTP), parse HTML for item links
- Detail page: use d-mode if JS rendering needed, else s-mode
- Pagination: pattern A (URL-based), B (next-button), C (infinite scroll)

### Pagination strategies

**A. URL pattern (easiest)**
```python
for page_num in range(1, 11):
    url = f"https://example.com/list?page={page_num}"
    yield scrapy.Request(url=url, ...)
```

**B. Next button**
```python
page = self._create_browser()
page.get(start_url)
while True:
    # extract items...
    next_btn = page("@class=next-page")
    if not next_btn:
        break
    next_btn.click()
    page.wait.load_complete()
```

**C. Infinite scroll**
```python
page = self._create_browser()
page.get(start_url)
for _ in range(10):
    page.scroll.down(800)
    page.wait(1.5)
# now extract all loaded items
```

## Template B: Single Page

Best for: individual article page, profile page, product detail.

Simple flow: one URL → extract fields.

```python
# s-mode: fastest for simple pages
page = self._create_session()
page.get(url)
title = page("h1").text
content = page("#content").text

# d-mode: if JS rendering needed
page = self._create_browser()
page.get(url)
title = page("h1").text
content = page("#content").text
```

## Template C: Interactive

Best for: search engines, form-based data, login-required sites.

### Search flow
```python
page = self._create_browser()
page.get("https://example.com")
# Fill search box
search_input = page("@id=search")
search_input.input("keyword")
# Click search button
page("@id=search-btn").click()
page.wait.load_complete()
# Extract results
results = page.eles("css:.result-item")
```

### Login flow + mixed mode
```python
page = self._create_browser()
page.get("https://example.com/login")
page("@name=username").input("myuser")
page("@name=password").input("mypass")
page("@id=login-btn").click()
page.wait.load_complete()
# Switch to session mode for fast data fetching
page.change_mode("s")
page.get("https://example.com/api/data")
data = page.json
```

### Load-more button
```python
page = self._create_browser()
page.get(start_url)
while True:
    load_more = page("@class=load-more")
    if not load_more:
        break
    load_more.click()
    page.wait(2)
    # extract newly loaded items
```