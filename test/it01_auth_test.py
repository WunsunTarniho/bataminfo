import unittest
from selenium_base import SeleniumBaseTest
import time

class AuthTest(SeleniumBaseTest):
    def test_it01_login_success(self):
        print("\n[IT-01] Menjalankan Test Login...")
        self.login("mhs", "123")
        
        current_url = self.driver.current_url
        if "/dashboard" not in current_url:
            try:
                error_msg = self.driver.find_element(By.CLASS_NAME, "alert-danger").text
                print(f"[FAIL] Login gagal: {error_msg}")
            except:
                print(f"[FAIL] Login gagal. URL saat ini: {current_url}")
        
        self.assertIn("/dashboard", current_url)
        time.sleep(3)
        print("[PASS] IT-01: Login berhasil dengan mhs/123")

if __name__ == "__main__":
    unittest.main()
