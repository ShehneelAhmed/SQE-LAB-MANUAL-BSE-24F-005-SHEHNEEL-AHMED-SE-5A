# Task 03 — Timestamped Screenshot on Test Failure

Create a Selenium unittest program that:

1. Initializes Chrome WebDriver using `setUp()`.
2. Opens a website and performs a page title assertion.
3. Captures a screenshot automatically if the test fails.
4. Generates a unique filename using the current date and time.
5. Saves the screenshot as a PNG file.
6. Prints the screenshot filename.
7. Closes the browser using `tearDown()`.