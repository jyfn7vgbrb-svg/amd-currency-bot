"""Fetch the best bank exchange rates (in AMD) from rate.am using Selenium."""

import re
import time

from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

URL = "https://www.rate.am/hy/armenian-dram-exchange-rates/banks"

# Row with the best rates on the page. Raw string, so the "\:" escapes
# reach the CSS engine untouched (no SyntaxWarning in Python 3.12+).
BEST_RATES_ROW = (
    r"body > div.px-4.md\:px-0 > main > div > div.w-full.overflow-auto.-mt-40.pt-40"
    r" > div.flex.cursor-default.grow.rounded-xl.relative.mb-1.before\:absolute"
    r".before\:inset-0.before\:pointer-events-none.before\:bottom-auto.before\:h-16"
    r".before\:border.before\:rounded-xl.before\:border-N40.before\:outline"
    r".before\:outline-\[0\.375rem\].before\:outline-white.before\:z-10.after\:z-10"
    r".after\:absolute.after\:inset-0.after\:top-\[4\.375rem\].after\:border"
    r".after\:border-N40.after\:rounded-xl.after\:pointer-events-none"
    r".after\:shadow-\[0px_4px_0px_8px_white\]"
    r" > div.w-\[55\%\].grow.-mb-1.md\:w-\[60\%\].reg\:w-\[50\%\].relative"
    r".lg\:w-\[54\%\].bg-N30 > div > div.w-full.grow.bg-white"
    r" > div.group.flex.items-center.h-10.bg-N30"
)

# Column position of each currency in that row.
CURRENCY_COLUMNS = {"USD": 1, "EUR": 2, "RUB": 3}

CACHE_SECONDS = 300
_cache = {"time": 0.0, "rates": None}


class RateParseError(Exception):
    """Raised when the rates could not be read from the site."""


def _to_float(text):
    cleaned = re.sub(r"[^\d.,]", "", text).replace(",", ".")
    if not cleaned:
        raise RateParseError(f"Empty rate value: {text!r}")
    return float(cleaned)


def _make_driver():
    options = Options()
    options.add_argument("--headless=new")  # Chrome >= 109
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    return webdriver.Chrome(options=options)


def fetch_rates():
    """Open the site and return {"USD": float, "EUR": float, "RUB": float}."""
    driver = _make_driver()
    try:
        driver.get(URL)
        wait = WebDriverWait(driver, 15)
        rates = {}
        for code, column in CURRENCY_COLUMNS.items():
            selector = f"{BEST_RATES_ROW} > div:nth-child({column}) > div:nth-child(2)"
            element = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, selector)))
            rates[code] = _to_float(element.text)
        return rates
    except WebDriverException as ex:
        raise RateParseError(ex.__class__.__name__) from ex
    finally:
        driver.quit()


def get_rates():
    """Return cached rates if they are fresh, otherwise fetch new ones."""
    now = time.time()
    if _cache["rates"] is None or now - _cache["time"] > CACHE_SECONDS:
        _cache["rates"] = fetch_rates()
        _cache["time"] = now
    return _cache["rates"]
