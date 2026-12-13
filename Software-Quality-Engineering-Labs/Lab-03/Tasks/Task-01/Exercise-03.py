from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

wait = WebDriverWait(driver, 15)

driver.get("https://demoqa.com/automation-practice-form")

first_name = wait.until(
    EC.visibility_of_element_located((By.ID, "firstName"))
)

last_name = driver.find_element(By.ID, "lastName")
email = driver.find_element(By.ID, "userEmail")
mobile = driver.find_element(By.ID, "userNumber")

first_name.send_keys("Shehneel")
last_name.send_keys("Ahmed")
email.send_keys("shehneel.ahmed@example.com")
mobile.send_keys("03001234567")

gender_label = driver.find_element(
    By.CSS_SELECTOR, 'label[for="gender-radio-1"]'
)

driver.execute_script(
    "arguments[0].scrollIntoView({block: 'center'});",
    gender_label
)

gender_label.click()

print("First name:", first_name.get_attribute("value"))
print("Last name:", last_name.get_attribute("value"))
print("Email:", email.get_attribute("value"))
print("Mobile:", mobile.get_attribute("value"))

print(
    "Male selected:",
    driver.find_element(By.ID, "gender-radio-1").is_selected()
)

driver.quit()