from __future__ import annotations

from pages.auth_page import AuthPage
from pages.register_page import RegisterPage
from pages.main_page import MainPage
from utils.email import generate_email


class TestRegistration:
    def test_user_can_register(self, driver):
        main = MainPage(driver)
        main.open_main()
        main.click_login_and_register()

        auth = AuthPage(driver)
        auth.go_to_registration()

        reg = RegisterPage(driver)
        email = generate_email()
        password = "Qwerty123!"
        reg.register(email=email, password=password)

        assert reg.error_is_visible() is False

    def test_register_email_not_by_mask_shows_error(self, driver):
        main = MainPage(driver)
        main.open_main()
        main.click_login_and_register()

        auth = AuthPage(driver)
        auth.go_to_registration()

        reg = RegisterPage(driver)
        reg.submit_with_only_email(email="not-an-email")

        assert reg.error_is_visible() is True
        assert reg.fields_marked_error() is True

    def test_register_existing_user_shows_error(self, driver, existing_user_creds):
        existing_email, _ = existing_user_creds

        main = MainPage(driver)
        main.open_main()
        main.click_login_and_register()

        auth = AuthPage(driver)
        auth.go_to_registration()

        reg = RegisterPage(driver)
        reg.register(email=existing_email, password="Qwerty123!")

        assert reg.error_is_visible() is True

