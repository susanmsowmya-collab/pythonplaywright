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
    assert(add_element_button).is_visible()
    add_element_button.click()
    assert(delete_button).is_visible()
    add_element_button.click()
    assert(delete_button.nth(1)).is_visible()

    while delete_button.count() > 0:
        delete_button.first.click()

    assert add_element_button.is_visible()
    assert delete_button.count() == 0
    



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
    assert checkbox1.is_checked()
    assert not checkbox2.is_checked()

def test_dropdowns(page: Page) -> None:
    dropdown = page.locator("#dropdown")
    page.goto("https://the-internet.herokuapp.com/dropdown")

    dropdown.select_option("Option 1")
    assert dropdown.input_value() == "1"

    dropdown.select_option("Option 2")
    assert dropdown.input_value() == "2"


def test_file_upload(page: Page) -> None:
    page.goto("https://the-internet.herokuapp.com/upload")
    page.locator("#file-upload").click()
    page.locator("#file-upload").set_input_files("tests/test_herokuapp_withAsserts.py")
    page.get_by_role("button", name="Upload").click()
    assert page.get_by_text("example.txt").is_visible()

# hovers
def test_hover(page: Page) -> None:
    hover_image = page.get_by_role("img").first
    page.goto("https://the-internet.herokuapp.com/hovers")
    hover_image.hover()
    assert(hover_image).is_visible()
    hover_image.click()
    assert(hover_image).is_visible()


# drag and drop
def test_drag_and_drop(page: Page) -> None:
    page.goto("https://the-internet.herokuapp.com/drag_and_drop")
    a = page.locator("#column-a")
    b = page.locator("#column-b")
    a.drag_to(b)
    assert a.inner_text() == "B"
    b.drag_to(a)
    assert a.inner_text() == "A"
