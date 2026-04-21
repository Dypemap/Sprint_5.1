from __future__ import annotations
import os
import sys
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

PROJECT_ROOT = str(Path(__file__).resolve().parents[1])
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)


@pytest.fixture(scope="function")
def driver():
    options = Options()
    options.add_argument("--window-size=1400,900")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-blink-features=AutomationControlled")

    headless = os.getenv("HEADLESS", "").strip() in {"1", "true", "True", "yes", "YES"}
    if headless:
        options.add_argument("--headless=new")

    drv = webdriver.Chrome(options=options)
    drv.set_page_load_timeout(60)
    drv.set_script_timeout(60)

    yield drv

    # Принудительно закрываем браузер после теста
    print("\nClosing browser...")
    try:
        drv.quit()
        print("Browser closed successfully")
    except Exception as e:
        print(f"Error closing browser: {e}")
        # Принудительно убиваем процесс, если нужно
        try:
            drv.service.process.kill()
        except:
            pass


@pytest.fixture()
def creds():
    return "01892e@gmail.com", "Lurker!doska!299792458"


@pytest.fixture()
def existing_user_creds():
    email = os.getenv("QA_DESK_EMAIL")
    password = os.getenv("QA_DESK_PASSWORD")

    if not email or not password:
        email = "01892e@gmail.com"
        password = "Lurker!doska!299792458"

    return email, password