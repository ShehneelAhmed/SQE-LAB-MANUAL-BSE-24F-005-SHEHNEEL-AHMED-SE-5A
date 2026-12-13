from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://the-internet.herokuapp.com/checkboxes")

checkbox = driver.find_elements(
    By.CSS_SELECTOR, 'input[type="checkbox"]'
)[0]

initial_state = checkbox.is_selected()

print("Initial checkbox state:", initial_state)

checkbox.click()

after_first_click = checkbox.is_selected()

print("After first click:", after_first_click)

checkbox.click()

after_second_click = checkbox.is_selected()

print("After second click:", after_second_click)

print(
    "Returned to original state:",
    after_second_click == initial_state
)

driver.quit()