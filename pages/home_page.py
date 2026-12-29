from collections.abc import Callable

from playwright.sync_api import Response

from pages.base_page import BasePage
from support.endpoints import ALL_PRODUCTS, CATEGORY_PRODUCTS, HOME_PAGE, PAGED_PRODUCTS
from utils.locator_reader import get_locators
from utils.test_data_reader import Product

LOCATORS = get_locators("home")
LIST_MATCHES = """([selector, names]) => {
    const shown = [...document.querySelectorAll(selector)].map(name => name.textContent.trim());
    return shown.length === names.length && shown.every((name, i) => name === names[i]);
}"""


class HomePage(BasePage):
    def open(self):
        self._load_products(ALL_PRODUCTS, lambda: self._go_to(HOME_PAGE))

    def reload_home(self):
        self._load_products(ALL_PRODUCTS, self.reload)

    # Product list

    def choose_category(self, name: str):
        link = self.page.locator(LOCATORS.category_links).get_by_text(name, exact=True)
        self._load_products(CATEGORY_PRODUCTS, link.click)

    def show_all_categories(self):
        heading = self.page.locator(LOCATORS.categories_heading)
        self._load_products(ALL_PRODUCTS, heading.click)

    def go_to_next_page(self):
        self._load_products(PAGED_PRODUCTS, self.next_button().click)

    def go_to_previous_page(self):
        self._load_products(PAGED_PRODUCTS, self.previous_button().click)

    def use_paging_options(self):
        """Choose every paging option that is offered. Return the names each one lists."""
        listed: dict[str, list[str]] = {}
        for option, button in (("Next", self.next_button()), ("Previous", self.previous_button())):
            if button.is_visible() and button.is_enabled():
                self._load_products(PAGED_PRODUCTS, button.click)
                listed[option] = self.get_product_names()
        return listed

    def open_product(self, name: str):
        """Open a product from the list, using the next page if it is not on the first."""
        link = self.page.locator(LOCATORS.product_names).get_by_text(name, exact=True)
        if link.count() == 0:
            self.go_to_next_page()
        link.click()

    def categories_heading(self):
        return self.page.locator(LOCATORS.categories_heading)

    def category_links(self):
        return self.page.locator(LOCATORS.category_links)

    def product_cards(self):
        return self.page.locator(LOCATORS.product_cards)

    def next_button(self):
        return self.page.locator(LOCATORS.next_button)

    def previous_button(self):
        return self.page.locator(LOCATORS.previous_button)

    def get_product_names(self):
        return self._texts(LOCATORS.product_names)

    def get_products(self):
        names, prices = self.get_product_names(), self._texts(LOCATORS.product_prices)
        return [Product(name, price) for name, price in zip(names, prices, strict=True)]

    def get_product_descriptions(self):
        return self._texts(LOCATORS.product_descriptions)

    def all_product_images_load(self):
        return self._all_loaded(self.page.locator(LOCATORS.product_images))

    # Banner

    def banner_indicators(self):
        return self.page.locator(LOCATORS.banner_indicators)

    def get_current_slide(self):
        """Hold the banner still with the pointer, and return the image of the slide."""
        self.page.hover(LOCATORS.banner)
        return self._settled_slide()

    def get_moving_slide(self):
        """Return the image of the slide without touching the banner."""
        return self._settled_slide()

    def open_slide(self, number: int):
        self.get_current_slide()
        self.banner_indicators().nth(number - 1).click()

    def view_every_slide(self):
        """Open each slide. Return its image, and whether that image loads."""
        slides: dict[str, bool] = {}
        for number in range(1, self.banner_indicators().count() + 1):
            self.open_slide(number)
            self.page.wait_for_function(
                "([selector, index]) =>"
                " document.querySelectorAll(selector)[index].classList.contains('active')",
                arg=[LOCATORS.banner_indicators, number - 1],
            )
            slides[self._settled_slide()] = self._all_loaded(self.active_slide_image())
        return slides

    def go_to_next_slide(self):
        self.get_current_slide()
        self.page.click(LOCATORS.next_arrow)

    def go_to_previous_slide(self):
        self.get_current_slide()
        self.page.click(LOCATORS.previous_arrow)

    def active_slide_image(self):
        return self.page.locator(LOCATORS.active_slide_image)

    # Helpers

    def _go_to(self, path: str):
        self.page.goto(path, wait_until="domcontentloaded")

    def _texts(self, selector: str):
        return [text.strip() for text in self.page.locator(selector).all_inner_texts()]

    def _settled_slide(self):
        self.page.wait_for_function(
            "selector => !document.querySelector(selector)", arg=LOCATORS.moving_slides
        )
        return self.active_slide_image().get_attribute("src") or ""

    def _load_products(self, service: str, action: Callable[[], None]):
        """Do an action, then wait until the list shows what the service returned."""
        with self.page.expect_response(service) as response:
            action()
        names = self._names_in(response.value)
        self.page.wait_for_function(LIST_MATCHES, arg=[LOCATORS.product_names, names])

    @staticmethod
    def _names_in(response: Response):
        return [str(item["title"]).strip() for item in response.json()["Items"]]
