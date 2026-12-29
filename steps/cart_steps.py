from behave import given, then, when
from playwright.sync_api import expect

from support.world import StepContext, World


def assert_cart(world: World, products_key: str, total_key: str):
    data = world.scenario_context.scenario_data
    expected = data.products(products_key)
    expect(world.cart.rows()).to_have_count(len(expected))
    shown = world.cart.get_products()
    assert sorted(shown, key=repr) == sorted(expected, key=repr), (
        f"Expected the cart to show {expected}, but it shows {shown}."
    )
    expect(world.cart.total()).to_have_text(data.text(total_key))


@given("the products are in the cart")
@when("the shopper adds the products to the cart")
def add_products(context: StepContext):
    world = context.world
    world.scenario_context.alerts = []
    for name in world.scenario_context.scenario_data.texts("products_to_add"):
        world.home.open()
        world.home.open_product(name)
        world.scenario_context.alerts.append(world.product.add_to_cart())


@when("the shopper opens the cart")
def open_cart(context: StepContext):
    context.world.cart.open()


@when("the shopper reloads the cart")
def reload_cart(context: StepContext):
    context.world.cart.reload_cart()


@when("the shopper removes a product from the cart")
def remove_product(context: StepContext):
    world = context.world
    world.cart.remove(world.scenario_context.scenario_data.text("product_to_remove"))


@then("the expected alert is shown for every product")
def expected_alert_for_every_product(context: StepContext):
    scenario = context.world.scenario_context
    data = scenario.scenario_data
    expected = [data.text("expected_alert")] * len(data.texts("products_to_add"))
    assert scenario.alerts == expected, f"Expected {expected}, but got {scenario.alerts}."


@then("the cart shows the expected products and total")
def cart_shows_expected_products(context: StepContext):
    assert_cart(context.world, "expected_products", "expected_total")


@then("the cart shows the remaining products and total")
def cart_shows_remaining_products(context: StepContext):
    assert_cart(context.world, "remaining_products", "remaining_total")


@then("every product in the cart has an image")
def cart_images_load(context: StepContext):
    assert context.world.cart.all_product_images_load(), "An image in the cart does not load."


@then("the cart is empty")
def cart_is_empty(context: StepContext):
    expect(context.world.cart.rows()).to_have_count(0)
    expect(context.world.cart.total()).to_have_text("")
