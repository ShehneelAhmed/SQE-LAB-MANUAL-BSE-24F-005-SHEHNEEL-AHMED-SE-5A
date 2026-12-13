from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

wait = WebDriverWait(driver, 15)

driver.get("https://demoqa.com/radio-button")

yes_label = wait.until(
    EC.element_to_be_clickable(
        (By.CSS_SELECTOR, 'label[for="yesRadio"]')
    )
)

driver.execute_script(
    "arguments[0].scrollIntoView({block: 'center'});",
    yes_label
)

yes_label.click()

yes_radio = driver.find_element(By.ID, "yesRadio")

impressive_label = driver.find_element(
    By.CSS_SELECTOR, 'label[for="impressiveRadio"]'
)

impressive_label.click()

impressive_radio = driver.find_element(
    By.ID, "impressiveRadio"
)

print(
    "Yes radio selected:",
    yes_radio.is_selected()
)

print(
    "Impressive radio selected:",
    impressive_radio.is_selected()
)

print(
    "Only one option is selected:",
    yes_radio.is_selected() != impressive_radio.is_selected()
)

driver.quit()