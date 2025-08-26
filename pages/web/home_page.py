from selenium.webdriver.common.by import By

class HomePage:
    SEARCH_INPUT = (By.NAME, "q")
    def __init__(self, driver):
        self.driver = driver
    def open(self, url):
        self.driver.get(url)
    def search(self, text):
        el = self.driver.find_element(*self.SEARCH_INPUT)
        el.clear()
        el.send_keys(text)
        el.submit()
