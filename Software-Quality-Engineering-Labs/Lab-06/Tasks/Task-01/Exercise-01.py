from selenium import webdriver
import time

driver = webdriver.Chrome()

websites = [
    "https://www.google.com",
    "https://www.wikipedia.org",
    "https://www.python.org"
]

try:
    driver.maximize_window()

    for index, website in enumerate(websites, start=1):
        driver.get(website)

        time.sleep(2)

        filename = f"website_{index}.png"

        driver.save_screenshot(filename)

        print(f"Screenshot saved: {filename}")

finally:
    driver.quit()