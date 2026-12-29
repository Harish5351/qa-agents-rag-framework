from datetime import date

from behave import then, when
from playwright.sync_api import expect

from support.world import StepContext


@when("the shopper starts an order")
def start_order(context: StepContext):
    context.world.order.open_form()


@when("the shopper places the order")
def place_order(context: StepContext):
    world = context.world
    world.order.fill_form(world.scenario_context.scenario_data.fields("order"))
    world.order.place_order()


@when("the shopper tries to place the order")
def try_to_place_order(context: StepContext):
    world = context.world
    world.order.fill_form(world.scenario_context.scenario_data.fields("order"))
    world.scenario_context.alerts = [world.order.try_to_place_order()]


@when("the shopper enters the order details and closes the form")
def close_order_form_with_details(context: StepContext):
    world = context.world
    world.order.fill_form(world.scenario_context.scenario_data.fields("order"))
    world.scenario_context.alerts = world.order.close_form()


@when("the shopper closes the order form and reloads the cart")
def return_to_cart(context: StepContext):
    context.world.order.close_form()
    context.world.cart.reload_cart()


@when("the shopper accepts the confirmation")
def accept_confirmation(context: StepContext):
    context.world.order.accept_confirmation()


@then("the order form shows the cart total")
def order_form_shows_total(context: StepContext):
    expected = context.world.scenario_context.scenario_data.text("expected_form_total")
    expect(context.world.order.total()).to_have_text(expected)


@then("the order form asks for all details")
def order_form_asks_for_details(context: StepContext):
    for name in context.world.scenario_context.scenario_data.texts("expected_fields"):
        expect(context.world.order.field(name)).to_be_visible()


@then("the purchase is confirmed")
def purchase_is_confirmed(context: StepContext):
    expected = context.world.scenario_context.scenario_data.text("expected_confirmation")
    expect(context.world.order.confirmation_title()).to_have_text(expected)


@then("the confirmation matches the order")
def confirmation_matches_order(context: StepContext):
    data = context.world.scenario_context.scenario_data
    order, shown = data.fields("order"), context.world.order.get_confirmation_details()
    assert shown.get("Id"), f"Expected an order ID, but the confirmation shows {shown}."
    expected = (data.text("expected_amount"), order["credit card"], order["name"])
    actual = (shown.get("Amount"), shown.get("Card Number"), shown.get("Name"))
    assert actual == expected, f"Expected {expected}, but the confirmation shows {actual}."


@then("the confirmation shows today's date")
def confirmation_shows_today(context: StepContext):
    today = date.today()
    expected = f"{today.day}/{today.month}/{today.year}"
    shown = context.world.order.get_confirmation_details().get("Date")
    assert shown == expected, f"Expected the date {expected}, but it shows {shown}."


@then("no purchase confirmation is shown")
def no_confirmation(context: StepContext):
    expect(context.world.order.confirmation()).to_be_hidden()


@then("a message is shown and the order is refused")
def order_is_refused(context: StepContext):
    message = context.world.scenario_context.last_alert
    confirmed = context.world.order.confirmation().is_visible()
    assert message and not confirmed, (
        f"Expected a refusal message. Message: '{message}'. Purchase confirmed: {confirmed}."
    )


@then("the message names the problem")
def message_names_problem(context: StepContext):
    scenario = context.world.scenario_context
    words = scenario.scenario_data.texts("problem_words")
    assert any(word in scenario.last_alert.lower() for word in words), (
        f"Expected a message about {words}, but got '{scenario.last_alert}'."
    )
