# Purpose: Verify login with valid and invalid credentials

# Import the LoginPage class for login actions
from pages.login_page import LoginPage

# Import the ProductsPage class to retrieve the page heading
from pages.products_page import ProductsPage


# SEL-001: Login with valid credentials
def test_valid_login(driver):

    # Create the LoginPage object using the browser driver
    login_page = LoginPage(driver)

    # Create the ProductsPage object using the same driver
    products_page = ProductsPage(driver)

    # Open the SauceDemo login page
    login_page.open()

    # Log in using valid credentials
    login_page.login("standard_user", "secret_sauce")

    # Verify that the Products heading is displayed
    assert products_page.get_title() == "Products"


# SEL-002: Login with an invalid password
def test_invalid_password(driver):

    # Create the LoginPage object using the browser driver
    login_page = LoginPage(driver)

    # Open the SauceDemo login page
    login_page.open()

    # Log in using an invalid password
    login_page.login("standard_user", "invalid_password")

    # Verify that the actual error message matches the expected message
    assert login_page.get_error_message() == (
        "Epic sadface: Username and password do not match any user in this service"
    )