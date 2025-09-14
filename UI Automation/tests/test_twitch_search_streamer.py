import os
import time
from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage
from pages.streamer_page import StreamerPage

def test_twitch_search_and_screenshot(driver, tmp_path):
    home = HomePage(driver)
    search = SearchResultsPage(driver)
    streamer = StreamerPage(driver)

    # Step 1: go to Twitch
    home.open_home()

    # Step 2: input StarCraft II
    home.enter_search_text("StarCraft II")
    
    # Step 3: click in the search icon
    home.click_search()

    # Step 4: scroll down 2 times
    search.scroll_down(times=2)

    # Step 5: select one streamer
    search.select_first_streamer()

    # Step 6: wait until streamer page loads and take screenshot
    streamer.wait_until_loaded()
    screenshot_file = tmp_path / "streamer_page.png"
    streamer.screenshot(str(screenshot_file))

