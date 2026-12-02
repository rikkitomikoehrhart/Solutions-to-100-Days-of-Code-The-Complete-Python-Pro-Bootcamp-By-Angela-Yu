import os
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

load_dotenv()
URL = os.getenv("URL")
EMAIL = os.getenv("EMAIL")
PASSWORD = os.getenv("PASSWORD")

SPEED_TEST_URL="https://www.speedtest.net/"
PROMISED_DOWN = 1000
PROMISED_UP = 1000

class InternetSpeedTwitterBot:
    def __init__(self):
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_experimental_option("detach", True)
        self.driver = webdriver.Chrome(chrome_options)
        self.up = 0
        self.down = 0

    def get_internet_speed(self):
        self.driver.get(SPEED_TEST_URL)
        time.sleep(3)

        go_button = self.driver.find_element(By.CSS_SELECTOR, value=".css-ketujc h1")
        go_button.click()

        time.sleep(50)

        back_to_results = self.driver.find_element(By.CSS_SELECTOR, value=".css-1nvqadq")
        back_to_results.click()

        speeds = self.driver.find_elements(By.CSS_SELECTOR, value="h3")
        self.down = speeds[0].text
        self.up = speeds[1].text

    def tweet_at_provider(self):
        self.driver.get(URL)
        time.sleep(2)
        self.driver.find_element(By.CLASS_NAME, value="y-login-link").click()
        time.sleep(2)
        self.driver.find_element(By.ID, value="email").send_keys(EMAIL)
        password = self.driver.find_element(By.ID, value="password")
        password.send_keys(PASSWORD)
        password.send_keys(Keys.ENTER)

        time.sleep(3)
        tweet_compose = self.driver.find_element(By.CSS_SELECTOR, value="div[aria-label='Post text']")
        tweet = f"Hey Internet Provider, why is my speed {self.down}down/{self.up}up when I pay for {PROMISED_DOWN}down/{PROMISED_UP}up?"
        tweet_compose.send_keys(tweet)

        time.sleep(2)
        tweet_button = self.driver.find_element(By.ID, value="post-btn")
        tweet_button.click()

        time.sleep(2)



bot = InternetSpeedTwitterBot()
bot.get_internet_speed()
bot.tweet_at_provider()
