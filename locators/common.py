from selenium.webdriver.common.by import By



class CommonLocators:
    LOGIN_AND_REGISTER_BUTTON = (By.XPATH, "//button[normalize-space()='Вход и регистрация']")
    PLACE_AD_BUTTON = (By.XPATH, "//button[normalize-space()='Разместить объявление']")
    PLACE_AD_REQUIRES_AUTH_MESSAGE = (
        By.XPATH,
        "//*[normalize-space()='Чтобы разместить объявление, авторизуйтесь']",
    )

    # Header user area (avatar + name "User")
    HEADER_USER_NAME = (
        By.XPATH,
        "//*[contains(@class,'header') or contains(@class,'Header') or self::header]"
        "//*[normalize-space()='User']",
    )
    PROFILE_LINK = (
        By.XPATH,
        "//a[contains(@href,'profile') or normalize-space()='Профиль'] | //button[normalize-space()='Профиль']",
    )
    LOGOUT_BUTTON = (By.XPATH, "//button[normalize-space()='Выйти']")

