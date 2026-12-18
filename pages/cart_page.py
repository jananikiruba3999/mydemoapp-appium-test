# CartPage = menu card of the My Cart screen 📋
from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class CartPage(BasePage):
    ITEM_NAME = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/titleTV")
    ITEM_COUNT = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/itemsTV")
    TOTAL = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/totalPriceTV")
    REMOVE = (AppiumBy.ACCESSIBILITY_ID, "Removes product from cart")
    CHECKOUT = (AppiumBy.ACCESSIBILITY_ID, "Confirms products for checkout")
    EMPTY_TITLE = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/noItemTitleTV")

    def item_count(self):
        return self.read(self.ITEM_COUNT)

    def item_name(self):
        return self.read(self.ITEM_NAME)

    def total(self):
        return self.read(self.TOTAL)

    def remove_item(self):
        self.tap(self.REMOVE)

    def empty_message(self):
        return self.read(self.EMPTY_TITLE)

    def proceed_to_checkout(self):
        self.tap(self.CHECKOUT)
