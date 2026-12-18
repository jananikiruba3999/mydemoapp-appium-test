# ProductsPage = menu card of the Products screen 📋 (inherits BasePage)
from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class ProductsPage(BasePage):
    TITLE = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/productTV")
    PRODUCT_NAMES = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/titleTV")
    # 4 products share this accessibility id → tap() takes the FIRST one (the Backpack)
    PRODUCT_IMAGE = (AppiumBy.ACCESSIBILITY_ID, "Product Image")

    def title(self):
        return self.read(self.TITLE)

    def first_product(self):
        self.read(self.PRODUCT_NAMES)
        return self.driver.find_elements(*self.PRODUCT_NAMES)[0].text

    # NEW Day 7: tap the PHOTO, not the name (Day 3: the name does nothing!)
    def open_first_product(self):
        self.tap(self.PRODUCT_IMAGE)
