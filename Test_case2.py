import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
import time


@pytest.fixture
def set_up_teardown():
    driver = webdriver.Chrome()
    print("starts")
    driver.maximize_window()
    yield driver
    print("end")
    driver.quit()


# ✅ Test 1: Instagram Login
def test_samp(set_up_teardown):
    driver = set_up_teardown
    driver.get("https://www.instagram.com/")
    time.sleep(3)

    driver.find_element(By.NAME, "username").send_keys("i_m_possible_9")
    driver.find_element(By.NAME, "password").send_keys("Gangu@1435.")
    driver.find_element(By.XPATH, '//*[@type="submit"]').send_keys(Keys.ENTER)
    time.sleep(5)


# ✅ Test 2: ActionChains Example
def test_actions(set_up_teardown):
    driver = set_up_teardown
    driver.get("https://www.google.com/")
    time.sleep(2)

    search = driver.find_element(By.NAME, "q")
    search.send_keys("Selenium")
    time.sleep(1)

    actions = ActionChains(driver)

    # CTRL + A
    actions.key_down(Keys.CONTROL).send_keys("a").key_up(Keys.CONTROL).perform()
    time.sleep(1)

    # CTRL + C
    actions.key_down(Keys.CONTROL).send_keys("c").key_up(Keys.CONTROL).perform()
    time.sleep(1)

    # CTRL + V
    search.clear()
    actions.key_down(Keys.CONTROL).send_keys("v").key_up(Keys.CONTROL).perform()
    time.sleep(2)

    # Mouse hover
    apps_btn = driver.find_element(By.XPATH, "//a[@aria-label='Google apps']")
    actions.move_to_element(apps_btn).perform()
    time.sleep(2)


# ✅ Test 3: Navigation Steps (Back, Forward, Refresh)
def test_navigation_steps(set_up_teardown):
    driver = set_up_teardown

    print("Opening Google")
    driver.get("https://www.google.com")
    time.sleep(2)

    print("Opening YouTube")
    driver.get("https://www.youtube.com")
    time.sleep(2)

    print("Going BACK to Google")
    driver.back()
    time.sleep(2)

    print("Going FORWARD to YouTube")
    driver.forward()
    time.sleep(2)

    print("Refreshing YouTube Page")
    driver.refresh()
    time.sleep(2)

    print("Navigation Test Completed")
