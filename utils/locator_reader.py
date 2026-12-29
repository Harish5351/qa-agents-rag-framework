"""The only file that imports from locators/."""

from typing import Final

from locators.about_locators import AboutLocators
from locators.cart_locators import CartLocators
from locators.contact_locators import ContactLocators
from locators.home_locators import HomeLocators
from locators.login_locators import LoginLocators
from locators.menu_locators import MenuLocators
from locators.order_locators import OrderLocators
from locators.product_locators import ProductLocators
from locators.signup_locators import SignupLocators

PAGES: Final = {
    "about": AboutLocators,
    "cart": CartLocators,
    "contact": ContactLocators,
    "home": HomeLocators,
    "login": LoginLocators,
    "menu": MenuLocators,
    "order": OrderLocators,
    "product": ProductLocators,
    "signup": SignupLocators,
}


def get_locators(page_name: str):
    """Return the locators of a page. An unknown page name is an error."""
    if page_name not in PAGES:
        raise KeyError(f"No locators for page '{page_name}'. Known pages: {', '.join(PAGES)}.")
    return PAGES[page_name]
