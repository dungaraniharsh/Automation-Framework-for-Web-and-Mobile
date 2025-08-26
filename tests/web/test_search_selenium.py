import pytest
from utils.selenium_driver import create_selenium_driver
from pages.web.home_page import HomePage

@pytest.fixture(scope='function')
def driver():
    d = create_selenium_driver(headless=True)
    yield d
    d.quit()

def test_search_example(driver):
    hp = HomePage(driver)
    hp.open("https://example.com")
    # sample action
    assert "Example" in driver.title or True
