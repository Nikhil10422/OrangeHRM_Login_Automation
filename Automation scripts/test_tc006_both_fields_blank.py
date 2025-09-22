import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

class BothFieldsBlankTest(unittest.TestCase):
    def setUp(self):
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service)
        self.driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
        self.driver.implicitly_wait(10)

    def test_both_fields_blank(self):
        self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        required_messages = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_all_elements_located((By.XPATH, "//div[contains(@class, 'oxd-input-group--required')]//following-sibling::span"))
        )
        self.assertEqual(len(required_messages), 2)

    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()