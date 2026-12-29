from playwright.sync_api import TimeoutError

from pages.base_page import BasePage
from support.endpoints import EMPTY_CART, HOME_PAGE
from utils.locator_reader import get_locators

LOCATORS = get_locators("order")
CART = get_locators("cart")
ORDER_FIELDS = {
    "name": LOCATORS.name_input,
    "country": LOCATORS.country_input,
    "city": LOCATORS.city_input,
    "credit card": LOCATORS.card_input,
    "month": LOCATORS.month_input,
    "year": LOCATORS.year_input,
}


class OrderPage(BasePage):
    """The order form and the purchase confirmation."""

    def open_form(self):
        self._open_form(CART.place_order_button, LOCATORS.form)

    def field(self, name: str):
        if name not in ORDER_FIELDS:
            raise KeyError(f"The order form has no field '{name}'.")
        return self.page.locator(ORDER_FIELDS[name])

    def fill_form(self, details: dict[str, str]):
        """Fill in the given fields and leave the others empty."""
        for name, value in details.items():
            self.field(name).fill(value)

    def place_order(self):
        """Submit an order that is expected to be accepted."""
        with self.page.expect_response(EMPTY_CART):
            self.page.click(LOCATORS.submit_button)
        self.confirmation().wait_for()

    def try_to_place_order(self):
        """Submit an order that should be refused. Return the message, if there is one."""
        alerts = self._collect_alerts(lambda: self.page.click(LOCATORS.submit_button))
        if not alerts and not self.confirmation().is_visible():
            alerts = self._wait_for_late_alert()
        return alerts[0] if alerts else self.page.locator(LOCATORS.form_message).inner_text()

    def accept_confirmation(self):
        self.page.click(LOCATORS.confirmation_ok_button)
        self.page.wait_for_url(f"**/{HOME_PAGE}", wait_until="domcontentloaded")

    def close_form(self):
        return self._close_form(LOCATORS.close_button, LOCATORS.form)

    def total(self):
        return self.page.locator(LOCATORS.total)

    def confirmation(self):
        return self.page.locator(LOCATORS.confirmation)

    def confirmation_title(self):
        return self.page.locator(LOCATORS.confirmation_title)

    def get_confirmation_details(self):
        """Return the lines of the confirmation, such as {"Amount": "360 USD"}."""
        text = self.page.locator(LOCATORS.confirmation_details).inner_text()
        lines = (line.partition(":") for line in text.splitlines() if ":" in line)
        return {label.strip(): value.strip() for label, _, value in lines}

    def _wait_for_late_alert(self):
        self.page.once("dialog", lambda dialog: dialog.accept())
        try:
            return [str(self.page.wait_for_event("dialog").message)]
        except TimeoutError:  # no alert at all: the step reports the missing message
            return []
