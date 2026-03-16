from __future__ import annotations

from typing import List

from selenium.webdriver.remote.webdriver import WebDriver, WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver import ActionChains


class BasePage:
    def __init__(self, driver: WebDriver, base_url: str) -> None:
        self._driver = driver
        self.base_url = base_url.rstrip("/")
        self.wait = WebDriverWait(driver, 15)

    def open(self, path: str = "/") -> None:
        self._driver.get(f"{self.base_url}{path}")

    def click(self, locator) -> None:
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def set_value(self, locator, value: str) -> None:
        el = self.wait.until(EC.visibility_of_element_located(locator))
        el.clear()
        el.send_keys(value)

    def is_visible(self, locator) -> bool:
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except Exception:
            return False

    def get_text(self, locator) -> str:
        return self.wait.until(EC.visibility_of_element_located(locator)).text

    def wait_for_invisibility(self, locator) -> None:
        self.wait.until(EC.invisibility_of_element_located(locator))

    def current_url(self) -> str:
        return self._driver.current_url

    def find_elements(self, locator) -> List[WebElement]:
        return self._driver.find_elements(*locator)

    def find_element(self, locator) -> WebElement:
        return self.wait.until(lambda d: d.find_element(*locator))

    def drag_and_drop(self, source_locator, target_locator) -> None:
        source = self.find_element(source_locator)
        target = self.find_element(target_locator)
        ActionChains(self._driver).drag_and_drop(source, target).perform()
