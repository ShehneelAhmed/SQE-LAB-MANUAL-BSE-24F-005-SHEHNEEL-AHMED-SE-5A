from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.w3schools.com/html/html_tables.asp")

cell = driver.find_element(By.XPATH, '(//table//tr)[3]/td[2]')
print("Text in the 2nd cell of the 3rd row:", cell.text)

driver.quit()
