from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://the-internet.herokuapp.com/dropdown")

dropdown_element = driver.find_element(By.ID, "dropdown")

dropdown = Select(dropdown_element)

dropdown.select_by_visible_text("Option 1")

print(
    "Selected by visible text:",
    dropdown.first_selected_option.text
)

dropdown.select_by_index(2)

print(
    "Selected by index:",
    dropdown.first_selected_option.text
)

dropdown.select_by_value("1")

print(
    "Selected by value:",
    dropdown.first_selected_option.text
)

driver.quit()