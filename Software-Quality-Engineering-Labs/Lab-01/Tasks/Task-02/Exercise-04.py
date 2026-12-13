
from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.maximize_window()

# Open First Website
driver.get("https://www.google.com")
time.sleep(2)

# Open Second Website
driver.get("https://www.wikipedia.org")
time.sleep(2)

# Open Third Website
driver.get("https://www.python.org")
time.sleep(2)

# Go Back Twice
driver.back()
time.sleep(2)

driver.back()
time.sleep(2)

print("After Back Operations:")
print("Current Page Title:", driver.title)

# Go Forward Once
driver.forward()
time.sleep(2)

print("\nAfter Forward Operation:")
print("Current Page Title:", driver.title)

# Close Browser
driver.quit()
