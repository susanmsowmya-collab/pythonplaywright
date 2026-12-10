import re
from playwright.sync_api import Page, expect
import pytest


@pytest.mark.parametrize(
    "username, password",
    [
        ("standard_user", "secret_sauce"),
        ("locked_out_user", "secret_sauce"),
        ("performance_glitch_user", "secret_sauce"),
    ],
)
def test_login_and_purchase(page: Page, username: str, password: str) -> None:
    page.goto("https://www.saucedemo.com/")
    page.locator('[data-test="username"]').click()
    page.locator('[data-test="username"]').fill(username)
    page.locator('[data-test="password"]').fill(password)
    page.locator('[data-test="login-button"]').click()

    if username == "locked_out_user":
        assert page.locator(
            '[data-test="error"]'
        ).is_visible(), "Epic sadface: Sorry, this user has been locked out."
        return

    page.locator('[data-test="add-to-cart-sauce-labs-backpack"]').click()
    page.locator('[data-test="shopping-cart-link"]').click()
    page.locator('[data-test="checkout"]').click()
    page.locator('[data-test="firstName"]').click()
    page.locator('[data-test="firstName"]').fill("Test")
    page.locator('[data-test="firstName"]').press("Tab")
    page.locator('[data-test="lastName"]').fill("User")
    page.locator('[data-test="lastName"]').press("Tab")
    page.locator('[data-test="postalCode"]').fill("03801")
    page.locator('[data-test="continue"]').click()
    page.locator('[data-test="finish"]').click()
    message = page.locator('[data-test="complete-header"]').text_content()
    assert message == "Thank you for your order!"
