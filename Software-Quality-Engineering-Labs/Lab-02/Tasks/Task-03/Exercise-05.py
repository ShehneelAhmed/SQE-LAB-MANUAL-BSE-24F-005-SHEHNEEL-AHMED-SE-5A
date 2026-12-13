from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.w3schools.com/html/html_forms.asp")

text_inputs = driver.find_elements(By.CSS_SELECTOR, 'input[type="text"]')

print("Total text input elements:", len(text_inputs))

for index, element in enumerate(text_inputs, start=1):
    print(
        "Input", index,
        "| ID:", element.get_attribute("id"),
        "| Name:", element.get_attribute("name"),
        "| Placeholder:", element.get_attribute("placeholder")
    )

driver.quit()
