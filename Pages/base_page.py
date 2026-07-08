from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, page):
        self.page = page
        self.wait = WebDriverWait(self.page, 20)  # Wait for a maximum of 20 seconds

    def wait_for_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))