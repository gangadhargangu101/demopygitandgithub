from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

# Launch browser
driver = webdriver.Chrome()
driver.get("https://www.w3schools.com/tags/tryit.asp?filename=tryhtml_select")
driver.maximize_window()

# Step 1️⃣: Switch to iframe
driver.switch_to.frame("iframeResult")

# Step 2️⃣: Handle dropdown
dropdown = Select(driver.find_element(By.ID, "cars"))
dropdown.select_by_visible_text("Audi")
print("✅ Dropdown handled")

time.sleep(2)

# Step 3️⃣: Open new tab (latest Selenium 4 method)
driver.switch_to.new_window('tab')     # <--- this is new and clean way
driver.get("https://www.python.org")
print("✅ New tab opened:", driver.title)

time.sleep(2)

# Step 4️⃣: Switch back to original tab
all_tabs = driver.window_handles
driver.switch_to.window(all_tabs[0])
print("✅ Switched back to original tab")

time.sleep(2)
driver.quit()
