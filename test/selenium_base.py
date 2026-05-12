import unittest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time

class SeleniumBaseTest(unittest.TestCase):
    def setUp(self):
        chrome_options = Options()
        chrome_options.add_experimental_option("detach", True)
        self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
        self.driver.maximize_window()
        self.base_url = "http://127.0.0.1:5000"
        self.driver.implicitly_wait(10)

    def tearDown(self):
        if self.driver:
            self.driver.quit()

    def solve_captcha(self):
        try:
            captcha_text = self.driver.find_element(By.ID, "captcha-text").text
            import re
            numbers = [int(s) for s in re.findall(r'\d+', captcha_text)]
            return sum(numbers)
        except Exception as e:
            print(f"Gagal menyelesaikan CAPTCHA: {e}")
            return 0

    def login(self, username, password):
        self.driver.get(f"{self.base_url}/login")
        self.driver.find_element(By.NAME, "username").send_keys(username)
        self.driver.find_element(By.NAME, "password").send_keys(password)
        
        captcha_ans = self.solve_captcha()
        self.driver.find_element(By.NAME, "captcha").send_keys(str(captcha_ans))
        
        self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        print("[INFO] Menunggu setelah login...")
        time.sleep(3)
