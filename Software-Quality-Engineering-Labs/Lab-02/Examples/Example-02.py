from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/login")

# XPath using an attribute
username = driver.find_element(By.XPATH, '//input[@id="username"]')
print("Found by XPath attribute:", username.get_attribute("id"))

# XPath using a parent-child relationship
form_input = driver.find_element(By.XPATH, '//form//input[@name="username"]')
print("Found by XPath parent-child:", form_input.get_attribute("name"))

driver.quit()
