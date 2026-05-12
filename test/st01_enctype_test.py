import unittest
from selenium_base import SeleniumBaseTest
from selenium.webdriver.common.by import By
import time
import os

class EnctypeTest(SeleniumBaseTest):
    def test_st01_add_news_no_enctype(self):
        print("\n[ST-01] Menjalankan Test Tambah Berita Tanpa Enctype...")
        self.login("mhs", "123")
        self.driver.get(f"{self.base_url}/add-data")
        
        self.driver.execute_script("document.querySelector('form').removeAttribute('enctype');")

        self.driver.find_element(By.NAME, "judul").send_keys("Berita Test ST-01")
        self.driver.find_element(By.NAME, "penulis").send_keys("Tester")
        self.driver.find_element(By.NAME, "konten").send_keys("Konten berita untuk pengujian ST-01.")
        
        select_kat = self.driver.find_element(By.NAME, "id_kategori")
        select_kat.find_elements(By.TAG_NAME, "option")[1].click()

        file_input = self.driver.find_element(By.NAME, "gambar")
        abs_path = os.path.abspath("static/logo.png")
        file_input.send_keys(abs_path)

        time.sleep(2)
        self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        time.sleep(3)

        self.assertIn("/dashboard", self.driver.current_url)
        page_source = self.driver.page_source
        self.assertIn("Berita Test ST-01", page_source)
        print("[PASS] ST-01: Selesai.")

if __name__ == "__main__":
    unittest.main()
