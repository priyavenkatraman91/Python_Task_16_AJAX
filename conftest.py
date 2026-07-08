import pytest
from selenium import webdriver

@pytest.fixture(scope="session")
def driver():
    # Set up the WebDriver (e.g., Chrome)
    driver = webdriver.Chrome()  # You can use other browsers as well

    # Maximize the browser window
    driver.maximize_window()
    driver.get("https://www.theworldcounts.com/challenges/planet-earth/state-of-the-planet/world-population-clock-live")

    yield driver  # Provide the WebDriver instance to the test

    # Teardown: Quit the WebDriver after tests are done
    driver.quit()