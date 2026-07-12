#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
big-feet scaffold project generator.
Creates a complete Scrapy + DrissionPage crawler project.
"""

import argparse
import sys
from pathlib import Path


TEMPLATES = {}


def register(name):
    def deco(fn):
        TEMPLATES[name] = fn
        return fn
    return deco


# ============================================================
#  Template files
# ============================================================

@register("scrapy.cfg")
def tpl_scrapy_cfg(project_name, **_kw):
    return f"""[settings]
default = {project_name}.settings
"""


@register("{project_name}/__init__.py")
def tpl_init(**_kw):
    return ""


@register("{project_name}/items.py")
def tpl_items(**_kw):
    return '"""Scrapy Item definitions for big-feet crawler."""\nimport scrapy\n\n\nclass CrawlItem(scrapy.Item):\n    """Default item"""\n    url = scrapy.Field()\n    title = scrapy.Field()\n    content = scrapy.Field()\n    created_at = scrapy.Field()\n'


@register("{project_name}/middlewares.py")
def tpl_middlewares(**_kw):
    return '"""Scrapy middlewares."""\n'


@register("{project_name}/pipelines.py")
def tpl_pipelines(**_kw):
    return '"""Data pipelines for big-feet.\n\nConfigured in settings.py ITEM_PIPELINES.\n"""\nimport json\n\n\nclass JsonLinesPipeline:\n    """Write items to JSON Lines."""\n    def open_spider(self, spider):\n        self.file = open("output.jsonlines", "w", encoding="utf-8")\n\n    def close_spider(self, spider):\n        self.file.close()\n\n    def process_item(self, item, spider):\n        line = json.dumps(dict(item), ensure_ascii=False, default=str)\n        self.file.write(line + "\\n")\n        return item\n\n\nclass ExcelPipeline:\n    """Write items to Excel via openpyxl."""\n    def open_spider(self, spider):\n        try:\n            from openpyxl import Workbook\n            self.wb = Workbook()\n            self.ws = self.wb.active\n            self.ws.title = "Data"\n            self._header_written = False\n        except ImportError:\n            spider.logger.warning("openpyxl not installed")\n            self.wb = None\n\n    def close_spider(self, spider):\n        if self.wb:\n            self.wb.save("output.xlsx")\n\n    def process_item(self, item, spider):\n        if not self.wb:\n            return item\n        data = dict(item)\n        if not self._header_written:\n            self.ws.append(list(data.keys()))\n            self._header_written = True\n        self.ws.append(list(data.values()))\n        return item\n'


@register("{project_name}/settings.py")
def tpl_settings(pattern, **_kw):
    if pattern == "interactive":
        concurrent = 1
        delay = 2.0
        cookies = True
    elif pattern == "single_page":
        concurrent = 8
        delay = 1.0
        cookies = False
    else:
        concurrent = 4
        delay = 1.5
        cookies = False

    return f'''"""Scrapy settings for big-feet project."""

BOT_NAME = "{pattern}_crawler"

SPIDER_MODULES = ["spiders"]
NEWSPIDER_MODULE = "spiders"

# === Concurrency & Politeness ===
CONCURRENT_REQUESTS = {concurrent}
DOWNLOAD_DELAY = {delay}
RANDOMIZE_DOWNLOAD_DELAY = True
AUTOTHROTTLE_ENABLED = True
AUTOTHROTTLE_START_DELAY = 1.0
AUTOTHROTTLE_MAX_DELAY = 10.0
AUTOTHROTTLE_TARGET_CONCURRENCY = {concurrent}

# === Cookies & Headers ===
COOKIES_ENABLED = {str(cookies).lower()}
DEFAULT_REQUEST_HEADERS = {{
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
}}

# === Retries ===
RETRY_ENABLED = True
RETRY_TIMES = 3
RETRY_HTTP_CODES = [500, 502, 503, 504, 408, 429]

# === Downloader ===
DOWNLOAD_TIMEOUT = 30

# === Item Pipelines ===
ITEM_PIPELINES = {{
    "pipelines.JsonLinesPipeline": 100,
    "pipelines.ExcelPipeline": 200,
}}

# === Feeds ===
FEEDS = {{
    "output.jsonlines": {{"format": "jsonlines", "overwrite": True}},
    "output.csv": {{"format": "csv", "overwrite": True}},
}}

# === DrissionPage / CloakBrowser config ===
DRISSIONPAGE_CONFIG = {{
    "browser_path": r"C:\\CloakBrowser\\CloakBrowser.exe",
    "headless": True,
    "proxy": None,
    "load_mode": "normal",
    "default_retry_times": 3,
    "default_retry_interval": 2.0,
}}

# === Logging ===
LOG_LEVEL = "INFO"
'''


@register("{project_name}/spiders/__init__.py")
def tpl_spiders_init(**_kw):
    return ""


@register("{project_name}/spiders/base_spider.py")
def tpl_base_spider(**_kw):
    return '''"""Base spider class for all big-feet crawlers."""
import scrapy
from DrissionPage import WebPage, ChromiumOptions


class BigFeetSpider(scrapy.Spider):
    """Base spider: provides CloakBrowser-backed DrissionPage integration."""

    def _create_browser(self, headless=None):
        """Create a CloakBrowser-backed WebPage (d-mode)."""
        config = self.settings.getdict("DRISSIONPAGE_CONFIG", {})
        browser_path = config.get("browser_path")
        co = ChromiumOptions()
        if browser_path and browser_path != "None":
            co.set_browser_path(browser_path)
        headless = headless if headless is not None else config.get("headless", True)
        co.set_headless(headless)
        proxy = config.get("proxy")
        if proxy:
            co.set_proxy(proxy)
        # No extra anti-detection flags — CloakBrowser handles that
        return WebPage(chromium_options=co)

    def _create_session(self):
        """Create a lightweight session-mode WebPage (s-mode)."""
        return WebPage(mode="s")

    def _close_browser(self, page):
        """Safely shut down a browser page."""
        if page is not None:
            try:
                page.quit()
            except Exception:
                pass
'''


@register("{project_name}/spiders/main.py")
def tpl_main_spider(pattern, start_url, **_kw):
    pattern = (pattern or "list_detail").lower().replace("-", "_")

    if pattern == "single_page":
        return _tpl_single(start_url)
    elif pattern == "interactive":
        return _tpl_interactive(start_url)
    else:
        return _tpl_list_detail(start_url)


def _tpl_list_detail(start_url):
    return f'''"""List + Detail spider (big-feet template)."""
import scrapy
import re
from spiders.base_spider import BigFeetSpider
from items import CrawlItem


class ListDetailSpider(BigFeetSpider):
    name = "list_detail"

    def start_requests(self):
        """Fetch list page (s-mode)."""
        page = self._create_session()
        page.get("{start_url}")
        if not page.url or page.url == "about:blank":
            self.logger.error(f"Failed to load: {{page.url}}")
            return
        # CUSTOMIZE: extract item links
        links = page.eles("tag:a")
        for link in links:
            href = link.attr("href") if link else None
            if href and href.startswith("http"):
                yield scrapy.Request(url=href, callback=self.parse_detail)

    def parse_detail(self, response):
        """Extract data from detail page (d-mode for JS rendering)."""
        page = self._create_browser()
        try:
            page.get(response.url)
            item = CrawlItem()
            item["url"] = response.url
            item["title"] = page.title
            body = page("tag:body")
            item["content"] = body.text[:500] if body else ""
            yield item
        finally:
            self._close_browser(page)
'''


def _tpl_single(start_url):
    return f'''"""Single-page spider (big-feet template)."""
import scrapy
import re
from spiders.base_spider import BigFeetSpider
from items import CrawlItem


class SinglePageSpider(BigFeetSpider):
    name = "single_page"

    def start_requests(self):
        yield scrapy.Request(url="{start_url}", callback=self.parse)

    def parse(self, response):
        """Extract data from the page."""
        # Use s-mode for static pages, d-mode for JS-rendered:
        page = self._create_session()
        page.get(response.url)

        item = CrawlItem()
        item["url"] = response.url
        item["title"] = page.title
        body = page("tag:body")
        item["content"] = body.text[:1000] if body else ""
        yield item
'''


def _tpl_interactive(start_url):
    return f'''"""Interactive spider (big-feet template).
