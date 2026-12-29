from collections.abc import Callable

from playwright.sync_api import Dialog, Locator, Page

from utils.locator_reader import get_locators

MENU = get_locators("menu")
IMAGE_IS_LOADED = "image => image.complete && image.naturalWidth > 0"


class BasePage:
    """Common methods of every page object."""

    def __init__(self, page: Page):
        self.page = page

    def reload(self):
        self.page.reload(wait_until="domcontentloaded")

    def _open_form(self, link: str, form: str):
        # The site ignores the click until the overlay of the previous form is gone.
        self.page.locator(MENU.form_overlay).wait_for(state="detached")
        self.page.click(link)
        self.page.locator(form).wait_for()

    def _click_and_read_alert(self, selector: str):
        """Click, wait for the browser alert, accept it and return its text."""
        self.page.once("dialog", lambda dialog: dialog.accept())
        with self.page.expect_event("dialog") as alert:
            self.page.click(selector)
        return alert.value.message

    def _collect_alerts(self, action: Callable[[], None]):
        """Return the alerts shown during an action that may show none."""
        alerts: list[str] = []

        def accept(dialog: Dialog):
            alerts.append(dialog.message)
            dialog.accept()

        self.page.once("dialog", accept)
        action()
        if not alerts:
            self.page.remove_listener("dialog", accept)
        return alerts

    def _close_form(self, close_button: str, form: str):
        """Close a form without submitting it. Return any alerts that were shown."""

        def close():
            self.page.click(close_button)
            self.page.locator(form).wait_for(state="hidden")

        return self._collect_alerts(close)

    def _all_loaded(self, images: Locator):
        """Wait for the images to finish loading, and tell whether all of them did."""
        for image in images.all():
            image.evaluate(
                "image => image.complete || new Promise(done => {"
                " image.onload = image.onerror = done; })"
            )
        return all(image.evaluate(IMAGE_IS_LOADED) for image in images.all())
