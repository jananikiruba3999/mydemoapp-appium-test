# BasePage = the HOUSE RULES 🤝: tap / type / read, each with an explicit wait inside
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def tap(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator, text):
        field = self.wait.until(EC.visibility_of_element_located(locator))
        field.clear()
        field.send_keys(text)

    def read(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator)).text

    # NEW Day 7: every form screen needs this, so it lives in the house rules
    def hide_keyboard(self):
        if self.driver.is_keyboard_shown():
            self.driver.hide_keyboard()
