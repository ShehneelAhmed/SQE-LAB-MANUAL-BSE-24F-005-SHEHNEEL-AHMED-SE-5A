from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

wait = WebDriverWait(driver, 10)

driver.get("https://demoqa.com/alerts")

# First time: Accept confirmation
driver.find_element(By.ID, "confirmButton").click()

alert = wait.until(EC.alert_is_present())

print("Confirmation Message:", alert.text)

alert.accept()

accept_result = wait.until(
    EC.visibility_of_element_located((By.ID, "confirmResult"))
)

print("After Accept:", accept_result.text)

# Second time: Dismiss confirmation
driver.find_element(By.ID, "confirmButton").click()

alert = wait.until(EC.alert_is_present())

print("Confirmation Message:", alert.text)

alert.dismiss()

dismiss_result = wait.until(
    EC.visibility_of_element_located((By.ID, "confirmResult"))
)

print("After Dismiss:", dismiss_result.text)

driver.quit()