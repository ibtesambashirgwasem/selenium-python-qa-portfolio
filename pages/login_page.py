# Purpose: Handle the login page actions and retrieve the error message

# Import By to locate web elements
from selenium.webdriver.common.by import By

# Import WebDriverWait to wait for elements
from selenium.webdriver.support.ui import WebDriverWait

# Import expected conditions to specify what to wait for
from selenium.webdriver.support import expected_conditions as EC


# Define the LoginPage class
class LoginPage:

    # Receive the browser driver and set the maximum wait time
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # Navigate to the SauceDemo website
    def open(self):
        self.driver.get("https://www.saucedemo.com/")

    # Log in using the provided username and password
    def login(self, username, password):

        # Wait for the username field and enter the username
        self.wait.until(
            EC.visibility_of_element_located((By.ID, "user-name"))
        ).send_keys(username)

        # Wait for the password field and enter the password
        self.wait.until(
            EC.visibility_of_element_located((By.ID, "password"))
        ).send_keys(password)

        # Wait until the Login button is clickable and click it
        self.wait.until(
            EC.element_to_be_clickable((By.ID, "login-button"))
        ).click()

    # Retrieve the error message after an unsuccessful login
    def get_error_message(self):

        # Wait for the error element to become visible
        error = self.wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "[data-test='error']")
            )
        )

        # Return the visible error text
        return error.text