from selenium import webdriver
import time

driver = webdriver.Chrome()

try:
    driver.get("https://www.wikipedia.org")
    driver.maximize_window()

    time.sleep(2)

    driver.save_screenshot("wikipedia_screenshot.png")

    print("Screenshot saved.")

    screenshot_b64 = driver.get_screenshot_as_base64()
    screenshot_bytes = driver.get_screenshot_as_png()

    print("Base64 characters:", len(screenshot_b64))
    print("PNG bytes:", len(screenshot_bytes))

finally:
    driver.quit()