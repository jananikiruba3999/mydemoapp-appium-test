# Day 7 - checkout tests 💳
import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def go_to_checkout(driver):
    ProductsPage(driver).open_first_product()
    product = ProductPage(driver)
    product.add_to_cart()
    product.open_cart()
    CartPage(driver).proceed_to_checkout()


@pytest.mark.regression
def test_checkout_needs_login(driver):
    go_to_checkout(driver)
    assert LoginPage(driver).read(LoginPage.LOGIN_BTN) == "Login"


@pytest.mark.smoke
def test_complete_checkout(logged_in):
    go_to_checkout(logged_in)
    checkout = CheckoutPage(logged_in)
    checkout.fill_address("Rebecca Winter", "Mandorley 112", "Truro", "89750", "United Kingdom")
    checkout.fill_payment("Rebecca Winter", "3258125675687891", "0330", "123")
    assert checkout.order_total() == "$ 35.98"
    checkout.place_order()
    assert checkout.complete_title() == "Checkout Complete"


@pytest.mark.regression
def test_address_required(logged_in):
    go_to_checkout(logged_in)
    checkout = CheckoutPage(logged_in)
    checkout.tap(CheckoutPage.TO_PAYMENT)
    assert checkout.read(CheckoutPage.FULL_NAME_ERROR) == "Please provide your full name."
