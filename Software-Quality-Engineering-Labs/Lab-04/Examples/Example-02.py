from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://demoqa.com/alerts")

driver.find_element(By.ID, "confirmButton").click()

confirm = WebDriverWait(driver, 10).until(
    EC.alert_is_present()
)

print("Confirmation Message:", confirm.text)
confirm.dismiss()

driver.find_element(By.ID, "promtButton").click()

prompt = WebDriverWait(driver, 10).until(
    EC.alert_is_present()
)

print("Prompt Message:", prompt.text)

prompt.send_keys("Ali")
prompt.accept()

driver.quit()