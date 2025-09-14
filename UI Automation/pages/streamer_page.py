from selenium.webdriver.common.by import By
from .base_page import BasePage

class StreamerPage(BasePage):
    # Some locator that indicates page has loaded; maybe stream video or some streamer name or chat
    STREAM_TITLE = (By.XPATH, '//p[@data-a-target="stream-title"]')  # example
    VIDEO_PLAYER = (By.XPATH, '//div[@data-a-target="video-player"]')  # or some other indicator

    def wait_until_loaded(self):
        self.wait_for_element(self.STREAM_TITLE)
        self.wait_for_element(self.VIDEO_PLAYER)
