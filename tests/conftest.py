from __future__ import annotations

import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="all", choices=["all", "chrome", "firefox"])
    parser.addoption("--headless", action="store_true", default=False)


@pytest.fixture(scope="session")
def base_url() -> str:
    return os.getenv("STELLAR_BURGERS_URL", "https://stellarburgers.education-services.ru").rstrip("/")


@pytest.fixture(params=["chrome", "firefox"])
def browser(request):
    selected = request.config.getoption("--browser")
    if selected != "all" and request.param != selected:
        pytest.skip(f"browser {request.param} skipped by --browser={selected}")
    return request.param


@pytest.fixture
def driver(browser, request):
    headless = request.config.getoption("--headless")

    if browser == "chrome":
        options = ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1280,720")
        drv = webdriver.Chrome(options=options)
    else:
        options = FirefoxOptions()
        if headless:
            options.add_argument("-headless")
        drv = webdriver.Firefox(options=options)
        drv.set_window_size(1280, 720)

    yield drv
    drv.quit()
