from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable

from selenium.webdriver.remote.webdriver import WebDriver, WebElement
from selenium.common.exceptions import (
    ElementClickInterceptedException,
    StaleElementReferenceException,
    TimeoutException,
)
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC



@dataclass(frozen=True)
class Urls:
    base: str = "https://qa-desk.stand.praktikum-services.ru/"


class BasePage:
    def __init__(self, driver: WebDriver, base_url: str | None = None, timeout: int = 20):
        self.driver = driver
        self.base_url = base_url or Urls.base
        self._timeout = timeout

    def wait_until(
        self,
        condition: Callable[[WebDriver], Any],
        timeout: float | None = None,
    ) -> Any:
        wait_seconds = self._timeout if timeout is None else timeout
        return WebDriverWait(self.driver, wait_seconds).until(condition)

    def find_elements(self, locator: tuple[str, str]) -> list[WebElement]:
        return self.driver.find_elements(*locator)

    def find_element_optional(self, locator: tuple[str, str]) -> WebElement | None:
        elements = self.find_elements(locator)
        return elements[0] if elements else None

    def get_current_url(self) -> str:
        return self.driver.current_url

    def execute_script(self, script: str, *args: Any) -> Any:
        return self.driver.execute_script(script, *args)

    def open(self, path: str = "") -> None:
        url = self.base_url.rstrip("/") + "/" + path.lstrip("/")
        self.driver.get(url)

    def find_visible(self, locator: tuple[str, str]) -> WebElement:
        return self.wait_until(EC.visibility_of_element_located(locator))

    def find_present(self, locator: tuple[str, str]) -> WebElement:
        return self.wait_until(EC.presence_of_element_located(locator))

    def click(self, locator: tuple[str, str]) -> None:
        last_exc: Exception | None = None
        for attempt in range(5):
            try:
                el = self.wait_until(EC.element_to_be_clickable(locator))
                self.execute_script("arguments[0].scrollIntoView({block: 'center'});", el)
                # Give layout/animations a moment to settle (prevents intercepted clicks).
                self.wait_until(lambda _d: el.is_displayed() and el.is_enabled(), timeout=2)
                try:
                    el.click()
                except ElementClickInterceptedException:
                    # Fallback when an overlay/hint intercepts the click.
                    self.execute_script("arguments[0].click();", el)
                return
            except (StaleElementReferenceException, ElementClickInterceptedException, TimeoutException) as exc:
                last_exc = exc
                if attempt >= 2:
                    try:
                        el = self.wait_until(EC.presence_of_element_located(locator))
                        self.execute_script("arguments[0].scrollIntoView({block: 'center'});", el)
                        self.execute_script("arguments[0].click();", el)
                        return
                    except Exception as exc2:
                        last_exc = exc2
                continue
        if last_exc:
            raise last_exc
        raise TimeoutException(f"Failed to click element: {locator!r}")

    def js_click(self, locator: tuple[str, str]) -> None:
        el = self.find_present(locator)
        self.execute_script("arguments[0].scrollIntoView({block: 'center'});", el)
        self.execute_script("arguments[0].click();", el)

    def type(self, locator: tuple[str, str], text: str, clear: bool = True) -> None:
        el = self.find_visible(locator)
        if clear:
            el.clear()
        el.send_keys(text)

    def is_visible(self, locator: tuple[str, str]) -> bool:
        try:
            self.find_visible(locator)
            return True
        except Exception:
            return False

    def is_visible_within(self, locator: tuple[str, str], timeout: int) -> bool:
        try:
            self.wait_until(EC.visibility_of_element_located(locator), timeout=timeout)
            return True
        except Exception:
            return False

    def is_not_visible_within(self, locator: tuple[str, str], timeout: int) -> bool:
        try:
            self.wait_until(EC.invisibility_of_element_located(locator), timeout=timeout)
            return True
        except Exception:
            return False

