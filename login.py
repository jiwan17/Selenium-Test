from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import time

from config import BASE_URL, PASSWORD, USERNAME

def login():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver,10)

    # open the website
    driver.get(BASE_URL)

    driver.maximize_window()

    time.sleep(2)

    username_input = driver.find_element(By.ID, "id_email")
    password_input = driver.find_element(By.ID, "id_password")
    login_button = wait.until(
        EC.element_to_be_clickable((By.ID, "logInButton"))
    )
    print(USERNAME)
    username_input.send_keys("jiwan.thakuri@ayulogic.com")
    password_input.send_keys(PASSWORD)

    login_button.click()
    time.sleep(5)

    driver.quit()

# login()