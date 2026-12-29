from typing import Final


class HomeLocators:
    categories_heading: Final = "#cat"
    category_links: Final = "#itemc"
    product_cards: Final = "#tbodyid .card"
    product_names: Final = "#tbodyid .card-title a"
    product_prices: Final = "#tbodyid .card h5"
    product_descriptions: Final = "#tbodyid .card-text"
    product_images: Final = "#tbodyid .card-img-top"
    next_button: Final = "#next2"
    previous_button: Final = "#prev2"
    banner: Final = "#carouselExampleIndicators"
    banner_indicators: Final = "#carouselExampleIndicators .carousel-indicators li"
    active_slide_image: Final = "#carouselExampleIndicators .carousel-item.active img"
    moving_slides: Final = ".carousel-item-left, .carousel-item-right"
    next_arrow: Final = "#carouselExampleIndicators .carousel-control-next"
    previous_arrow: Final = "#carouselExampleIndicators .carousel-control-prev"
