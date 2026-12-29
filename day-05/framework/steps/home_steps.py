from behave import then, when
from playwright.sync_api import expect

from support.world import StepContext


@when("the visitor chooses a category")
def choose_category(context: StepContext):
    world = context.world
    world.home.choose_category(world.scenario_context.scenario_data.text("category"))


@when('the visitor chooses "{category}" and then every paging option')
def page_through_category(context: StepContext, category: str):
    home, listed = context.world.home, context.world.scenario_context.listed_products
    home.choose_category(category)
    listed["the category"] = home.get_product_names()
    listed.update(home.use_paging_options())


@when("the visitor chooses the categories heading")
def choose_categories_heading(context: StepContext):
    context.world.home.show_all_categories()


@when("the visitor goes to the next page of products")
def next_page(context: StepContext):
    context.world.home.go_to_next_page()


@when("the visitor goes to the previous page of products")
def previous_page(context: StepContext):
    context.world.home.go_to_previous_page()


@when("the visitor uses the previous page option if it is offered")
def previous_page_if_offered(context: StepContext):
    button = context.world.home.previous_button()
    if button.is_visible() and button.is_enabled():
        context.world.home.go_to_previous_page()


@when("the visitor watches the banner")
def watch_banner(context: StepContext):
    world = context.world
    world.scenario_context.noted_slide = world.home.get_moving_slide()


@when("the visitor chooses the next arrow of the banner")
def next_slide(context: StepContext):
    world = context.world
    world.scenario_context.noted_slide = world.home.get_current_slide()
    world.home.go_to_next_slide()


@when("the visitor chooses the previous arrow of the banner")
def previous_slide(context: StepContext):
    context.world.home.go_to_previous_slide()


@when("the visitor chooses banner indicator {number:d}")
def choose_indicator(context: StepContext, number: int):
    context.world.home.open_slide(number)


@when("the {_user} goes to the {page_name} page")
def go_to_page(context: StepContext, _user: str, page_name: str):
    world = context.world
    match page_name:
        case "home":
            world.home.open()
        case "product":
            world.home.open_product(world.scenario_context.scenario_data.text("product"))
        case "cart":
            world.cart.open()
        case _:
            raise ValueError(f"Unknown page '{page_name}'.")


@then("the categories are shown in the expected order")
def categories_in_order(context: StepContext):
    data = context.world.scenario_context.scenario_data
    expect(context.world.home.categories_heading()).to_have_text(data.text("expected_heading"))
    expect(context.world.home.category_links()).to_have_text(data.texts("expected_categories"))


@then("the list shows the expected products and prices")
def list_shows_products(context: StepContext):
    expected = context.world.scenario_context.scenario_data.products("expected_products")
    shown = context.world.home.get_products()
    assert sorted(shown, key=repr) == sorted(expected, key=repr), (
        f"Expected {expected}, but the list shows {shown}."
    )


@then("every listed product has a description and an image")
def products_are_complete(context: StepContext):
    home = context.world.home
    assert all(home.get_product_descriptions()), "A product has no description."
    assert home.all_product_images_load(), "A product image does not load."


@then("only the expected products are listed")
def only_expected_products(context: StepContext):
    expected = context.world.scenario_context.scenario_data.texts("expected_names")
    shown = context.world.home.get_product_names()
    assert sorted(shown) == sorted(expected), f"Expected {expected}, but got {shown}."


@then('only "{category}" products were listed')
def only_category_products(context: StepContext, category: str):
    scenario = context.world.scenario_context
    allowed = set(scenario.scenario_data.texts(category))
    for option, names in scenario.listed_products.items():
        others = [name for name in names if name not in allowed]
        assert not others, f"After choosing {option}, other products are listed: {others}."


@then("the next page is offered")
def next_page_is_offered(context: StepContext):
    expect(context.world.home.next_button()).to_be_visible()


@then("the next page is not offered")
def next_page_is_not_offered(context: StepContext):
    expect(context.world.home.next_button()).to_be_hidden()


@then("the banner has the expected slides and every image loads")
def banner_has_expected_slides(context: StepContext):
    expected = context.world.scenario_context.scenario_data.texts("slides")
    expect(context.world.home.banner_indicators()).to_have_count(len(expected))
    slides = context.world.home.view_every_slide()
    assert list(slides) == expected, f"Expected {expected}, but got {list(slides)}."
    assert all(slides.values()), f"A banner image does not load: {slides}."


@then("the banner moves to another slide by itself")
def banner_moves(context: StepContext):
    scenario = context.world.scenario_context
    expect(context.world.home.active_slide_image()).not_to_have_attribute(
        "src", scenario.noted_slide, timeout=scenario.scenario_data.number("wait_seconds") * 1000
    )


@then("the following slide is shown")
def following_slide(context: StepContext):
    scenario = context.world.scenario_context
    slides = scenario.scenario_data.texts("slides")
    following = slides[(slides.index(scenario.noted_slide) + 1) % len(slides)]
    expect(context.world.home.active_slide_image()).to_have_attribute("src", following)


@then("the first noted slide is shown again")
def noted_slide_again(context: StepContext):
    noted = context.world.scenario_context.noted_slide
    expect(context.world.home.active_slide_image()).to_have_attribute("src", noted)


@then("banner slide {number:d} is shown")
def slide_is_shown(context: StepContext, number: int):
    slide = context.world.scenario_context.scenario_data.texts("slides")[number - 1]
    expect(context.world.home.active_slide_image()).to_have_attribute("src", slide)


@then("the main menu offers only the expected items")
def menu_offers_expected_items(context: StepContext):
    data = context.world.scenario_context.scenario_data
    for name in data.texts("offered_items"):
        expect(context.world.menu.item(name)).to_be_visible()
    for name in data.texts("other_items"):
        expect(context.world.menu.item(name)).to_be_hidden()
