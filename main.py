"""
Login flow E2E checks for https://practice-login-page-for-test-automation.onrender.com/practice-test-login/

Covers:
- Test 1: Valid login -> should land on success page and show "Log out" button
- Test 2: Invalid username -> should show "Your username is invalid!"
- Test 3: Invalid password -> should show "Your password is invalid!"

Notes:
- Uses explicit waits (WebDriverWait) for reliability instead of time.sleep
- Keeps your helper functions and adds docstrings + inline comments
"""

import time  # (kept for optional debugging prints)
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# ---------- Constants ----------
URL = "https://practice-login-page-for-test-automation.onrender.com/practice-test-login/"

VALID_USERNAME = "student"
VALID_PASSWORD = "Password123"

INVALID_USERNAME = "anything"
INVALID_PASSWORD = "anything"

SUCCESS_URL_FRAGMENT = "logged-in-successfully"
ERR_INVALID_USER = "Your username is invalid!"
ERR_INVALID_PASS = "Your password is invalid!"

# ---------- Driver setup ----------
chrome_options = webdriver.ChromeOptions()
# Keep browser open after script finishes (useful during dev). Remove if not needed.
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
wait = WebDriverWait(driver, 10)  # up to 10s explicit waits

# Navigate to the login page once at start
driver.get(URL)


# ---------- Helpers ----------
def clear_and_type(field, text):
    """Clear a text field and type the provided text."""
    field.clear()
    field.send_keys(text)


def do_login(driver, username, password):
    """
    Fill the login form and submit.
    Uses IDs so the locators are fast and stable.
    """
    # Wait for form fields to be present/visible
    username_field = wait.until(EC.visibility_of_element_located((By.ID, "username")))
    password_field = wait.until(EC.visibility_of_element_located((By.ID, "password")))
    submit_button  = wait.until(EC.element_to_be_clickable((By.ID, "submit")))

    clear_and_type(username_field, username)
    clear_and_type(password_field, password)
    submit_button.click()


def click_logout(driver):
    """Click the 'Log out' button on the success page."""
    # Wait for the "Log out" link/button to be clickable, then click
    logout_button = wait.until(
        EC.element_to_be_clickable((By.CLASS_NAME, "wp-block-button__link"))
    )
    logout_button.click()

    # After logging out, ensure we're back on the login page
    wait.until(EC.url_contains("/practice-test-login"))


def assert_error(driver, expected_text):
    """
    Assert that an error banner is shown and its text contains `expected_text`.
    """
    # Error div has id="error"; wait until visible
    error_message = wait.until(EC.visibility_of_element_located((By.ID, "error")))
    formatted = error_message.text.strip()
    assert expected_text in formatted, f"Expected error '{expected_text}', got '{formatted}'"


def assert_success(driver):
    """
    Assert that we reached the success page: URL contains a known fragment
    and 'Log out' is visible.
    """
    # URL check
    wait.until(EC.url_contains(SUCCESS_URL_FRAGMENT))

    # Extra safety: make sure 'Log out' is present before we try to click it
    wait.until(EC.visibility_of_element_located((By.XPATH, "//a[normalize-space()='Log out']")))


def run_test():
    try:
        # --- Test 1: Valid login ---
        print("Test 1: valid login...")
        do_login(driver, VALID_USERNAME, VALID_PASSWORD)
        assert_success(driver)
        click_logout(driver)
        print("✅ Test 1 passed\n")

        # --- Test 2: Invalid username ---
        print("Test 2: invalid username...")
        do_login(driver, INVALID_USERNAME, VALID_PASSWORD)
        assert_error(driver, ERR_INVALID_USER)
        print("✅ Test 2 passed\n")

        # --- Test 3: Invalid password ---
        print("Test 3: invalid password...")
        do_login(driver, VALID_USERNAME, INVALID_PASSWORD)
        assert_error(driver, ERR_INVALID_PASS)
        print("✅ Test 3 passed\n")

    except AssertionError as e:
        print(f"❌ Assertion failed: {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
    finally:
        # If you kept 'detach=True', Chrome will stay open after quit.
        driver.quit()


if __name__ == "__main__":
    run_test()
