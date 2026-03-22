from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Set up Chrome driver service
service = Service(ChromeDriverManager().install())

# Initialize the Chrome WebDriver
driver = webdriver.Chrome(service=service)

# # Now you can use the driver to navigate and perform actions
# driver.get('https://www.pinterest.co.uk')

# Navigate to Pinterest and log in
driver.get('https://www.pinterest.co.uk/login/')
time.sleep(2)

# Enter your credentials
username = driver.find_element(By.ID, 'email')
password = driver.find_element(By.ID, 'password')
username.send_keys('mpetrou60@gmail.com')
password.send_keys('N1cole.p')
password.send_keys(Keys.RETURN)

time.sleep(5)  # Allow time to log in

# Navigate to your board
driver.get('https://www.pinterest.co.uk/mpetrou60/food/')
time.sleep(5)

# Scroll the page to load more pins (optional, depending on how many pins you have)
driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
time.sleep(5)
WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CLASS_NAME, 'mainContainer')))

# Find all pins using the correct class name or element identifier
pins = driver.find_elements(By.CSS_SELECTOR, 'a[aria-label]')

# Open each pin
pin_urls = [pin.get_attribute('href') for pin in pins]

# remove all urls that don't start with 'https://www.pinterest.co.uk/pin/'
pin_urls = [pin_url for pin_url in pin_urls if "https://www.pinterest.co.uk/pin/" in pin_url]
print(pin_urls)

# TO DO: repeat above because you're only getting a handful of pins.

# recipe urls 
recipe_urls = []
for pin in pin_urls:
    driver.get(pin)
    time.sleep(2)

    # Find all pins using the correct class name or element identifier
    pin_inspect = driver.find_elements(By.CSS_SELECTOR, 'a[class]')

    recipe_list = [pin_i.get_attribute('href') for pin_i in pin_inspect]

    # remove all urls that don't start with 'https://www.pinterest.co.uk/pin/'
    recipe_list = [recipe_url for recipe_url in recipe_list if "https://www.pinterest.co.uk/" not in recipe_url and "https://" in recipe_url]

    # Open each pin
    recipe_urls.append(recipe_list)

print(recipe_urls)

driver.quit()