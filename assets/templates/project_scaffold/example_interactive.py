"""
Example: Interactive spider with form submission and pagination
"""

from DrissionPage import WebPage, ChromiumOptions


class BigFeetInteractiveExample:
    """Reference: search → extract → paginate loop."""

    SEARCH_URL = "https://example.com/search"
    SEARCH_INPUT = "#q"
    SEARCH_BTN = "#search-btn"
    RESULT_ITEMS = ".result-item"
    NEXT_BTN = ".next-page"

    def __init__(self):
        co = ChromiumOptions()
        co.set_browser_path(r"C:\CloakBrowser\CloakBrowser.exe")
        co.set_headless(False)  # visible for debugging
        self.page = WebPage(chromium_options=co)

    def search(self, keyword):
        self.page.get(self.SEARCH_URL)
        self.page(self.SEARCH_INPUT).input(keyword)
        self.page(self.SEARCH_BTN).click()
        self.page.wait.load_complete()

    def extract_results(self):
        items = self.page.eles(self.RESULT_ITEMS)
        results = []
        for el in items:
            results.append({
                "title": el("h2").text if el("h2") else "",
                "link": el("a").attr("href") if el("a") else "",
            })
        return results

    def run(self):
        self.search("keyword")
        all_results = self.extract_results()
        while self.page(self.NEXT_BTN):
            self.page(self.NEXT_BTN).click()
            self.page.wait.load_complete()
            all_results.extend(self.extract_results())
            if len(all_results) > 200:
                break
        print(f"Total results: {len(all_results)}")
        self.page.quit()