"""Before / After hooks. Behave loads this file by itself.

Every scenario starts with a clean browser.
"""

import re

import allure
from allure_behave.formatter import AllureFormatter
from behave.contrib.scenario_autoretry import patch_scenario_with_autoretry
from behave.formatter.base import StreamOpener
from playwright.sync_api import Error, sync_playwright

from support.config import REPORTS_DIR, load_config
from support.report import new_allure_results, open_allure_report
from support.scenario_context import ScenarioContext
from support.world import World
from utils.logger import get_logger
from utils.test_data_reader import get_scenario_data

LOGGER = get_logger(__name__)


def before_all(context):
    context.config_values = load_config()
    context.playwright = sync_playwright().start()
    context.allure_results = _record_allure(context) if context.config_values.open_report else None


def before_feature(context, feature):
    attempts = context.config_values.retry_count + 1
    if attempts > 1:
        for scenario in feature.walk_scenarios():
            patch_scenario_with_autoretry(scenario, max_attempts=attempts)


def before_scenario(context, scenario):
    context.world = None
    module = re.split(r"[\\/]", scenario.feature.filename)[-1].removesuffix(".feature")
    # Behave adds " -- @1.2 " to the title of every Examples row.
    title = scenario.name.split(" -- @")[0].strip()
    scenario_context = ScenarioContext(title, get_scenario_data(module, title))
    context.world = World(context.playwright, context.config_values, scenario_context)


def after_step(context, step):
    if step.status.name in ("failed", "error") and context.world:
        # Behave's JSON only explains failed assertions, not other errors.
        if step.status.name == "error":
            context.attach("text/plain", f"{step.exception}".encode())
        _attach_evidence(context, context.world)


def after_scenario(context, scenario):
    if context.world:
        context.world.close()


def after_all(context):
    context.playwright.stop()
    if context.allure_results and context.allure_results.exists():
        open_allure_report(context.allure_results)


def _record_allure(context):
    """Save Allure results without a command line option, for runs from VS Code."""
    results = new_allure_results()
    context.config.userdata["AllureFormatter.hide_excluded"] = "true"  # only selected scenarios
    formatter = AllureFormatter(StreamOpener(str(results)), context.config)
    context._runner.formatters.append(formatter)
    return results


def _attach_evidence(context, world):
    scenario = world.scenario_context
    alert = scenario.last_alert or "none"
    details = f"Page: {world.page.url}\nLast alert: {alert}"
    context.attach("text/plain", details.encode())
    allure.attach(details, "Page and last alert", allure.attachment_type.TEXT)
    try:
        image = world.page.screenshot()
    except Error as error:  # the browser may be gone: keep the original failure
        LOGGER.warning("No screenshot for '%s': %s", scenario.scenario_name, error)
        return
    context.attach("image/png", image)
    allure.attach(image, "Screenshot", allure.attachment_type.PNG)
    folder = REPORTS_DIR / "screenshots"
    folder.mkdir(parents=True, exist_ok=True)
    name = re.sub(r"[^a-z0-9]+", "-", scenario.scenario_name.lower()).strip("-")
    (folder / f"{name}.png").write_bytes(image)
