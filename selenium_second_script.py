from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
# from selenium.webdriver.chrome.options import Options
# options = Options()
# options.add_argument("--headless=new")
# options.add_argument("--window-size=1920,1080")
# driver = webdriver.Chrome(options=options)
driver = webdriver.Chrome()

driver.get("https://www.instagram.com/")
driver.maximize_window()
driver.find_element(By.XPATH,'//*[@name="username"]').send_keys("i_m_possible_9")
driver.find_element(By.XPATH,'//*[@name="password"]').send_keys("Gangu@1435.")
driver.find_element(By.XPATH,'//*[@type="submit"]').send_keys(Keys.ENTER)
time.sleep(5)
driver.minimize_window()
driver.execute_script("window.open('');")
time.sleep(1)
driver.switch_to.window(driver.window_handles[1])
driver.get("https://www.youtube.com/")
time.sleep(5)
driver.back()
time.sleep(3)
driver.forward()
time.sleep(3)
driver.refresh()
time.sleep(3)
driver.minimize_window()
time.sleep(3)
driver.close()
time.sleep(3)
driver.quit()
