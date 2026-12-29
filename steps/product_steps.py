import re

from behave import then, when
from playwright.sync_api import expect

from support.world import StepContext


@when("the visitor opens a product")
def open_product(context: StepContext):
    world = context.world
    world.home.open_product(world.scenario_context.scenario_data.text("product"))


@when("the visitor opens every listed product")
def open_every_product(context: StepContext):
    world = context.world
    names = world.home.get_product_names()
    world.home.go_to_next_page()
    for name in names + world.home.get_product_names():
        world.home.open()
        world.home.open_product(name)
        world.scenario_context.opened_products.append(world.product.get_product())
        if not world.product.is_complete():
            world.scenario_context.incomplete_products.append(name)


@when("the visitor opens a product that does not exist")
def open_unknown_product(context: StepContext):
    world = context.world
    world.product.open(world.scenario_context.scenario_data.text("unknown_product_id"))


@when("the visitor adds the product to the cart if that is offered")
def add_if_offered(context: StepContext):
    world = context.world
    if world.product.add_to_cart_button().is_visible():
        world.scenario_context.alerts = [world.product.add_to_cart()]


@then("the product page shows the expected details")
def product_details(context: StepContext):
    data, product = context.world.scenario_context.scenario_data, context.world.product
    expect(product.name()).to_have_text(data.text("product"))
    expect(product.price()).to_have_text(data.text("expected_price"))
    expect(product.description()).not_to_be_empty()
    assert product.image_loads(), "The product image does not load."


@then("the product can be added to the cart")
def can_be_added(context: StepContext):
    expect(context.world.product.add_to_cart_button()).to_be_visible()


@then("every product page shows the correct name and price")
def every_page_is_correct(context: StepContext):
    scenario = context.world.scenario_context
    expected, shown = scenario.scenario_data.products("expected_products"), scenario.opened_products
    assert sorted(shown, key=repr) == sorted(expected, key=repr), (
        f"Expected {expected}, but the pages show {shown}."
    )


@then("every product page has a description and an image")
def every_page_is_complete(context: StepContext):
    incomplete = context.world.scenario_context.incomplete_products
    assert not incomplete, f"No description or image for: {incomplete}."


@then("a message says that the product was not found")
def not_found_message(context: StepContext):
    words = context.world.scenario_context.scenario_data.texts("not_found_words")
    pattern = re.compile("|".join(re.escape(word) for word in words), re.IGNORECASE)
    expect(context.world.product.page_body()).to_contain_text(pattern)


@then("no placeholder details are shown")
def no_placeholder(context: StepContext):
    placeholder = context.world.scenario_context.scenario_data.text("placeholder")
    expect(context.world.product.details()).not_to_contain_text(placeholder)


@then("the product is not reported as added")
def not_reported_as_added(context: StepContext):
    scenario = context.world.scenario_context
    added = scenario.scenario_data.text("added_alert")
    assert not scenario.last_alert.startswith(added), (
        f"Expected nothing to be added, but the alert '{scenario.last_alert}' is shown."
    )
