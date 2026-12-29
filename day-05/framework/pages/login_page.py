from pages.base_page import BasePage
from utils.locator_reader import get_locators

LOCATORS = get_locators("login")
MENU = get_locators("menu")


class LoginPage(BasePage):
    def fill_form(self, username: str, password: str):
        self._open_form(MENU.login_link, LOCATORS.form)
        self.page.fill(LOCATORS.username_input, username)
        self.page.fill(LOCATORS.password_input, password)

    def log_in(self, username: str, password: str):
        """Log in with details that are expected to work."""
        self.fill_form(username, password)
        self.page.click(LOCATORS.submit_button)
        self.page.locator(MENU.welcome_text).wait_for()

    def try_to_log_in(self, username: str, password: str):
        """Log in with details that are expected to fail. Return the alert."""
        self.fill_form(username, password)
        return self._click_and_read_alert(LOCATORS.submit_button)

    def close_form(self):
        return self._close_form(LOCATORS.close_button, LOCATORS.form)
