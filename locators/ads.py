from selenium.webdriver.common.by import By



class CreateAdLocators:
    TITLE_INPUT = (By.XPATH, "//input[contains(@placeholder,'Название') or @name='title']")
    TITLE_INPUT_ALT = (By.NAME, "title")

    DESCRIPTION_TEXTAREA = (By.XPATH, "//textarea[contains(@placeholder,'Описание') or contains(@placeholder,'Описание товара') or @name='description']")
    DESCRIPTION_TEXTAREA_ALT = (By.NAME, "description")

    PRICE_INPUT = (By.XPATH, "//input[contains(@placeholder,'Стоимость') or @name='price' or @type='number']")
    PRICE_INPUT_ALT = (By.NAME, "price")

    CATEGORY_DROPDOWN = (By.XPATH, "//*[self::select or @role='combobox'][contains(.,'Категория') or @name='category']")
    CITY_DROPDOWN = (By.XPATH, "//*[self::select or @role='combobox'][contains(.,'Город') or @name='city']")

    # Radio inputs can be present but hidden; page object filters visible/enabled ones.
    CONDITION_RADIO_ANY = (By.XPATH, "//input[@type='radio']")

    @staticmethod
    def condition_radio_by_index(index: int):
        """Нумерация с 1, как в XPath-позициях."""
        return (By.XPATH, f"(//input[@type='radio'])[{index}]")
    # Some layouts use a clickable label/button for "Любое" instead of a directly clickable input.
    CONDITION_ANY_LABEL = (
        By.XPATH,
        "//*[self::label or self::button or self::span][contains(normalize-space(),'Любое') or contains(normalize-space(),'любой')]",
    )

    PUBLISH_BUTTON = (By.XPATH, "//button[normalize-space()='Опубликовать']")
    PUBLISH_BUTTON_ALT = (By.XPATH, "//button[contains(text(),'Опубликовать')]")

    # Сообщение об успешной публикации (разные варианты текста вёрстки)
    SUCCESS_MESSAGE = (
        By.XPATH,
        "//*[contains(text(),'опубликовано') or contains(text(),'Объявление опубликовано') or contains(text(),'успешно')]",
    )


class ProfileLocators:
    PROFILE_LINK = (
        By.XPATH,
        "//a[contains(@href,'profile') or normalize-space()='Профиль'] | //button[normalize-space()='Профиль']",
    )
    MY_ADS_BLOCK = (By.XPATH, "//*[contains(.,'Мои объявления') and (self::div or self::section or self::h2 or self::h3)]")

    # Локатор для списка объявлений пользователя
    AD_ITEM = (By.XPATH, "//div[contains(@class,'ad') or contains(@class,'Ad') or contains(@class,'card')]")

    PAGINATION_NEXT_RIGHT = (
        By.XPATH,
        "//button[contains(@class,'arrowButton') and contains(@class,'arrowButton--right')]",
    )

    # Шаблоны XPath: подстановка через str.format(literal=…), где literal — результат _xpath_string_literal
    MY_AD_TITLE_TEMPLATE_ANY_NODE = "//*[contains(text(), {literal})]"
    MY_AD_TITLE_TEMPLATE_UNDER_AD_DIV = "//div[contains(@class, 'ad')]//*[contains(text(), {literal})]"
    MY_AD_TITLE_TEMPLATE_WITH_TITLE_CLASS = "//*[contains(@class, 'title') and contains(text(), {literal})]"

    @staticmethod
    def _xpath_string_literal(value: str) -> str:
        """Безопасная подстановка строки в XPath contains(text(), …)."""
        if "'" not in value:
            return f"'{value}'"
        if '"' not in value:
            return f'"{value}"'
        parts = value.split("'")
        return "concat(" + ", \"'\", ".join([f"'{p}'" for p in parts]) + ")"

    @classmethod
    def my_ad_title_locators(cls, title: str) -> list[tuple[str, str]]:
        lit = cls._xpath_string_literal(title)
        templates = (
            cls.MY_AD_TITLE_TEMPLATE_ANY_NODE,
            cls.MY_AD_TITLE_TEMPLATE_UNDER_AD_DIV,
            cls.MY_AD_TITLE_TEMPLATE_WITH_TITLE_CLASS,
        )
        return [(By.XPATH, template.format(literal=lit)) for template in templates]
