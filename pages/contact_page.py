from pages.base_page import BasePage
from utils.locator_reader import get_locators

LOCATORS = get_locators("contact")
MENU = get_locators("menu")
CONTACT_FIELDS = {
    "email": LOCATORS.email_input,
    "name": LOCATORS.name_input,
    "message": LOCATORS.message_input,
}


class ContactPage(BasePage):
    def open_form(self):
        self._open_form(MENU.contact_link, LOCATORS.form)

    def field(self, name: str):
        if name not in CONTACT_FIELDS:
            raise KeyError(f"The contact form has no field '{name}'.")
        return self.page.locator(CONTACT_FIELDS[name])

    def fill_form(self, details: dict[str, str]):
        """Fill in the given fields and leave the others empty."""
        for name, value in details.items():
            self.field(name).fill(value)

    def send(self):
        """Send the form and return the text of the alert."""
        return self._click_and_read_alert(LOCATORS.submit_button)

    def close_form(self):
        return self._close_form(LOCATORS.close_button, LOCATORS.form)
