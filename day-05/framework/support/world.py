"""The World: browser, page objects and scenario context of one scenario."""

from typing import Protocol

from playwright.sync_api import Playwright, expect

from pages.about_page import AboutPage
from pages.cart_page import CartPage
from pages.contact_page import ContactPage
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.menu_page import MenuPage
from pages.order_page import OrderPage
from pages.product_page import ProductPage
from pages.signup_page import SignupPage
from support.config import Config
from support.scenario_context import ScenarioContext


class World:
    def __init__(self, playwright: Playwright, config: Config, scenario_context: ScenarioContext):
        self.config = config
        self.scenario_context = scenario_context
        launchers = {
            "chromium": playwright.chromium,
            "firefox": playwright.firefox,
            "webkit": playwright.webkit,
        }
        expect.set_options(timeout=config.timeout)
        self.browser = launchers[config.browser].launch(headless=config.headless)
        self.browser_context = self.browser.new_context(
            base_url=config.base_url,
            viewport={"width": config.viewport_width, "height": config.viewport_height},
        )
        self.browser_context.set_default_timeout(config.timeout)
        self.page = self.browser_context.new_page()

        self.home = HomePage(self.page)
        self.menu = MenuPage(self.page)
        self.signup = SignupPage(self.page)
        self.login = LoginPage(self.page)
        self.product = ProductPage(self.page)
        self.cart = CartPage(self.page)
        self.order = OrderPage(self.page)
        self.contact = ContactPage(self.page)
        self.about = AboutPage(self.page)

    def close(self):
        self.browser_context.close()
        self.browser.close()


class StepContext(Protocol):
    """The part of Behave's context that steps may use."""

    world: World
