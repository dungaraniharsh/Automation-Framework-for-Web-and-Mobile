import pytest
from utils.appium_driver import create_appium_driver
import time

@pytest.fixture(scope='function')
def driver():
    d = create_appium_driver('Android')
    yield d
    try:
        d.quit()
    except:
        pass

def test_mobile_sample(driver):
    # placeholder - replace with real interactions
    assert True
