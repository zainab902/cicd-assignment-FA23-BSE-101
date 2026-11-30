import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

BASE_URL = os.getenv("BASE_URL", "http://localhost:8080")
RESULTS_DIR = "results"


@pytest.fixture
def driver():
    options = Options()
    options.binary_location = "/usr/bin/chromium"
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1280,800")
    drv = webdriver.Chrome(service=Service("/usr/bin/chromedriver"), options=options)
    drv.get(BASE_URL)
    yield drv
    drv.quit()


def test_title(driver):
    assert "Zainab Sultan" in driver.title


def test_heading(driver):
    assert driver.find_element(By.ID, "heading").text == "Zainab Sultan"


def test_roll_number_visible(driver):
    assert "FA23-BSE-101" in driver.find_element(By.ID, "roll").text


def test_button_click(driver):
    driver.find_element(By.ID, "msg-btn").click()
    assert "Hello from Zainab Sultan" in driver.find_element(By.ID, "message").text
    os.makedirs(RESULTS_DIR, exist_ok=True)
    driver.save_screenshot(os.path.join(RESULTS_DIR, "button_click.png"))


def test_text_input(driver):
    driver.find_element(By.ID, "text-input").send_keys("cloud computing")
    driver.find_element(By.ID, "submit-btn").click()
    assert "cloud computing" in driver.find_element(By.ID, "output").text
