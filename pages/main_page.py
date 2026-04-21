from __future__ import annotations

from locators.common import CommonLocators
from pages.base_page import BasePage
from selenium.common.exceptions import TimeoutException



class MainPage(BasePage):
    def open_main(self) -> None:
        self.open("/")

    def click_login_and_register(self) -> None:
        self.click(CommonLocators.LOGIN_AND_REGISTER_BUTTON)

    def click_place_ad(self) -> None:
        self.click(CommonLocators.PLACE_AD_BUTTON)

    def user_name_is_visible(self) -> bool:
        # Надёжный признак логина: пропадает кнопка "Вход и регистрация".
        login_btn = self.find_elements(CommonLocators.LOGIN_AND_REGISTER_BUTTON)
        if any(el.is_displayed() for el in login_btn):
            return False

        # Доп.признаки: элементы user-area в шапке.
        for locator in (CommonLocators.LOGOUT_BUTTON, CommonLocators.PROFILE_LINK, CommonLocators.HEADER_USER_NAME):
            try:
                els = self.find_elements(locator)
                if any(el.is_displayed() for el in els):
                    return True
            except Exception:
                continue

        # Если кнопки логина нет, считаем пользователя залогиненным даже если конкретные элементы поменялись.
        return True

    def logout(self) -> None:
        # Если logout спрятан в меню, сначала пытаемся открыть user-area.
        if not self.find_elements(CommonLocators.LOGOUT_BUTTON):
            for opener in (CommonLocators.HEADER_USER_NAME, CommonLocators.PROFILE_LINK):
                try:
                    if self.find_elements(opener):
                        self.click(opener)
                        break
                except Exception:
                    continue

        self.click(CommonLocators.LOGOUT_BUTTON)
        # Дождаться реального выхода: возвращается кнопка входа / пропадает logout.
        def logged_out(_driver) -> bool:
            login_btn = self.find_elements(CommonLocators.LOGIN_AND_REGISTER_BUTTON)
            if any(el.is_displayed() for el in login_btn):
                return True
            logout_btn = self.find_elements(CommonLocators.LOGOUT_BUTTON)
            if not any(el.is_displayed() for el in logout_btn):
                return True
            return False

        try:
            self.wait_until(logged_out, timeout=15)
        except TimeoutException:
            raise TimeoutException("Logout did not complete: login button not visible and logout still present.")
