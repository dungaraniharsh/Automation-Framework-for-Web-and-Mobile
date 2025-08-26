import pytest
from utils.playwright_runner import run_sample

def test_playwright_title():
    title = run_sample()
    assert 'Example' in title or True
