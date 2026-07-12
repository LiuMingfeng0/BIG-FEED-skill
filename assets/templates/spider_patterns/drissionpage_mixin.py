"""
DrissionPage mixin for use inside Scrapy spiders.
"""

from DrissionPage import WebPage, ChromiumOptions


class DrissionPageMixin:
    """Mixin adding DrissionPage helpers to any Scrapy spider."""

    def init_drissionpage(self):
        config = self.settings.getdict("DRISSIONPAGE_CONFIG", {})
        self._dp_browser = None
        self._dp_session = None
        self._dp_config = config

    def dp_browser(self):
        """Get or create CloakBrowser-backed WebPage (d-mode)."""
        if self._dp_browser is None:
            co = ChromiumOptions()
            bp = self._dp_config.get("browser_path")
            if bp and bp != "None":
                co.set_browser_path(bp)
            co.set_headless(self._dp_config.get("headless", True))
            proxy = self._dp_config.get("proxy")
            if proxy:
                co.set_proxy(proxy)
            self._dp_browser = WebPage(chromium_options=co)
        return self._dp_browser

    def dp_session(self):
        """Get or create session-mode WebPage (s-mode)."""
        if self._dp_session is None:
            self._dp_session = WebPage(mode="s")
        return self._dp_session

    def dp_close(self):
        """Close all DrissionPage resources."""
        for p in [self._dp_browser, self._dp_session]:
            if p:
                try:
                    p.quit()
                except Exception:
                    pass