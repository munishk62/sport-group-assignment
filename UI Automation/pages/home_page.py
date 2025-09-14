from selenium.webdriver.common.by import By
from .base_page import BasePage

class HomePage(BasePage):
    SEARCH_ICON = (By.XPATH, "//button[@aria-label = 'Search Button']")  # you’ll need to find correct selector
    SEARCH_INPUT = (By.XPATH, "//input[@aria-label = 'Search Input']")

    def open_home(self):
        self.open("https://www.twitch.tv")

    def click_search(self):
        self.wait_for_clickable(self.SEARCH_ICON).click()

    def enter_search_text(self, text):
        inp = self.wait_for_element(self.SEARCH_INPUT)
        inp.clear()
        inp.send_keys(text)
        inp.send_keys("\n")  # or press enter if needed
