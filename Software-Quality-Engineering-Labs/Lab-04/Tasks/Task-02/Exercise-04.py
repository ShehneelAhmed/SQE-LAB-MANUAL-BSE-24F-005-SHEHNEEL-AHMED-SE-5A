from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

wait = WebDriverWait(driver, 10)

driver.get("https://demoqa.com/alerts")

driver.find_element(By.ID, "confirmButton").click()

confirm = wait.until(EC.alert_is_present())

print("Confirmation Message:", confirm.text)

confirm.dismiss()

result = wait.until(
    EC.visibility_of_element_located((By.ID, "confirmResult"))
)

print("Page Result:", result.text)

driver.quit()