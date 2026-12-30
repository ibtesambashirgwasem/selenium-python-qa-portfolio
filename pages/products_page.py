# Purpose: Retrieve the heading displayed on the Products page

# Import By to locate web elements
from selenium.webdriver.common.by import By

# Import WebDriverWait to wait for elements
from selenium.webdriver.support.ui import WebDriverWait

# Import expected conditions to specify what to wait for
from selenium.webdriver.support import expected_conditions as EC


# Define the ProductsPage class
class ProductsPage:

    # Receive the browser driver and set the maximum wait time
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # Retrieve the Products page heading
    def get_title(self):

        # Wait for the heading to become visible
        title = self.wait.until(
            EC.visibility_of_element_located((By.CLASS_NAME, "title"))
        )

        # Return the visible heading text
        return title.text

        
    # Add the backpack to the shopping cart
    def add_backpack_to_cart(self):

        # Wait until the Add to cart button is clickable
        self.wait.until(
            EC.element_to_be_clickable(
                (By.ID, "add-to-cart-sauce-labs-backpack")
            )
        ).click()

    
    # Retrieve the shopping cart count
    def get_cart_count(self):

        # Wait for the cart badge to become visible
        cart_badge = self.wait.until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "shopping_cart_badge")
            )
        )

        # Return the cart badge text
        return cart_badge.text