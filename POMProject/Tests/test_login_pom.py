import time

import HtmlTestRunner
from selenium import webdriver
import unittest

from POMProject.Pages.HomePage import HomePage
from POMProject.Pages.loginPage import LoginPage


class LoginPOMTest(unittest.TestCase):

    @classmethod
    def setUp(cls):
        cls.driver = webdriver.Edge()
        cls.driver.implicitly_wait(10)
        cls.driver.maximize_window()

    def test_login(self):
        driver = self.driver

        driver.get("https://opensource-demo.orangehrmlive.com")

        login = LoginPage(driver)
        login.enter_username("Admin")
        login.enter_password("admin123")
        login.click_login()

        homepage = HomePage(driver)
        homepage.click_profile()
        homepage.click_logout()

        time.sleep(5)

    @classmethod
    def tearDown(cls):
        cls.driver.close()
        cls.driver.quit()
        print("Test passed")


if __name__ == "__main__":
    unittest.main(testRunner=HtmlTestRunner.HTMLTestRunner(output="Reports"))




