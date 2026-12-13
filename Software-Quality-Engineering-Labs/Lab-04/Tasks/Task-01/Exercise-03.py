from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

wait = WebDriverWait(driver, 10)

driver.get("https://demoqa.com/alerts")

# Simple Alert
driver.find_element(By.ID, "alertButton").click()

alert = wait.until(EC.alert_is_present())

print("Simple Alert:", alert.text)
alert.accept()

# Confirmation Dialog
driver.find_element(By.ID, "confirmButton").click()

confirm = wait.until(EC.alert_is_present())

print("Confirmation Message:", confirm.text)
confirm.accept()

# Prompt Dialog
driver.find_element(By.ID, "promtButton").click()

prompt = wait.until(EC.alert_is_present())

print("Prompt Message:", prompt.text)
prompt.send_keys("Shehneel")
prompt.accept()

driver.quit()