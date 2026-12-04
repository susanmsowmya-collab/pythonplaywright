import re
from playwright.sync_api import Page, expect
import pytest


mobile = "9876543210"


@pytest.mark.parametrize(
    "first_name, last_name, email",
    [
        ("Deepti", "Prem", "deepti@example.com"),
        ("John", "Doe", "john@example.com"),
        ("Jane", "Smith", "jane@example.com"),
    ],
)
def test_practice_form(page: Page, first_name, last_name, email) -> None:
    page.goto("https://demoqa.com/automation-practice-form")

    # Fill required fields using user-facing selectors
    page.get_by_placeholder("First Name").fill(first_name)
    page.get_by_placeholder("Last Name").fill(last_name)
    page.get_by_placeholder("name@example.com").fill(email)
    page.get_by_placeholder("Mobile Number").fill(mobile)

    # Gender: exact=True avoids partial matches
    page.get_by_role("radio", name="Male", exact=True).check()

    # Hobbies: click visible label text (input is hidden)
    page.get_by_text("Sports", exact=True).click()

    # Assert selected states using getter asserts
    assert page.get_by_role("radio", name="Male", exact=True).is_checked()
    assert page.get_by_label("Sports", exact=True).is_checked()

    # Upload file

    # File input has no accessible name (its label is a plain attribute), so use the id
    #page.locator("#uploadPicture").set_input_files("test_data/test_fileUpload.txt")
    #assert page.locator("#uploadPicture").input_value().endswith("test_fileUpload.txt")

    # Submit form
    submit_button = page.get_by_role("button", name="Submit")
    submit_button.scroll_into_view_if_needed()
    submit_button.click()

    # Validate success modal and submitted data
    # The modal title is a <div>, not a heading, so target it by its text
    modal_title = page.get_by_text("Thanks for submitting the form").text_content()
    expected_title = "Thanks for submitting the form"
    assert expected_title in modal_title

    table = page.get_by_role("table")
    table_text = table.text_content()
    full_name = f"{first_name} {last_name}"

    assert full_name in table_text
    assert email in table_text