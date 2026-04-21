from __future__ import annotations

from locators.ads import ProfileLocators
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC



class ProfilePage(BasePage):
    def open_profile(self) -> None:
        """Открываем профиль напрямую по URL, не полагаясь на клик"""
        self.open("/profile")
        self.wait_until(EC.url_contains("profile"))

    def my_ads_block_is_visible(self) -> bool:
        """Проверяем видимость блока с объявлениями"""
        try:
            return self.is_visible(ProfileLocators.MY_ADS_BLOCK)
        except Exception:
            return False

    def my_ads_contains_title(self, title: str) -> bool:
        """Проверяем наличие объявления по заголовку"""
        for locator in ProfileLocators.my_ad_title_locators(title):
            try:
                if self.is_visible(locator):
                    return True
            except Exception:
                continue
        return False
