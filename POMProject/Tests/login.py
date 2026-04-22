import time
from selenium import webdriver
from selenium.webdriver.common.by import By
import unittest

class LoginTest(unittest.TestCase):

    @classmethod
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.implicitly_wait(10)
        self.driver.maximize_window()

    def test_login(self):

        self.driver.get("https://opensource-demo.orangehrmlive.com")
        self.driver.find_element(By.NAME, "username").send_keys("Admin")
        self.driver.find_element(By.NAME, "password").send_keys("admin123")
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
        self.driver.find_element(By.XPATH, "//li[contains(@class,'oxd-userdropdown')]").click()
        self.driver.find_element(By.XPATH, "//a[text()='Logout']").click()
        time.sleep(5)

    @classmethod
    def tearDown(self):
        self.driver.close()
        self.driver.quit()
        print("Test passed")


if __name__ == "__main__":
   unittest.main()




