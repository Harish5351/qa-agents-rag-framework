from pages.base_page import BasePage
from support.endpoints import HOME_PAGE
from utils.locator_reader import get_locators

LOCATORS = get_locators("menu")
MENU_ITEMS = {
    "Home": LOCATORS.home_link,
    "Contact": LOCATORS.contact_link,
    "About us": LOCATORS.about_link,
    "Cart": LOCATORS.cart_link,
    "Log in": LOCATORS.login_link,
    "Log out": LOCATORS.logout_link,
    "Sign up": LOCATORS.signup_link,
}


class MenuPage(BasePage):
    """The main menu, which is on every page."""

    def item(self, name: str):
        if name not in MENU_ITEMS:
            raise KeyError(f"The main menu has no item '{name}'.")
        return self.page.locator(MENU_ITEMS[name])

    def welcome_text(self):
        return self.page.locator(LOCATORS.welcome_text)

    def log_out(self):
        self.page.click(LOCATORS.logout_link)
        self.page.wait_for_url(f"**/{HOME_PAGE}", wait_until="domcontentloaded")
        self.page.locator(LOCATORS.login_link).wait_for()
