from pages.base_page import BasePage
from utils.locator_reader import get_locators

LOCATORS = get_locators("about")
MENU = get_locators("menu")
VIDEO_HAS_PLAYED = """([selector, seconds]) => {
    const video = document.querySelector(selector);
    return !video.paused && video.videoWidth > 0 && video.currentTime >= seconds;
}"""


class AboutPage(BasePage):
    def open(self):
        self._open_form(MENU.about_link, LOCATORS.window)

    def play_video(self):
        self.page.click(LOCATORS.play_button)

    def wait_until_played(self, seconds: int):
        """Wait until the video, with pictures, has played for some seconds."""
        self.page.wait_for_function(VIDEO_HAS_PLAYED, arg=[LOCATORS.video, seconds])

    def close(self):
        self.page.click(LOCATORS.close_button)
        self.window().wait_for(state="hidden")

    def window(self):
        return self.page.locator(LOCATORS.window)

    def video(self):
        return self.page.locator(LOCATORS.video)
