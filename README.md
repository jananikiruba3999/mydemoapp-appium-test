# 📱 My Demo App – Android test automation (Appium + Python)

End-to-end mobile tests for the Sauce Labs **My Demo App** (Android) using **Appium 3 (UiAutomator2)**, **pytest** and the **Page Object Model**.

## What is tested (14 tests)
| File | Tests |
|---|---|
| `test_login.py` | app opens, products screen, valid login (smoke), 3 login errors (parametrized), logout |
| `test_cart.py` | add to cart → badge (smoke), cart item + total for 1 and 2 items (parametrized), remove item → empty cart |
| `test_checkout.py` | checkout needs login, full checkout → "Checkout Complete" (smoke), empty address → error |

## Framework
```
conftest.py        driver fixture (start/quit app), logged_in fixture, screenshot on failure
pages/
  base_page.py     BasePage: tap / type / read with explicit waits, hide_keyboard
  login_page.py    Login screen
  products_page.py Products list
  product_page.py  Product details: add to cart, badge, open cart
  cart_page.py     My Cart: items, total, remove, checkout
  checkout_page.py Address → payment → review → complete
test_*.py          tests (no waits, no locators, only page methods + asserts)
```
- **No `sleep`**: every action waits with `WebDriverWait` inside BasePage.
- **Fresh app per test** (function-scoped fixture) → tests are independent.
- **Screenshot on failure** saved to `screenshots/<test name>.png`.
- Locators prefer **accessibility id**, then **resource-id**.

## Run
Requirements: Android emulator (`emulator-5554`) with My Demo App installed ([download version 2.3.0](https://github.com/saucelabs/my-demo-app-android/releases/tag/2.3.0), file `mda-2.3.0-27.apk`), Appium server with the UiAutomator2 driver on `http://127.0.0.1:4723`.
```
git clone https://github.com/jananikiruba3999/mydemoapp-appium-test.git
cd mydemoapp-appium-test
pip install -r requirements.txt
appium                                  # terminal 1
py -m pytest -v                         # all tests
py -m pytest -m smoke -v                # most important only
py -m pytest --html=report.html --self-contained-html
```
