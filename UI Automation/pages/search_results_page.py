from selenium.webdriver.common.by import By
from .base_page import BasePage
from selenium.webdriver.common.action_chains import ActionChains

class SearchResultsPage(BasePage):
    STREAMER_LINKS = (By.XPATH, '(//div[@data-a-target = "search-result-live-channel"])[1]')  # adjust accordingly

    def scroll_down(self, times=1):
        for _ in range(times):
            # example scroll: scroll by window size
            self.driver.execute_script("window.scrollBy(0, window.innerHeight);")
            # optionally wait small
            import time; time.sleep(1)

    def select_first_streamer(self):
        # wait until at least one link appears
        elems = self.wait_for_element(self.STREAMER_LINKS)
        # maybe use find_elements
        links = self.driver.find_elements(*self.STREAMER_LINKS)
        if not links:
            raise Exception("No streamers found in search results")
        links[0].click()
