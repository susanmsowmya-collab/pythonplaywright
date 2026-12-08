
import re
from pathlib import Path
from playwright.sync_api import Page, Playwright, sync_playwright, expect


def test_download(page: Page) -> None:
    page.goto("https://the-internet.herokuapp.com/download")

    # Catch the download event
    with page.expect_download() as download_info:
        page.get_by_role("link", name="adr-upload.txt").click()

    # Get the downloaded file
    download = download_info.value

    # Save downloaded file
    download.save_as(
        str(Path("downloads") / download.suggested_filename)
    )