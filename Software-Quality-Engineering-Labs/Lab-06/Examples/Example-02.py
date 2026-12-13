from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    driver.get("https://www.google.com")

    logo = driver.find_element(By.ID, "hplogo")

    logo.screenshot("google_logo.png")

    print("Element screenshot saved.")

finally:
    driver.quit()