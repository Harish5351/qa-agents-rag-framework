from pages.base_page import BasePage
from utils.locator_reader import get_locators

LOCATORS = get_locators("signup")
MENU = get_locators("menu")


class SignupPage(BasePage):
    def fill_form(self, username: str, password: str):
        self._open_form(MENU.signup_link, LOCATORS.form)
        self.page.fill(LOCATORS.username_input, username)
        self.page.fill(LOCATORS.password_input, password)

    def sign_up(self, username: str, password: str):
        """Submit the form and return the text of the alert."""
        self.fill_form(username, password)
        return self._click_and_read_alert(LOCATORS.submit_button)

    def close_form(self):
        return self._close_form(LOCATORS.close_button, LOCATORS.form)
