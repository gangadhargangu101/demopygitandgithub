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


# ✅ Test 3: Navigation Steps
def test_navigation_steps(set_up_teardown):
    driver = set_up_teardown

    driver.get("https://www.google.com")
    time.sleep(2)

    driver.get("https://www.youtube.com")
    time.sleep(2)

    driver.back()
    time.sleep(2)

    driver.forward()
    time.sleep(2)

    driver.refresh()
    time.sleep(2)


# ✅ ✅ ✅ Test 4: Switch-To Methods (Alert, Frames, Windows)
def test_switch_methods(set_up_teardown):
    driver = set_up_teardown

    # --- 1️⃣ Switch to NEW WINDOW ---
    driver.get("https://www.google.com")
    time.sleep(2)

    # Open new tab
    driver.execute_script("window.open('https://www.bing.com', '_blank');")
    time.sleep(2)

    # Switch to new window
    windows = driver.window_handles
    driver.switch_to.window(windows[1])
    print("Switched to new window")
    time.sleep(2)

    # Switch back to parent window
    driver.switch_to.window(windows[0])
    print("Back to main window")
    time.sleep(2)

    # --- 2️⃣ Switch to ALERT ---
    driver.get("https://the-internet.herokuapp.com/javascript_alerts")
    time.sleep(2)

    driver.find_element(By.XPATH, "//button[text()='Click for JS Alert']").click()
    time.sleep(2)

    alert = driver.switch_to.alert
    print("Alert text:", alert.text)
    alert.accept()     # accept alert
    time.sleep(2)

    # --- 3️⃣ Switch to FRAME / IFRAME ---
    driver.get("https://the-internet.herokuapp.com/iframe")
    time.sleep(3)

    driver.switch_to.frame("mce_0_ifr")   # switch to iframe using id/name
    time.sleep(2)

    text_area = driver.find_element(By.ID, "tinymce")
    text_area.clear()
    text_area.send_keys("Hello inside iframe!")
    time.sleep(2)

    # Switch to parent frame
    driver.switch_to.parent_frame()
    time.sleep(2)

    # Switch to default main page
    driver.switch_to.default_content()
    time.sleep(2)

    print("Switch-to methods completed successfully!")
