"""Paths of the application, relative to BASE_URL, and its service calls.

Page objects wait for these service calls, so no fixed waits are needed.
"""

from typing import Final

HOME_PAGE: Final = "index.html"
CART_PAGE: Final = "cart.html"
PRODUCT_PAGE: Final = "prod.html?idp_={product_id}"

ALL_PRODUCTS: Final = "**/entries"
CATEGORY_PRODUCTS: Final = "**/bycat"
PAGED_PRODUCTS: Final = "**/pagination"
PRODUCT_DETAILS: Final = "**/view"
CART_PRODUCTS: Final = "**/viewcart"
EMPTY_CART: Final = "**/deletecart"
