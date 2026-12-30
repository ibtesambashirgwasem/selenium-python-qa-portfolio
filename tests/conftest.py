# Purpose: Open and close the browser for each test

# Import pytest to define the browser fixture
import pytest

# Import WebDriver to control the browser
from selenium import webdriver


# Define a reusable fixture for browser setup and cleanup
@pytest.fixture
def driver():

    # Open Chrome
    browser = webdriver.Chrome()

    # Provide the browser to the test
    yield browser

    # Close the browser after the test finishes
    browser.quit()