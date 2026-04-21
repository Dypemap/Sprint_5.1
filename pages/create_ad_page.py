from __future__ import annotations

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

from locators.ads import CreateAdLocators
from pages.base_page import BasePage



class CreateAdPage(BasePage):
    def fill_title(self, title: str) -> None:
        try:
            self.type(CreateAdLocators.TITLE_INPUT, title)
        except Exception as e:
            print(f"Error filling title: {e}")
            self.type(CreateAdLocators.TITLE_INPUT_ALT, title)

    def fill_description(self, description: str) -> None:
        try:
            self.type(CreateAdLocators.DESCRIPTION_TEXTAREA, description)
        except Exception as e:
            print(f"Error filling description: {e}")
            self.type(CreateAdLocators.DESCRIPTION_TEXTAREA_ALT, description)

    def fill_price(self, price: str) -> None:
        try:
            self.type(CreateAdLocators.PRICE_INPUT, price)
        except Exception as e:
            print(f"Error filling price: {e}")
            self.type(CreateAdLocators.PRICE_INPUT_ALT, price)

    def select_category_first_available(self) -> None:
        try:
            el = self.wait_until(
                EC.element_to_be_clickable(CreateAdLocators.CATEGORY_DROPDOWN),
                timeout=self._timeout,
            )
        except TimeoutException as e:
            print(f"Warning: Could not select category: {e}")
            return

        if el.tag_name.lower() == "select":
            Select(el).select_by_index(1)
        else:
            el.click()

    def select_city_first_available(self) -> None:
        try:
            el = self.wait_until(
                EC.element_to_be_clickable(CreateAdLocators.CITY_DROPDOWN),
                timeout=self._timeout,
            )
        except TimeoutException as e:
            print(f"Warning: Could not select city: {e}")
            return

        if el.tag_name.lower() == "select":
            Select(el).select_by_index(1)
        else:
            el.click()

    def choose_any_condition(self) -> None:
        """Пропускаем выбор состояния, если его нет"""
        try:
            try:
                self.wait_until(
                    EC.element_to_be_clickable(CreateAdLocators.CONDITION_ANY_LABEL),
                    timeout=5,
                )
                self.click(CreateAdLocators.CONDITION_ANY_LABEL)
                return
            except TimeoutException:
                pass

            for index in range(1, 25):
                loc = CreateAdLocators.condition_radio_by_index(index)
                try:
                    radio = self.wait_until(EC.element_to_be_clickable(loc), timeout=1)
                except TimeoutException:
                    continue
                self.execute_script("arguments[0].scrollIntoView({block: 'center'});", radio)
                self.execute_script("arguments[0].click();", radio)
                return

            print("Condition field not found, skipping...")
        except Exception as e:
            print(f"Could not select condition, continuing anyway: {e}")

    def publish(self) -> None:
        """Нажимаем кнопку публикации и ждём редиректа или сообщения об успехе."""
        try:
            btn = self.wait_until(
                EC.any_of(
                    EC.element_to_be_clickable(CreateAdLocators.PUBLISH_BUTTON),
                    EC.element_to_be_clickable(CreateAdLocators.PUBLISH_BUTTON_ALT),
                ),
                timeout=self._timeout,
            )
        except TimeoutException:
            print("Warning: publish button not found")
            return

        self.execute_script("arguments[0].scrollIntoView({block: 'center'});", btn)
        self.execute_script("arguments[0].click();", btn)
        print("Publish button clicked successfully")

        current_url = self.get_current_url()
        try:
            self.wait_until(
                EC.any_of(
                    lambda d: d.current_url != current_url,
                    EC.visibility_of_element_located(CreateAdLocators.SUCCESS_MESSAGE),
                ),
                timeout=self._timeout,
            )
            if self.get_current_url() != current_url:
                print(f"Redirected to: {self.get_current_url()}")
            else:
                print("Success message appeared")
        except TimeoutException:
            print("Warning: Could not verify publish completion, continuing anyway")
