
from selenium import webdriver
import time

driver = webdriver.Chrome()

# Maximize browser window
driver.maximize_window()

# Open first website
driver.get("https://www.google.com")
time.sleep(2)

print("First Website:")
print("Title:", driver.title)
print("URL:", driver.current_url)

# Open second website
driver.get("https://www.python.org")
time.sleep(2)

print("\nSecond Website:")
print("Title:", driver.title)
print("URL:", driver.current_url)

# Go back to first website
driver.back()
time.sleep(2)

print("\nAfter Back:")
print("Title:", driver.title)

# Go forward to second website
driver.forward()
time.sleep(2)

print("\nAfter Forward:")
print("Title:", driver.title)

# Refresh current page
driver.refresh()
time.sleep(2)

print("\nAfter Refresh:")
print("Title:", driver.title)

# Close browser
driver.quit()
