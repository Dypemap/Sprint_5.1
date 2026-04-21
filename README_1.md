# Sprint 5.0 — UI tests (pytest + Selenium)

UI-тесты для сервиса `qa-desk` на `pytest` и `selenium` в браузере **Google Chrome**.

## Что тестируем

- Регистрация пользователя
- Login пользователя
- Logout пользователя
- Создание объявления

Сервис: `https://qa-desk.stand.praktikum-services.ru/`

## Требования

- Linux / macOS / Windows
- Python 3.10+ (рекомендуется)
- Установленный Google Chrome

`selenium` 4 использует Selenium Manager и сам подберёт драйвер для Chrome (отдельно скачивать chromedriver обычно не нужно).

## Установка

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Запуск

Обычный запуск:

```bash
pytest
```

Headless-режим:

```bash
HEADLESS=1 pytest
```

## Данные для тестов

Для тестов login/logout/создания объявления нужен заранее созданный пользователь.
Укажите учётные данные через переменные окружения:

```bash
export QA_DESK_EMAIL="01892b@gmail.com"
export QA_DESK_PASSWORD="123456"
pytest
```

Если переменные не заданы, соответствующие тесты будут падать с понятной ошибкой (чтобы не было неоднозначности/условий в тесте).

## Структура

- `tests/` — тесты и фикстуры (`conftest.py`)
- `pages/` — Page Object’ы (без локаторов в тестах)
- `locators/` — локаторы элементов
- `utils/` — небольшие утилиты (например генерация email)
