# Day 7 - cart tests 🛒   Run from D:\Appium_Testing:  py -m pytest day07 -v
import pytest
from pages.products_page import ProductsPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage


@pytest.mark.smoke
def test_add_to_cart_badge(driver):
    ProductsPage(driver).open_first_product()
    product = ProductPage(driver)
    product.add_to_cart()
    assert product.cart_count() == "1"


@pytest.mark.regression
@pytest.mark.parametrize("quantity, items, total", [
    (1, "1 Items", "$ 29.99"),
    (2, "2 Items", "$ 59.98"),
], ids=["one_backpack", "two_backpacks"])
def test_cart_shows_item(driver, quantity, items, total):
    ProductsPage(driver).open_first_product()
    product = ProductPage(driver)
    product.add_to_cart(quantity)
    product.open_cart()
    cart = CartPage(driver)
    assert cart.item_count() == items
    assert cart.item_name() == "Sauce Labs Backpack"
    assert cart.total() == total


@pytest.mark.regression
def test_remove_item(driver):
    ProductsPage(driver).open_first_product()
    product = ProductPage(driver)
    product.add_to_cart()
    product.open_cart()
    cart = CartPage(driver)
    cart.remove_item()
    assert cart.empty_message() == "No Items"
