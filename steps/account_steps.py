from behave import given, then, when
from playwright.sync_api import expect

from support.world import StepContext
from utils.credentials import build_credentials


@given("the visitor is on the home page")
def visitor_on_home_page(context: StepContext):
    context.world.home.open()


@given("a customer account exists")
def customer_account_exists(context: StepContext):
    world = context.world
    world.home.open()
    new = build_credentials(world, "new details")
    world.signup.sign_up(new.username, new.password)


@given("a customer is logged in")
def customer_is_logged_in(context: StepContext):
    customer_account_exists(context)
    log_in(context, "the correct details")


@when("the visitor signs up with {details}")
def sign_up(context: StepContext, details: str):
    world = context.world
    new = build_credentials(world, details)
    world.scenario_context.alerts = [world.signup.sign_up(new.username, new.password)]


@when("the visitor enters {details} in the sign up form and closes it")
def close_sign_up_form(context: StepContext, details: str):
    world = context.world
    new = build_credentials(world, details)
    world.signup.fill_form(new.username, new.password)
    world.scenario_context.alerts = world.signup.close_form()


@when("the visitor closes the sign up form")
def close_open_sign_up_form(context: StepContext):
    context.world.signup.close_form()


@when("the customer logs in with {details}")
def log_in(context: StepContext, details: str):
    known = build_credentials(context.world, details)
    context.world.login.log_in(known.username, known.password)


@when("the visitor tries to log in with {details}")
def try_to_log_in(context: StepContext, details: str):
    world = context.world
    entered = build_credentials(world, details)
    alert = world.login.try_to_log_in(entered.username, entered.password)
    world.scenario_context.alerts = [alert]


@when("the customer enters {details} in the log in form and closes it")
def close_log_in_form(context: StepContext, details: str):
    world = context.world
    known = build_credentials(world, details)
    world.login.fill_form(known.username, known.password)
    world.scenario_context.alerts = world.login.close_form()


@when("the customer logs out")
def log_out(context: StepContext):
    context.world.menu.log_out()


@when("the home page is reloaded")
def reload_home_page(context: StepContext):
    context.world.home.reload_home()


@then("the expected alert is shown")
def expected_alert_is_shown(context: StepContext):
    scenario = context.world.scenario_context
    expected = scenario.scenario_data.text("expected_alert")
    assert scenario.last_alert == expected, (
        f"Expected the alert '{expected}', but got '{scenario.last_alert}'."
    )


@then("an error alert is shown")
def error_alert_is_shown(context: StepContext):
    assert context.world.scenario_context.last_alert, "Expected an error alert, but got none."


@then("no alert is shown")
def no_alert_is_shown(context: StepContext):
    alerts = context.world.scenario_context.alerts
    assert not alerts, f"Expected no alert, but got {alerts}."


@then("the customer is logged in")
def customer_is_shown_as_logged_in(context: StepContext):
    scenario = context.world.scenario_context
    welcome = scenario.scenario_data.text("expected_welcome")
    expect(context.world.menu.welcome_text()).to_have_text(f"{welcome} {scenario.username}")


@then("the visitor is not logged in")
def visitor_is_not_logged_in(context: StepContext):
    menu = context.world.menu
    expect(menu.item("Log in")).to_be_visible()
    expect(menu.item("Sign up")).to_be_visible()
    expect(menu.welcome_text()).to_be_hidden()


@then("the home page is shown")
def home_page_is_shown(context: StepContext):
    expect(context.world.home.categories_heading()).to_be_visible()
    expect(context.world.home.product_cards().first).to_be_visible()
