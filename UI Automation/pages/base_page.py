from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url):
        self.driver.get(url)

    def wait_for_element(self, by_locator):
        return self.wait.until(EC.presence_of_element_located(by_locator))

    def wait_for_clickable(self, by_locator):
        return self.wait.until(EC.element_to_be_clickable(by_locator))

    def screenshot(self, path):
        self.driver.save_screenshot(path)
