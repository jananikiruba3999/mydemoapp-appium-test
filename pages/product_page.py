# ProductPage = menu card of the product DETAILS screen 📋 (one product)
from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class ProductPage(BasePage):
    PLUS = (AppiumBy.ACCESSIBILITY_ID, "Increase item quantity")
    ADD_TO_CART = (AppiumBy.ACCESSIBILITY_ID, "Tap to add product to cart")
    CART_BADGE = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cartTV")
    CART_ICON = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cartIV")

    def add_to_cart(self, quantity=1):
        # the screen starts at 1, so tap + one time less than the quantity
        for _ in range(quantity - 1):
            self.tap(self.PLUS)
        self.tap(self.ADD_TO_CART)

    def cart_count(self):
        return self.read(self.CART_BADGE)

    def open_cart(self):
        self.tap(self.CART_ICON)
