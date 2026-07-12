"""
Example settings.py for a big-feet Scrapy project.
"""

BOT_NAME = "crawler"
SPIDER_MODULES = ["spiders"]

# Concurrency
CONCURRENT_REQUESTS = 4
DOWNLOAD_DELAY = 1.5
AUTOTHROTTLE_ENABLED = True
AUTOTHROTTLE_TARGET_CONCURRENCY = 4.0

# Retries
RETRY_ENABLED = True
RETRY_TIMES = 3
RETRY_HTTP_CODES = [500, 502, 503, 504, 408, 429]

# DrissionPage / CloakBrowser
DRISSIONPAGE_CONFIG = {
    "browser_path": r"C:\CloakBrowser\CloakBrowser.exe",
    "headless": True,
    "proxy": None,
    "load_mode": "normal",
    "default_retry_times": 3,
    "default_retry_interval": 2.0,
}

# Output
ITEM_PIPELINES = {
    "pipelines.JsonLinesPipeline": 100,
    "pipelines.ExcelPipeline": 200,
}
FEEDS = {
    "output.jsonlines": {"format": "jsonlines", "overwrite": True},
    "output.csv": {"format": "csv", "overwrite": True},
}