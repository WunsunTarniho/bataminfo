import unittest
from selenium_base import SeleniumBaseTest
from selenium.webdriver.common.by import By
import time

class DataIntegrityTest(SeleniumBaseTest):
    def test_it04_delete_category_with_news(self):
        self.login("mhs", "123")
        self.driver.get(f"{self.base_url}/kelola-kategori")
        
        try:
            rows = self.driver.find_elements(By.XPATH, "//table//tr")
            target_row = None
            for row in rows:
                if "Teknologi" in row.text or "Akademik" in row.text:
                    target_row = row
                    break
            
            if not target_row:
                self.fail("Tidak ditemukan kategori dengan berita aktif.")
            
            delete_btn = target_row.find_element(By.TAG_NAME, "a")
            delete_btn.click()
            
            try:
                alert = self.driver.switch_to.alert
                alert.accept()
            except:
                pass
            
            time.sleep(1)
            
            page_text = self.driver.page_source
            self.assertIn("Gagal menghapus", page_text)
            self.assertIn("masih digunakan", page_text)
            time.sleep(3)
            print("[PASS] IT-04: MySQL menolak penghapusan dan Flash Message muncul.")
            
        except Exception as e:
            self.fail(f"[FAIL] IT-04: Pengujian integritas data gagal. {e}")

if __name__ == "__main__":
    unittest.main()
