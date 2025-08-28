from selenium import webdriver
from selenium.webdriver.common.by import By


chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)

driver.get("https://www.python.org/")

#finding element by name tag

search_bar = driver.find_element(By.NAME, value="q")
print(search_bar.get_attribute("placeholder"))


#finding element by Class name
middle_title = driver.find_element(By.CLASS_NAME, value="slide-copy").text
print(middle_title)

community_button = driver.find_element(By.ID, value="community").text
print(community_button)

website_bug_url = driver.find_element(By.XPATH, value='//*[@id="site-map"]/div[2]/div/ul/li[3]/a')
print(website_bug_url.tag_name)


driver.quit()

from selenium import webdriver
from selenium.webdriver.common.by import By

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)

driver.get("https://www.python.org/")

upcoming_events = {}
event_menu = driver.find_elements(By.CSS_SELECTOR, value='.event-widget li')
num_elements = 0

for event in event_menu:
    new_event = event.text.strip()
    upcoming_events[num_elements] = {"time":new_event[:10], "name":new_event[11:]}
    num_elements += 1
print(upcoming_events)

driver.quit()


from selenium import webdriver
from selenium.webdriver.common.by import By

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(chrome_options)

driver.get("https://en.wikipedia.org/wiki/Main_Page")

# active_editors = driver.find_element(By.XPATH, value='//*[@id="articlecount"]/ul/li[1]/a')
# print(active_editors.text)


active_count = driver.find_element(By.CSS_SELECTOR, value='#articlecount a')
print(active_count.text)

link_maltese_nationality_law = driver.find_element(By.LINK_TEXT, value="Maltese nationality law")
link_maltese_nationality_law.click()


driver.quit()


################ Test Automated by AI ######################


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://practicetestautomation.com/practice-test-login/")


# Create a reusable WebDriverWait object (adjust timeout as needed)
wait = WebDriverWait(driver, 5)

def log_out():
    logout_button = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "wp-block-button__link")))
    logout_button.click()

# 1st Test Case - Positive Test
username_field = wait.until(EC.presence_of_element_located((By.ID, "username")))
username_field.send_keys("student")

password_field = wait.until(EC.presence_of_element_located((By.ID, "password")))
password_field.send_keys("Password123")

submit_button = wait.until(EC.element_to_be_clickable((By.ID, "submit")))
submit_button.click()

log_out()
