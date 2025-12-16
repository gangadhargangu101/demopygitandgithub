from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()
driver.maximize_window()

actions = ActionChains(driver)

# ✅ 1. OPEN WEBSITE
driver.get("https://www.w3schools.com/jsref/tryit.asp?filename=tryjsref_ondblclick")
time.sleep(3)

# Switch to frame
driver.switch_to.frame("iframeResult")

# ✅ 2. DOUBLE CLICK ACTION
btn = driver.find_element(By.XPATH, "//p[@id='demo']")
actions.double_click(btn).perform()
time.sleep(2)

driver.switch_to.default_content()

# ✅ 3. OPEN GOOGLE (NEW TAB)
driver.execute_script("window.open('');")
time.sleep(1)

driver.switch_to.window(driver.window_handles[1])
driver.get("https://www.google.com")
time.sleep(3)

# ✅ 4. KEYBOARD ACTION (Typing + Enter)
search = driver.find_element(By.NAME, "q")
search.send_keys("king")
search.send_keys(Keys.ENTER)
time.sleep(3)

# ✅ 5. SCROLL DOWN & UP
# driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
# time.sleep(2)

driver.execute_script("window.scrollTo(0, 5);")
time.sleep(2)

# ✅ 6. RIGHT CLICK
elem = driver.find_element(By.TAG_NAME, "h3")
actions.context_click(elem).perform()
time.sleep(2)

# ✅ 7. DRAG & DROP (another demo page)
driver.execute_script("window.open('');")
driver.switch_to.window(driver.window_handles[2])
driver.get("https://www.w3schools.com/html/html5_draganddrop.asp")
time.sleep(3)

source = driver.find_element(By.ID, "drag1")
target = driver.find_element(By.ID, "div2")

actions.drag_and_drop(source, target).perform()
time.sleep(3)

# ✅ 8. HOVER ACTION
driver.execute_script("window.open('https://www.w3schools.com/css/css_dropdowns.asp');")
driver.switch_to.window(driver.window_handles[3])
time.sleep(3)

hover_btn = driver.find_element(By.XPATH, "//button[text()='Dropdown']")
actions.move_to_element(hover_btn).perform()
time.sleep(3)

# ✅ 9. REFRESH | BACK | FORWARD
driver.refresh()
time.sleep(2)

driver.back()
time.sleep(2)

driver.forward()
time.sleep(2)

# ✅ 10. CLOSE ONE TAB
driver.close()

# ✅ 11. QUIT ENTIRE BROWSER
driver.quit()
