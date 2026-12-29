from typing import Final


class CartLocators:
    rows: Final = "#tbodyid tr"
    row_images: Final = "#tbodyid tr img"
    name_cell: Final = "td:nth-child(2)"
    price_cell: Final = "td:nth-child(3)"
    delete_link: Final = "td:nth-child(4) a"
    total: Final = "#totalp"
    place_order_button: Final = "[data-target='#orderModal']"
