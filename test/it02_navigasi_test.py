import unittest
from selenium_base import SeleniumBaseTest
from selenium.webdriver.common.by import By
import time

class NavigasiTest(SeleniumBaseTest):
    def test_it02_navigasi_detail(self):
        print("\n[IT-02] Menjalankan Test Navigasi ke Detail Berita...")
        self.driver.get(self.base_url)
        
        try:
            news_link = self.driver.find_element(By.LINK_TEXT, "Baca")
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", news_link)
            time.sleep(1)
            self.driver.execute_script("arguments[0].click();", news_link)
            
            self.assertIn("/berita/", self.driver.current_url)
            time.sleep(3)
            print(f"[PASS] IT-02: Navigasi ke detail berita berhasil.")
        except Exception as e:
            self.fail(f"[FAIL] IT-02: Gagal menemukan atau mengklik judul berita. {e}")

if __name__ == "__main__":
    unittest.main()
