import re
from playwright.sync_api import Page, expect


def test_basicelements(page: Page) -> None:
    page.goto("https://the-internet.herokuapp.com/add_remove_elements/")
    page.get_by_role("button", name="Add Element").click()
    expect(page.get_by_role("button", name="Delete")).to_be_visible()
    page.get_by_role("button", name="Add Element").click()
    expect(page.get_by_role("button", name="Delete").nth(1)).to_be_visible()
    page.get_by_role("button", name="Add Element").click()
    expect(page.get_by_role("button", name="Delete").nth(2)).to_be_visible()
    page.get_by_role("button", name="Delete").nth(2).click()
    page.get_by_role("button", name="Delete").nth(1).click()
    page.get_by_role("button", name="Delete").click()
    expect(page.get_by_role("button", name="Add Element")).to_be_visible()


def test_basic_elements_optimized(page: Page) -> None:
    delete_button = page.get_by_role("button", name="Delete")
    add_element_button = page.get_by_role("button", name="Add Element")

    page.goto("https://the-internet.herokuapp.com/add_remove_elements/")
    expect(add_element_button).to_be_visible()
    add_element_button.click()
    expect(delete_button).to_be_visible()
    add_element_button.click()
    expect(delete_button.nth(1)).to_be_visible()

    while delete_button.count() > 0:
        delete_button.first.click()

    expect(add_element_button).to_be_visible()
    expect(delete_button).to_have_count(0)
    



def test_loginpage(page: Page) -> None:
  
    page.goto("https://the-internet.herokuapp.com/login")
    page.get_by_role("textbox", name="Username").click()
    page.get_by_role("textbox", name="Username").fill("tomsmith")
    page.get_by_role("textbox", name="Password").click()
    page.get_by_role("textbox", name="Password").fill("SuperSecretPassword!")
    page.get_by_role("button", name=" Login").click()
    page.get_by_role("heading", name="Secure Area", exact=True).click()
    page.get_by_role("heading", name="Secure Area", exact=True).click()
    page.get_by_role("heading", name="Welcome to the Secure Area.").click()

    # ---------------------

def test_checkbox(page: Page) -> None:
    checkbox1 = page.get_by_role("checkbox").first
    checkbox2 = page.get_by_role("checkbox").last
    page.goto("https://the-internet.herokuapp.com/checkboxes")
    checkbox1.check()
    checkbox2.uncheck()
    expect(checkbox1).to_be_checked()
    expect(checkbox2).to_be_checked(checked=False)

def test_dropdowns(page: Page) -> None:
    dropdown = page.locator("#dropdown")
    page.goto("https://the-internet.herokuapp.com/dropdown")

    dropdown.select_option("Option 1")
    expect(dropdown).to_have_value("1")

    dropdown.select_option("Option 2")
    expect(dropdown).to_have_value("2")


def test_upload(page: Page) -> None:
    page.goto("https://the-internet.herokuapp.com/upload")

    page.locator("#file-upload").set_input_files(
        "tests/test_data/example.txt"
    )
    page.locator("#file-submit").click()

    expect(page.locator("#uploaded-files")).to_contain_text("/Users/SusanSowmya/Desktop/pythonplaywright/tests/test_herokuapp.py")

# hovers
def test_hover(page: Page) -> None:
    hover_image = page.get_by_role("img").first
    page.goto("https://the-internet.herokuapp.com/hovers")
    hover_image.hover()
    expect(hover_image).to_be_visible()
    hover_image.click()
    expect(hover_image).to_be_visible()


# drag and drop
def test_drag_and_drop(page: Page) -> None:
    page.goto("https://the-internet.herokuapp.com/drag_and_drop")
    a = page.locator("#column-a")
    b = page.locator("#column-b")
    a.drag_to(b)
    expect(a).to_have_text("B")
    b.drag_to(a)
    expect(a).to_have_text("A")
