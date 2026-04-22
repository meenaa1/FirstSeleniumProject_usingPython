# import time
#
# from selenium import webdriver
# from selenium.webdriver import Keys
# from selenium.webdriver.common.by import By
#
# driver = webdriver.Chrome()
# driver.set_page_load_timeout(10)
# driver.get("https://www.numpyninjaacademy.com/")
# driver.find_element(By.XPATH, "//*[contains(@class,'search-icon-fill')]").click()
# search_box = driver.find_element(By.XPATH, "//input[contains(@class,'search-input__input')]")
# search_box.click()
# search_box.send_keys("Jenkins")
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Edge()
driver.get("https://www.numpyninjaacademy.com/")

wait = WebDriverWait(driver, 15)

# 1. CLICK REAL SEARCH BUTTON (parent of SVG)
search_icon = wait.until(
    EC.element_to_be_clickable(
        (By.XPATH, "//*[contains(@class,'search-icon-fill')]/parent::*")
    )
)
search_icon.click()

# 2. NOW WAIT FOR INPUT TO ACTUALLY APPEAR
search_box = wait.until(
    EC.visibility_of_element_located(
        (By.XPATH, "//input[@type='text' and @placeholder='Search']")
    )
)

print(search_box.is_displayed())  # should be True

# 3. TYPE
search_box.send_keys("Jenkins" + Keys.ENTER)

time.sleep(5)
driver.quit()