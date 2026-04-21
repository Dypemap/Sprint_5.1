from __future__ import annotations

from locators.auth import RegisterLocators
from pages.base_page import BasePage



class RegisterPage(BasePage):
    def register(self, email: str, password: str) -> None:
        self.type(RegisterLocators.EMAIL_INPUT, email)
        self.type(RegisterLocators.PASSWORD_INPUT, password)
        self.type(RegisterLocators.REPEAT_PASSWORD_INPUT, password)
        self.click(RegisterLocators.SUBMIT_REGISTER_BUTTON)

    def go_to_login(self) -> None:
        self.js_click(RegisterLocators.ALREADY_HAVE_ACCOUNT_BUTTON)

    def submit_with_only_email(self, email: str) -> None:
        self.type(RegisterLocators.EMAIL_INPUT, email)
        self.click(RegisterLocators.SUBMIT_REGISTER_BUTTON)

    def error_is_visible(self) -> bool:
        return self.is_visible(RegisterLocators.ERROR_TEXT)

    def fields_marked_error(self) -> bool:
        error_nodes = self.find_elements(RegisterLocators.ERROR_TEXT)
        return self.is_visible(RegisterLocators.EMAIL_FIELD_ERROR_STATE) and len(error_nodes) >= 3
