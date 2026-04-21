from __future__ import annotations

from uuid import uuid4


from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators.ads import CreateAdLocators, ProfileLocators
from locators.auth import AuthLocators
from locators.common import CommonLocators
from pages.auth_page import AuthPage
from pages.create_ad_page import CreateAdPage
from pages.main_page import MainPage
from pages.profile_page import ProfilePage

DEFAULT_WAIT = 20


def _wait(driver, timeout: float = DEFAULT_WAIT) -> WebDriverWait:
    return WebDriverWait(driver, timeout)


def _document_complete(driver) -> bool:
    return driver.execute_script("return document.readyState") == "complete"


class TestCreateAd:
    def test_authorized_user_can_create_ad(self, driver, creds):
        email, password = creds

        title = f"Автотест {uuid4().hex[:8]}"
        description = "Описание товара для автотеста"
        price = "1000"

        wait = _wait(driver)

        print(f"\n=== Starting test with title: {title} ===")

        main = MainPage(driver)
        main.open_main()
        print("1. Main page opened")
        wait.until(_document_complete)

        main.click_login_and_register()
        print("2. Clicked login button")
        wait.until(EC.visibility_of_element_located(AuthLocators.LOGIN_SHELL))

        auth = AuthPage(driver)
        auth.login(email=email, password=password)
        print("3. Login completed")

        wait.until(lambda _d: main.user_name_is_visible())
        assert main.user_name_is_visible() is True
        print("4. User is logged in")

        main.click_place_ad()
        print("5. Clicked place ad button")

        wait.until(
            EC.any_of(
                EC.visibility_of_element_located(CreateAdLocators.TITLE_INPUT),
                EC.visibility_of_element_located(CreateAdLocators.TITLE_INPUT_ALT),
            )
        )

        ad = CreateAdPage(driver)
        ad.fill_title(title)
        print("6. Title filled")

        ad.fill_description(description)
        print("7. Description filled")

        ad.fill_price(price)
        print("8. Price filled")

        ad.select_category_first_available()
        print("9. Category selected")

        ad.select_city_first_available()
        print("10. City selected")

        ad.choose_any_condition()
        print("11. Condition selected")

        ad.publish()
        print("12. Published")

        profile = ProfilePage(driver)
        profile.open_profile()
        print("13. Profile opened directly")

        wait.until(
            EC.any_of(
                EC.visibility_of_element_located(ProfileLocators.MY_ADS_BLOCK),
                lambda d: title in d.page_source,
            )
        )

        def find_ad_on_all_pages(search_title: str) -> bool:
            max_pages = 100
            current_page = 1
            page_wait = _wait(driver, 15)

            while current_page <= max_pages:
                print(f"Проверяем страницу {current_page}")

                if search_title in driver.page_source:
                    print(f"✅ Объявление найдено на странице {current_page}")
                    return True

                try:
                    next_button = page_wait.until(
                        EC.element_to_be_clickable(ProfileLocators.PAGINATION_NEXT_RIGHT)
                    )
                except TimeoutException:
                    print("Достигнут конец списка объявлений")
                    break

                driver.execute_script("arguments[0].scrollIntoView();", next_button)
                next_button.click()
                try:
                    page_wait.until(EC.staleness_of(next_button))
                except TimeoutException:
                    pass
                page_wait.until(_document_complete)
                try:
                    WebDriverWait(driver, 10).until(lambda d: search_title in d.page_source)
                except TimeoutException:
                    pass

                current_page += 1

            return False

        found = find_ad_on_all_pages(title)

        if not found:
            print("Объявление не найдено, пробуем обновить страницу...")
            driver.refresh()
            wait.until(_document_complete)
            found = find_ad_on_all_pages(title)

        assert found, f"Объявление с названием '{title}' не найдено в профиле"
        print("=== Тест успешно завершен ===")


class TestCreateAdUnauthorized:
    def test_unauthorized_user_sees_auth_modal(self, driver):
        main = MainPage(driver)
        main.open_main()
        main.click_place_ad()

        _wait(driver).until(EC.visibility_of_element_located(CommonLocators.PLACE_AD_REQUIRES_AUTH_MESSAGE))
        assert main.is_visible(CommonLocators.PLACE_AD_REQUIRES_AUTH_MESSAGE) is True