For: search, form submission, pagination, load-more.
"""
import scrapy
import re
from spiders.base_spider import BigFeetSpider
from items import CrawlItem


class InteractiveSpider(BigFeetSpider):
    name = "interactive"

    def parse(self, response):
        """Use d-mode (CloakBrowser) for full browser interaction."""
        page = self._create_browser(headless=False)
        try:
            page.get("{start_url}")
            self.logger.info(f"Loaded: {{page.url}}")

            # CUSTOMIZE: extract items
            items = page.eles("css:.item")
            for elem in items:
                item = CrawlItem()
                item["url"] = page.url
                title_el = elem("css:.title")
                item["title"] = title_el.text if title_el else ""
                item["content"] = elem.text[:500]
                yield item

        finally:
            self._close_browser(page)
'''


# ============================================================
#  Main scaffold generator
# ============================================================

def scaffold(args):
    project_name = args.name
    pattern = args.pattern or "list_detail"
    start_url = args.url or "https://example.com"

    out = Path(args.out or ".") / project_name
    print(f"Creating project at: {out.resolve()}")

    for file_key, template_fn in TEMPLATES.items():
        rel = file_key.format(project_name=project_name)
        file_path = out / rel
        file_path.parent.mkdir(parents=True, exist_ok=True)
        content = template_fn(
            project_name=project_name,
            pattern=pattern,
            start_url=start_url,
        )
        file_path.write_text(content.strip() + "\n", encoding="utf-8")
        print(f"  OK  {file_path.relative_to(out.parent)}")

    print(f"\nDone! cd {project_name} and customize your spider.")
    print(f"Then: scrapy crawl {pattern} -o output.jsonlines")


def main():
    parser = argparse.ArgumentParser(
        description="big-feet scaffold: Scrapy + DrissionPage project"
    )
    parser.add_argument("--name", "-n", default="my_crawler",
                        help="Project name")
    parser.add_argument("--pattern", "-p", default="list_detail",
                        choices=["list_detail", "single_page", "interactive"],
                        help="Crawl pattern")
    parser.add_argument("--url", "-u", default="https://example.com",
                        help="Starting URL")
    parser.add_argument("--out", "-o", default=".",
                        help="Output directory")
    scaffold(parser.parse_args())


if __name__ == "__main__":
    sys.exit(main())