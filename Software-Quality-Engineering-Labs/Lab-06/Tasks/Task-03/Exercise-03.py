import unittest
from selenium import webdriver
from datetime import datetime


class TimestampScreenshotTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()

    def test_page_title(self):
        try:
            self.driver.get("https://www.google.com")

            assert "Google" in self.driver.title

            print("Test passed.")

        except AssertionError:
            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

            filename = f"failure_{timestamp}.png"

            self.driver.save_screenshot(filename)

            print(f"Failure screenshot saved: {filename}")

            raise

    def tearDown(self):
        self.driver.quit()


if __name__ == "__main__":
    unittest.main()