from __future__ import annotations

from locators.auth import AuthLocators
from locators.common import CommonLocators
from pages.base_page import BasePage
from selenium.common.exceptions import StaleElementReferenceException



class AuthPage(BasePage):
    def go_to_registration(self) -> None:
        self.click(AuthLocators.NO_ACCOUNT_BUTTON)

    def login(self, email: str, password: str) -> None:
        self.type(AuthLocators.EMAIL_INPUT, email)
        self.type(AuthLocators.PASSWORD_INPUT, password)
        self.click(AuthLocators.SUBMIT_LOGIN_BUTTON)

        # Ждем успешной авторизации с обработкой stale element
        def logged_in(_driver) -> bool:
            try:
                for modal in self.find_elements(AuthLocators.LOGIN_SHELL):
                    try:
                        if modal.is_displayed():
                            return False
                    except Exception:
                        pass

                login_btns = self.find_elements(CommonLocators.LOGIN_AND_REGISTER_BUTTON)
                if not any(self._is_element_stable(el) for el in login_btns):
                    return True

                logout_btns = self.find_elements(CommonLocators.LOGOUT_BUTTON)
                if any(self._is_element_stable(el) for el in logout_btns):
                    return True

                profile_links = self.find_elements(CommonLocators.PROFILE_LINK)
                if any(self._is_element_stable(el) for el in profile_links):
                    return True

                return False
            except StaleElementReferenceException:
                return False

        self.wait_until(logged_in, timeout=20)

    def _is_element_stable(self, element) -> bool:
        """Проверяет, стабилен ли элемент (не stale)"""
        try:
            return element.is_displayed()
        except StaleElementReferenceException:
            return False
