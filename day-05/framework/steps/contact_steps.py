from behave import then, when
from playwright.sync_api import expect

from support.world import StepContext


@when("the visitor opens the contact form")
def open_contact_form(context: StepContext):
    context.world.contact.open_form()


@when("the visitor sends the contact form")
def send_contact_form(context: StepContext):
    world = context.world
    world.contact.fill_form(world.scenario_context.scenario_data.fields("contact"))
    world.scenario_context.alerts = [world.contact.send()]


@when("the visitor enters the contact details and closes the form")
def close_contact_form(context: StepContext):
    world = context.world
    world.contact.fill_form(world.scenario_context.scenario_data.fields("contact"))
    world.scenario_context.alerts = world.contact.close_form()


@when("the visitor plays the company video")
def play_company_video(context: StepContext):
    context.world.about.open()
    context.world.about.play_video()


@when("the visitor closes About us")
def close_about_us(context: StepContext):
    context.world.about.close()


@then("the contact form asks for all details")
def contact_form_asks_for_details(context: StepContext):
    for name in context.world.scenario_context.scenario_data.texts("expected_fields"):
        expect(context.world.contact.field(name)).to_be_visible()


@then("the message is not accepted")
def message_is_not_accepted(context: StepContext):
    scenario = context.world.scenario_context
    accepted = scenario.scenario_data.text("accepted_alert")
    assert scenario.last_alert != accepted, (
        f"Expected an error message, but the form was accepted with '{accepted}'."
    )


@then("the video plays")
def video_plays(context: StepContext):
    seconds = context.world.scenario_context.scenario_data.number("seconds_to_play")
    context.world.about.wait_until_played(seconds)
    expect(context.world.about.video()).to_have_js_property("paused", False)


@then("the video stops")
def video_stops(context: StepContext):
    expect(context.world.about.window()).to_be_hidden()
    expect(context.world.about.video()).to_have_js_property("paused", True)
