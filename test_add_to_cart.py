import re
from playwright.sync_api import Playwright, sync_playwright, expect

#define the test
def test_add_to_cart(playwright: Playwright) -> None:
    #launch the chromium browser
    browser = playwright.chromium.launch(headless=True)
    # create new browser context
    context = browser.new_context()
    # open a new page in the browser
    page = context.new_page()
    #Navigate to the saucedemo website
    page.goto("https://www.saucedemo.com/")
    #click the username field
    page.locator("[data-test=\"username\"]").click()
    # Enter the username
    page.locator("[data-test=\"username\"]").fill("standard_user")
    #click the passsword field
    page.locator("[data-test=\"password\"]").click()
    #Enter the password
    page.locator("[data-test=\"password\"]").fill("secret_sauce")
    #click the login button
    page.locator("[data-test=\"login-button\"]").click()
    #click the project description text
    page.get_by_text("carry.allTheThings() with the").click()
    #click the add to cart button for the saucelab backpack
    page.locator("[data-test=\"add-to-cart-sauce-labs-backpack\"]").click()

    # ---------------------
    #clost the browser context
    context.close()
    #close the browser
    browser.close()