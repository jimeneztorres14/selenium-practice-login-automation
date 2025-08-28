import time
from selenium import webdriver
from selenium.webdriver.common.by import By


chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)

driver.get("https://practicetestautomation.com/practice-test-login/")


def log_out():
    time.sleep(2) #wait 2 seconds before clicking on logout to return to main page
    logout_button = driver.find_element(By.CLASS_NAME, value="wp-block-button__link")
    logout_button.click()

# 1st Test Case - Positive Test
username_field = driver.find_element(By.ID, value="username")
username_field.send_keys("student")

password_field = driver.find_element(By.ID, value="password")
password_field.send_keys("Password123")

submit_button = driver.find_element(By.ID, value="submit")
submit_button.click()

log_out()
