from selenium.webdriver.common.by import By



class AuthLocators:
    LOGIN_SHELL = (By.XPATH, "//form[contains(@class,'popUp_shell')][.//button[normalize-space()='Войти']]")
    NO_ACCOUNT_BUTTON = (By.XPATH, "//button[normalize-space()='Нет аккаунта']")
    SUBMIT_LOGIN_BUTTON = (By.XPATH, "//button[normalize-space()='Войти']")

    EMAIL_INPUT = (By.XPATH, "//input[@name='email']")
    PASSWORD_INPUT = (By.XPATH, "//input[@name='password']")


class RegisterLocators:
    REGISTER_SHELL = (By.XPATH, "//form[contains(@class,'popUp_shell')][.//button[normalize-space()='Создать аккаунт']]")
    SUBMIT_REGISTER_BUTTON = (By.XPATH, "//button[normalize-space()='Создать аккаунт']")
    ALREADY_HAVE_ACCOUNT_BUTTON = (By.XPATH, "//button[normalize-space()='Уже есть аккаунт']")

    EMAIL_INPUT = (By.XPATH, "//form[contains(@class,'popUp_shell')]//input[@name='email']")
    PASSWORD_INPUT = (By.XPATH, "//form[contains(@class,'popUp_shell')]//input[@name='password']")
    REPEAT_PASSWORD_INPUT = (By.XPATH, "//form[contains(@class,'popUp_shell')]//input[@name='submitPassword']")

    # Validation UI (on wrong email format / existing email)
    ERROR_TEXT = (
        By.XPATH,
        "//form[contains(@class,'popUp_shell')]//*["
        "normalize-space()='Ошибка' or "
        "contains(@class,'error') or contains(@class,'Error') or "
        "@role='alert' or @aria-live='assertive'"
        "]",
    )
    EMAIL_FIELD_ERROR_STATE = (By.XPATH, "//form[contains(@class,'popUp_shell')]//*[contains(@class,'inputError')][.//input[@name='email']]")

