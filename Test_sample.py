import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time


@pytest.fixture
def set_up_teardown():
    driver = webdriver.Chrome()
    print("starts")
    driver.maximize_window()
    yield driver
    print("end")
    driver.quit()

def test_samp(set_up_teardown):
    driver = set_up_teardown
    driver.get("https://www.instagram.com/")
    driver.maximize_window()
    driver.find_element(By.XPATH, '//*[@name="username"]').send_keys("i_m_possible_9")
    driver.find_element(By.XPATH, '//*[@name="password"]').send_keys("Gangu@1435.")
    driver.find_element(By.XPATH, '//*[@type="submit"]').send_keys(Keys.ENTER)