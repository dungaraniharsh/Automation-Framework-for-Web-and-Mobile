import os, yaml
from appium import webdriver

BASE = os.path.dirname(os.path.dirname(__file__))

def load_config():
    with open(os.path.join(BASE, 'config', 'config.yaml')) as f:
        return yaml.safe_load(f)

def create_appium_driver(platform='Android'):
    cfg = load_config()
    local = cfg['local']
    desired = {
        'platformName': platform,
        'deviceName': 'emulator-5554',
        # add app, automationName etc.
    }
    return webdriver.Remote(local['appium_server'], desired)
