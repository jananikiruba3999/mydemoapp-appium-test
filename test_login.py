# Appium Day 6 - the tests 🧾
# Part 3: type the first test (test_app_opens) below
# Run from D:\Appium_Testing:   py -m pytest day06 -v
import pytest
from appium.webdriver.common.appiumby import AppiumBy
# Import the page CLASSES (file name small_letters, class CapitalWords: Day 13!)
from pages.login_page import LoginPage
from pages.products_page import ProductsPage


def test_app_opens(driver):
    title = driver.find_element(AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/productTV")
    assert title.text == "Products"


def test_products_screen_opens(driver):
    # Create the page object and give it the driver
    products = ProductsPage(driver)
    assert products.title() == "Products"
    assert products.first_product() == "Sauce Labs Backpack"


# Task 3b: smoke = the most important check (run only these with: -m smoke)
@pytest.mark.smoke
def test_valid_login(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("bod@example.com", "10203040")
    assert login_page.is_closed()


# Task 3a: ONE test + a data table (Day 14!) replaces test_empty_username + test_empty_password
# Each row = one run = a fresh app (the driver fixture runs once per row)
@pytest.mark.parametrize("username, password, error_locator, message", [
    # username            password     where the error shows    expected text
    ("",                  "10203040",  LoginPage.NAME_ERROR,     "Username is required"),
    ("bod@example.com",   "",          LoginPage.PASSWORD_ERROR, "Enter Password"),
    # locked user: the message shows under the PASSWORD field (seen in the failure screenshot!)
    ("alice@example.com", "10203040",  LoginPage.PASSWORD_ERROR, "Sorry this user has been locked out."),
], ids=["no_username", "no_password", "locked_user"])
def test_login_errors(driver, username, password, error_locator, message):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(username, password)
    assert login_page.read(error_locator) == message


def test_logout(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("bod@example.com", "10203040")
    login_page.is_closed()
    login_page.logout()
    assert login_page.read(LoginPage.LOGIN_BTN) == "Login"

