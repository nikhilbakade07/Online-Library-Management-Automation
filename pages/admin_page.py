from playwright.sync_api import Page

class AdminPage:
    def __init__(self, page: Page):
        self.page = page
        self.table_rows = page.locator("//table[@id='books-table']//tr")

    def add_book(self, title, author):
        self.page.fill("#book-title", title)
        self.page.fill("#book-author", author)
        self.page.click("#submit-book")

    def delete_book(self, title):
        self.page.locator(f"tr:has-text('{title}')").get_by_role("button", name="Delete").click()
