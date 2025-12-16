from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest
import time

def test_handle_windows():
    driver = webdriver.Chrome()
    driver.get("https://www.google.com")

    # Open a new window (latest Selenium 4 method)
    driver.switch_to.new_window('tab')

    driver.get("https://www.python.org")

    # Get all window handles
    windows = driver.window_handles
    print("windowsssssss",windows)
    # Switch back to the first window
    driver.switch_to.window(windows[0])
    time.sleep(2)

    driver.quit()
