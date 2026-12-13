from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

wait = WebDriverWait(driver, 10)

driver.get("https://demoqa.com/alerts")

name = "Shehneel"

driver.find_element(By.ID, "promtButton").click()

prompt = wait.until(EC.alert_is_present())

print("Prompt Message:", prompt.text)

prompt.send_keys(name)
prompt.accept()

result = wait.until(
    EC.visibility_of_element_located((By.ID, "promptResult"))
)

print("Response Text:", result.text)

if name in result.text:
    print("Verification: Name found successfully.")
else:
    print("Verification: Name not found.")

driver.quit()