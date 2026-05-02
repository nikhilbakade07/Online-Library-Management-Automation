import pytest
import json
from playwright.sync_api import expect
from pages.library_pages import LibraryPage


@pytest.fixture(scope="function")
def config():
    with open("data/config.json") as f:
        return json.load(f)


def test_full_library_automation(page, config):
    lib = LibraryPage(page)

    # Task 1: Registration
    page.goto(config["url"])
    new_user = lib.register_user()

    # Task 2: Login
    lib.login(new_user, "testpass123")
    expect(page.locator("#nameofuser")).to_contain_text(new_user)

    # Task 3 & 4: Search & Borrow
    lib.search_and_borrow()

    # Task 5: Return Book (Remove from Cart)
    lib.return_book()
    expect(page.locator("#tbodyid")).not_to_contain_text(config["book_keyword"])


def test_admin_crud_simulation(page):
    # Task 7: Admin Management (Using a Table/Form approach)
    page.goto("https://letcode.in")  # Best demo for CRUD tables

    # Add/Verify Row
    rows = page.locator("table#shopping >> tr")
    initial_count = rows.count()

    # Edit Logic Simulation
    edit_btn = page.locator("td").get_by_text("Edit").first
    edit_btn.click()

    expect(page).to_have_url("https://letcode.in")
