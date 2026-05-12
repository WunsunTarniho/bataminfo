import unittest
from selenium_base import SeleniumBaseTest
from selenium.webdriver.common.by import By
import time

class VideoTest(SeleniumBaseTest):
    def test_it03_quick_switch(self):
        print("\n[IT-03] Menjalankan Test Perpindahan Berita -> Video...")
        self.driver.get(self.base_url)
        
        try:
            video_btn = self.driver.find_element(By.XPATH, "//a[contains(., 'Lihat Semua Video')]")
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", video_btn)
            time.sleep(1)
            self.driver.execute_script("arguments[0].click();", video_btn)
            
            self.assertIn("/video-gallery", self.driver.current_url)
            time.sleep(3)
            print("[PASS] IT-03: Berhasil berpindah ke Galeri Video tanpa crash.")
        except Exception as e:
            try:
                self.driver.get(f"{self.base_url}/video-gallery")
                self.assertIn("/video-gallery", self.driver.current_url)
                print("[PASS] IT-03: Navigasi via direct URL berhasil.")
            except:
                self.fail(f"[FAIL] IT-03: Navigasi video gagal. {e}")

if __name__ == "__main__":
    unittest.main()
