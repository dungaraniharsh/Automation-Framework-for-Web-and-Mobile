import os, yaml
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

BASE = os.path.dirname(os.path.dirname(__file__))

def load_config():
    with open(os.path.join(BASE, 'config', 'config.yaml')) as f:
        return yaml.safe_load(f)

def create_selenium_driver(headless=True):
    opts = Options()
    if headless:
        opts.add_argument('--headless=new')
    opts.add_argument('--no-sandbox')
    opts.add_argument('--disable-dev-shm-usage')
    driver = webdriver.Chrome(options=opts)
    driver.set_window_size(1280, 800)
    return driver
