import unittest

import HtmlTestRunner
from selenium import webdriver
from selenium.webdriver.common.by import By

class GoogleSearch(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.driver = webdriver.Chrome()
        cls.driver.implicitly_wait(10)
        cls.driver.maximize_window()

    def test_search(self):
        self.driver.get("https://www.google.com")
        self.driver.find_element(By.NAME, "q").send_keys("Meenaa Kannan")
        self.driver.find_element(By.NAME, "btnK").click()

    def test_search_PythonSelenium(self):
        self.driver.get("https://www.google.com")
        self.driver.find_element(By.NAME, "q").send_keys("Python Selenium")
        self.driver.find_element(By.NAME, "btnK").click()

    @classmethod
    def tearDownClass(cls):
        cls.driver.close()
        cls.driver.quit()
        print("Test Completed Successfully")


if __name__ == "__main__":
    unittest.main(testRunner=HtmlTestRunner.HTMLTestRunner(output="Reports"))

