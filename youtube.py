import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains



def play(search_key):
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 100)
    actions = ActionChains(driver)
    driver.get("https://www.youtube.com/")
    driver.maximize_window()
    time.sleep(3)
    search_input = wait.until(EC.presence_of_element_located((By.NAME,'search_query')))
    search_input.send_keys(search_key + Keys.ENTER)
    time.sleep(3)
    
    # Click first video thumbnail
    first_video = wait.until(
        EC.element_to_be_clickable((By.XPATH, "(//*[@id='video-title'])[1] "))
    )
    actions.move_to_element(first_video).click().perform()
    
    # video = driver.find_element(By.CSS_SELECTOR, "video.html5-main-video")
    
    time.sleep(600)


    # duration = driver.execute_script("return arguments[0].duration;", video)
    # print("Song duration:", duration)
    # while True:
    #     current_time = driver.execute_script("return arguments[0].currentTime", video)
    #     print("song duration", duration)

    #     if current_time >=duration:
    #         print("song finished")
    #         break
    #     time.sleep(1)


play("ghumi ghumi")
    
