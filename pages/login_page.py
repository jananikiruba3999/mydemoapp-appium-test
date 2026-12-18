# LoginPage = menu card of the Login screen 📋 (inherits BasePage)
# Part 4b: type the LoginPage class below
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
# Our parent class
from pages.base_page import BasePage


class LoginPage(BasePage):
    MENU = (AppiumBy.ACCESSIBILITY_ID, "View menu")
    LOGIN_ITEM = (AppiumBy.ACCESSIBILITY_ID, "Login Menu Item")
    USERNAME = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/nameET")
    PASSWORD = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/passwordET")
    LOGIN_BTN = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/loginBtn")
    NAME_ERROR = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/nameErrorTV")
    PASSWORD_ERROR = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/passwordErrorTV")
    LOGOUT_ITEM = (AppiumBy.ACCESSIBILITY_ID, "Logout Menu Item")
    LOGOUT_OK = (AppiumBy.ID, "android:id/button1")

    def open(self):
        self.tap(self.MENU)
        self.tap(self.LOGIN_ITEM)

    def login(self, username, password):
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        if self.driver.is_keyboard_shown():
            self.driver.hide_keyboard()
        self.tap(self.LOGIN_BTN)

    def logout(self):
        self.tap(self.MENU)
        self.tap(self.LOGOUT_ITEM)
        self.tap(self.LOGOUT_OK)

    def is_closed(self):
        return self.wait.until(EC.invisibility_of_element_located(self.LOGIN_BTN))
