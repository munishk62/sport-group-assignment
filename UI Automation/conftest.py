import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import os

@pytest.fixture
def driver(tmp_path, request):
    # set up mobile emulation
    mobile_emulation = { "deviceName": "Nexus 5" }
    chrome_options = Options()
    chrome_options.add_experimental_option("mobileEmulation", mobile_emulation)
    # maybe disable infobars, etc.
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    # you may avoid headless if want to see it visually
    # chrome_options.add_argument("--headless")  

    driver = webdriver.Chrome()
    driver.maximize_window()

    yield driver


    driver.quit()

# Hook to access test result for screenshot on failure
def pytest_runtest_makereport(item, call):
    if "driver" in item.fixturenames:
        setattr(item, "rep_" + call.when, call)
