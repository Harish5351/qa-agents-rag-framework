from pages.base_page import BasePage
from support.endpoints import PRODUCT_DETAILS, PRODUCT_PAGE
from utils.locator_reader import get_locators
from utils.test_data_reader import Product

LOCATORS = get_locators("product")


class ProductPage(BasePage):
    def open(self, product_id: str):
        path = PRODUCT_PAGE.format(product_id=product_id)
        with self.page.expect_response(PRODUCT_DETAILS):
            self.page.goto(path, wait_until="domcontentloaded")
        # One more frame, so that the page has handled the response.
        self.page.evaluate("() => new Promise(done => requestAnimationFrame(() => done(null)))")

    def add_to_cart(self):
        """Add the product and return the text of the alert."""
        return self._click_and_read_alert(LOCATORS.add_to_cart_button)

    def get_product(self):
        self.name().wait_for()
        price = self.price().inner_text().partition("*")[0].strip()
        return Product(self.name().inner_text().strip(), price)

    def is_complete(self):
        """Tell whether the page has a description and an image that loads."""
        return bool(self.description().inner_text().strip()) and self.image_loads()

    def name(self):
        return self.page.locator(LOCATORS.name)

    def price(self):
        return self.page.locator(LOCATORS.price)

    def description(self):
        return self.page.locator(LOCATORS.description)

    def add_to_cart_button(self):
        return self.page.locator(LOCATORS.add_to_cart_button)

    def details(self):
        return self.page.locator(LOCATORS.details)

    def page_body(self):
        return self.page.locator(LOCATORS.page_body)

    def image_loads(self):
        image = self.page.locator(LOCATORS.image)
        image.wait_for()
        return self._all_loaded(image)
