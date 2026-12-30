# Purpose: Verify that a product can be added to the shopping cart

# Import the LoginPage class for login actions
from pages.login_page import LoginPage

# Import the ProductsPage class for product and cart actions
from pages.products_page import ProductsPage


# SEL-003: Add a product to the shopping cart
def test_add_product_to_cart(driver):

    # Create the page objects
    login_page = LoginPage(driver)
    products_page = ProductsPage(driver)

    # Open SauceDemo
    login_page.open()

    # Log in using valid credentials
    login_page.login("standard_user", "secret_sauce")

    # Add the backpack to the shopping cart
    products_page.add_backpack_to_cart()

    # Verify that the cart badge displays one item
    assert products_page.get_cart_count() == "1"