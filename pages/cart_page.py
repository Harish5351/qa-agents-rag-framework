from collections.abc import Callable

from pages.base_page import BasePage
from support.endpoints import CART_PRODUCTS
from utils.locator_reader import get_locators
from utils.test_data_reader import Product

LOCATORS = get_locators("cart")
MENU = get_locators("menu")
ROW_COUNT_IS = "([selector, count]) => document.querySelectorAll(selector).length === count"


class CartPage(BasePage):
    def open(self):
        """Open the cart from another page. On the cart page itself the link does nothing."""
        self._load_rows(lambda: self.page.click(MENU.cart_link))

    def reload_cart(self):
        self._load_rows(self.reload)

    def remove(self, product_name: str):
        """Delete the first row with this product."""
        row = self.rows().filter(has_text=product_name).first
        self._load_rows(row.locator(LOCATORS.delete_link).click)

    def rows(self):
        return self.page.locator(LOCATORS.rows)

    def total(self):
        return self.page.locator(LOCATORS.total)

    def get_products(self):
        return [
            Product(
                row.locator(LOCATORS.name_cell).inner_text().strip(),
                row.locator(LOCATORS.price_cell).inner_text().strip(),
            )
            for row in self.rows().all()
        ]

    def all_product_images_load(self):
        return self._all_loaded(self.page.locator(LOCATORS.row_images))

    def _load_rows(self, action: Callable[[], None]):
        """Do an action, then wait for one row per product that the service returned.

        Without this wait, a cart that is still loading would look empty.
        """
        with self.page.expect_response(CART_PRODUCTS) as response:
            action()
        count = len(response.value.json()["Items"])
        self.page.wait_for_function(ROW_COUNT_IS, arg=[LOCATORS.rows, count])
