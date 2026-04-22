from selenium.webdriver.common.by import By


class HomePage():
    def __init__(self, driver):
        self.driver = driver

        self.profileDropdown = "//li[contains(@class,'oxd-userdropdown')]"
        self.logoutLink = "//a[text()='Logout']"

    def click_profile(self):
            self.driver.find_element(By.XPATH, self.profileDropdown).click()
    def click_logout(self):
            self.driver.find_element(By.XPATH, self.logoutLink).click()
