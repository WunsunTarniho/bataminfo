import unittest
from selenium_base import SeleniumBaseTest
from selenium.webdriver.common.by import By
import time

class SecurityCaptchaTest(SeleniumBaseTest):
    def test_st03_login_empty_captcha(self):
        print("\n[ST-03] Menjalankan Test Security (Empty Captcha)...")
        self.driver.get(f"{self.base_url}/login")
        self.driver.find_element(By.NAME, "username").send_keys("mhs")
        self.driver.find_element(By.NAME, "password").send_keys("123")
        self.driver.execute_script("document.getElementsByName('captcha')[0].removeAttribute('required');")
        self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        time.sleep(2)
        self.assertIn("/login", self.driver.current_url)
        page_source = self.driver.page_source
        self.assertTrue("CAPTCHA" in page_source or "hitung" in page_source)
        print("[PASS] ST-03: Berhasil.")

if __name__ == "__main__":
    unittest.main()
