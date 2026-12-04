from playwright.sync_api import Page
 
 
def test_firstcase(page: Page):
    page.goto("https://www.saucedemo.com/")