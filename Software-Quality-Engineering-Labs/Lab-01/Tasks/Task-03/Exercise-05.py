
from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.maximize_window()

# Open Website
driver.get("https://www.python.org")
time.sleep(2)

# Store title before refresh
title_before = driver.title

print("Title Before Refresh:", title_before)

# Refresh Website
driver.refresh()
time.sleep(2)

# Store title after refresh
title_after = driver.title

print("Title After Refresh:", title_after)

# Compare Both Titles
if title_before == title_after:
    print("Result: Page title remained the same.")
else:
    print("Result: Page title changed.")

# Close Browser
driver.quit()
