from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.actionchains import ActionChains

driver = webdriver.Chrome()
driver.get("")
driver.maximize_window()

driver.find_element(By.XPATH,"username").send_keys("ganga")
driver.find_element(By.XPATH,"password").send_keys("ganga123")
driver.find_element(By.XPATH,"botton").send_keys(Keys.ENTER)

act = ActionChains(driver)

