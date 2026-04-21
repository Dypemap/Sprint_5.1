from __future__ import annotations

from pages.auth_page import AuthPage
from pages.main_page import MainPage



class TestLogout:
    def test_user_can_logout(self, driver, creds):
        email, password = creds

        main = MainPage(driver)
        main.open_main()
        main.click_login_and_register()

        auth = AuthPage(driver)
        auth.login(email=email, password=password)

        assert main.user_name_is_visible() is True

        main.logout()

        assert main.user_name_is_visible() is False

