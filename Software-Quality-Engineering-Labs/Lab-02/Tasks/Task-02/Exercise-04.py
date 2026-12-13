from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/login")

username_by_id = driver.find_element(By.ID, "username")
print("Username field found using ID locator.")

username_by_name = driver.find_element(By.NAME, "username")
print("Username field found using NAME locator.")

username_by_css = driver.find_element(By.CSS_SELECTOR, 'input#username')
print("Username field found using CSS_SELECTOR locator.")

driver.quit()
