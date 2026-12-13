from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Implicit Wait Test
driver1 = webdriver.Chrome()
driver1.maximize_window()

try:
    driver1.implicitly_wait(10)

    driver1.get("https://the-internet.herokuapp.com/dynamic_loading/1")

    driver1.find_element(By.TAG_NAME, "button").click()

    start_time = time.time()

    element = driver1.find_element(
        By.CSS_SELECTOR, "#finish h4"
    )

    implicit_time = time.time() - start_time

    print("Implicit Wait Result:", element.text)
    print("Implicit Wait Time:", round(implicit_time, 2), "seconds")

finally:
    driver1.quit()


# Explicit Wait Test
driver2 = webdriver.Chrome()
driver2.maximize_window()

try:
    driver2.get("https://the-internet.herokuapp.com/dynamic_loading/1")

    driver2.find_element(By.TAG_NAME, "button").click()

    wait = WebDriverWait(driver2, 10)

    start_time = time.time()

    element = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "#finish h4")
        )
    )

    explicit_time = time.time() - start_time

    print("\nExplicit Wait Result:", element.text)
    print("Explicit Wait Time:", round(explicit_time, 2), "seconds")

finally:
    driver2.quit()