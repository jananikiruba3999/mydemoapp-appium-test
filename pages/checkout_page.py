# CheckoutPage = menu card of the 4 checkout screens 📋 (address → payment → review → complete)
from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

ID = "com.saucelabs.mydemoapp.android:id/"


class CheckoutPage(BasePage):
    # 1. Shipping address
    FULL_NAME = (AppiumBy.ID, ID + "fullNameET")
    ADDRESS = (AppiumBy.ID, ID + "address1ET")
    CITY = (AppiumBy.ID, ID + "cityET")
    ZIP = (AppiumBy.ID, ID + "zipET")
    COUNTRY = (AppiumBy.ID, ID + "countryET")
    FULL_NAME_ERROR = (AppiumBy.ID, ID + "fullNameErrorTV")
    # ⚠️ the 3 buttons all have id paymentBtn → use their accessibility ids (all different)
    TO_PAYMENT = (AppiumBy.ACCESSIBILITY_ID, "Saves user info for checkout")
    # 2. Payment
    CARD_NAME = (AppiumBy.ID, ID + "nameET")
    CARD_NUMBER = (AppiumBy.ID, ID + "cardNumberET")
    EXPIRY = (AppiumBy.ID, ID + "expirationDateET")
    SECURITY_CODE = (AppiumBy.ID, ID + "securityCodeET")
    REVIEW_ORDER = (AppiumBy.ACCESSIBILITY_ID, "Saves payment info and launches screen to review checkout data")
    # 3. Review
    ORDER_TOTAL = (AppiumBy.ID, ID + "totalAmountTV")
    PLACE_ORDER = (AppiumBy.ACCESSIBILITY_ID, "Completes the process of checkout")
    # 4. Complete
    COMPLETE_TITLE = (AppiumBy.ID, ID + "completeTV")

    def fill_address(self, full_name, address, city, zip_code, country):
        self.type(self.FULL_NAME, full_name)
        self.type(self.ADDRESS, address)
        self.type(self.CITY, city)
        self.type(self.ZIP, zip_code)
        self.type(self.COUNTRY, country)
        self.hide_keyboard()
        self.tap(self.TO_PAYMENT)

    def fill_payment(self, card_name, card_number, expiry, security_code):
        self.type(self.CARD_NAME, card_name)
        self.type(self.CARD_NUMBER, card_number)
        self.type(self.EXPIRY, expiry)
        self.type(self.SECURITY_CODE, security_code)
        self.hide_keyboard()
        self.tap(self.REVIEW_ORDER)

    def order_total(self):
        return self.read(self.ORDER_TOTAL)

    def place_order(self):
        self.tap(self.PLACE_ORDER)

    def complete_title(self):
        return self.read(self.COMPLETE_TITLE)
