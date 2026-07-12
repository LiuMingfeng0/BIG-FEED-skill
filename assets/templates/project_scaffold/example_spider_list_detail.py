"""
Example: List + Detail spider
Pattern: crawl a list page, then each detail page
"""

from DrissionPage import WebPage, ChromiumOptions
from scrapy import Spider, Request
from scrapy.http import Response

# Customize these:
START_URL = "https://example.com/list"
ITEM_LINK_SELECTOR = "a.item-link"
DETAIL_FIELDS = {
    "title": "h1",
    "content": "#content",
}


class BigFeetListDetailExample:
    """Reference implementation — adapt to your needs."""

    def __init__(self):
        co = ChromiumOptions()
        co.set_browser_path(r"C:\CloakBrowser\CloakBrowser.exe")
        co.set_headless(True)
        self.browser = WebPage(chromium_options=co)
        self.session = WebPage(mode="s")

    def crawl_list(self):
        """Fetch list page and extract item URLs."""
        self.session.get(START_URL)
        links = self.session.eles(ITEM_LINK_SELECTOR)
        urls = []
        for link in links:
            href = link.attr("href")
            if href:
                urls.append(href if href.startswith("http") else
                            f"https://example.com{href}")
        return urls

    def crawl_detail(self, url):
        """Fetch detail page and extract fields."""
        self.browser.get(url)
        return {name: self.browser(sel).text if self.browser(sel) else ""
                for name, sel in DETAIL_FIELDS.items()}

    def run(self):
        urls = self.crawl_list()
        for url in urls:
            data = self.crawl_detail(url)
            print(f"Scraped: {data}")
        self.browser.quit()