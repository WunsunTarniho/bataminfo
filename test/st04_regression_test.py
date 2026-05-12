import unittest
from selenium_base import SeleniumBaseTest
import time

class RegressionTest(SeleniumBaseTest):
    def test_st04_kelola_user_page(self):
        print("\n[ST-04] Menjalankan Test Regression (Kelola User)...")
        self.login("mhs", "123")
        self.driver.get(f"{self.base_url}/kelola-user")
        time.sleep(2)
        self.assertIn("Kelola User", self.driver.page_source)
        self.assertNotIn("Internal Server Error", self.driver.page_source)
        self.assertNotIn("BuildError", self.driver.page_source)
        print("[PASS] ST-04: Berhasil.")

if __name__ == "__main__":
    unittest.main()
