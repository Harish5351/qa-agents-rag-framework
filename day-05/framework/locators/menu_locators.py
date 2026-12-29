from typing import Final


class MenuLocators:
    home_link: Final = "#navbarExample .nav-link[href='index.html']"
    contact_link: Final = "#navbarExample [data-target='#exampleModal']"
    about_link: Final = "#navbarExample [data-target='#videoModal']"
    # On the cart page this link has no id and no address, so only the text is stable.
    cart_link: Final = "#navbarExample .nav-link:text-is('Cart')"
    login_link: Final = "#login2"
    logout_link: Final = "#logout2"
    signup_link: Final = "#signin2"
    welcome_text: Final = "#nameofuser"
    form_overlay: Final = ".modal-backdrop"
