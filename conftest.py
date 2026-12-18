# conftest.py = the MANAGER 🔑 (opens and closes the app for every test)
from pathlib import Path

import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options

from pages.login_page import LoginPage

# The folder this file is in (day07) → screenshots go to day07/screenshots
HERE = Path(__file__).parent


@pytest.fixture
def driver():
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.device_name = "emulator-5554"
    options.app_package = "com.saucelabs.mydemoapp.android"
    options.app_activity = "com.saucelabs.mydemoapp.android.view.activities.SplashActivity"
    driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
    yield driver
    driver.quit()


# A fixture can USE another fixture: logged_in asks for driver, logs in, gives the driver on
@pytest.fixture
def logged_in(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("bod@example.com", "10203040")
    login_page.is_closed()
    yield driver


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    report = yield
    if report.when == "call" and report.failed and "driver" in item.funcargs:
        folder = HERE / "screenshots"
        folder.mkdir(exist_ok=True)
        item.funcargs["driver"].save_screenshot(str(folder / f"{item.name}.png"))
    return report
