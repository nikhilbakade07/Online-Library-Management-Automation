import random
import string
from playwright.sync_api import Page, expect

class LibraryPage:
    def __init__(self, page: Page):
        self.page = page
        # Locators
        self.reg_link = page.locator("#signin2")
        self.login_link = page.locator("#login2")
        self.username_field = page.locator("#loginusername")
        self.password_field = page.locator("#loginpassword")
        self.reg_user_field = page.locator("#sign-username")
        self.reg_pass_field = page.locator("#sign-password")
        self.book_item = page.get_by_role("link", name="Samsung galaxy s6")
        self.add_to_cart_btn = page.get_by_role("link", name="Add to cart")
        self.cart_link = page.locator("#cartur")

    def register_user(self):
        user = "user_" + "".join(random.choices(string.ascii_letters, k=5))
        self.reg_link.click()
        self.reg_user_field.fill(user)
        self.reg_pass_field.fill("testpass123")
        self.page.get_by_role("button", name="Sign up").click()
        return user

    def login(self, user, pw):
        self.login_link.click()
        self.username_field.fill(user)
        self.password_field.fill(pw)
        self.page.get_by_role("button", name="Log in").click()

    def search_and_borrow(self):
        self.book_item.click()
        self.page.on("dialog", lambda dialog: dialog.accept()) # Handle Alert
        self.add_to_cart_btn.click()

    def return_book(self):
        self.cart_link.click()
        self.page.get_by_role("link", name="Delete").first.click()
