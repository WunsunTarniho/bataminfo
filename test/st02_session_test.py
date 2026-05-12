import unittest
from selenium_base import SeleniumBaseTest
import time

class SecuritySessionTest(SeleniumBaseTest):
    def test_st02_access_dashboard_no_cookie(self):
        print("\n[ST-02] Menjalankan Test Security (Session/Cookie)...")
        self.login("mhs", "123")
        self.assertIn("/dashboard", self.driver.current_url)
        self.driver.delete_all_cookies()
        self.driver.refresh()
        time.sleep(2)
        self.assertIn("/login", self.driver.current_url)
        print("[PASS] ST-02: Berhasil.")

if __name__ == "__main__":
    unittest.main()
