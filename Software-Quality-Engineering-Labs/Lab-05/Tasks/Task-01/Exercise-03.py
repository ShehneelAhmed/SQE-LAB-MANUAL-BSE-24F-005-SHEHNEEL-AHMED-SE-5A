from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://demoqa.com/dynamic-properties")

    wait = WebDriverWait(driver, 15)

    # Button becomes enabled after a delay
    enable_button = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )

    print("Enable After Button:", enable_button.text)
    enable_button.click()
    print("Enable After Button clicked successfully.")

    # Wait for color change element
    color_element = wait.until(
        EC.visibility_of_element_located((By.ID, "colorChange"))
    )

    print("Color Change Element:", color_element.text)

    # Wait for the hidden button to become visible
    visible_button = wait.until(
        EC.visibility_of_element_located((By.ID, "visibleAfter"))
    )

    print("Visible After Button:", visible_button.text)
    print("All dynamic elements handled successfully.")

finally:
    driver.quit()