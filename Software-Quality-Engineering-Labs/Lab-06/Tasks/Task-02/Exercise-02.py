from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://www.python.org")

    driver.maximize_window()

    header = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "touchnav-wrapper"))
    )

    header.screenshot("header_screenshot.png")

    print("Header screenshot saved: header_screenshot.png")

finally:
    driver.quit()