# Performance & Automation Framework for Web and Mobile
Enterprise-grade unified automation framework combining UI, API, and performance testing.

Tech stack:
- Python: Selenium, Playwright, Appium, Pytest
- Performance: Locust (Python) for load/stress tests
- Java (module): REST Assured (API tests, sample)
- CI: Jenkinsfile + GitHub Actions workflow
- Reporting: Allure, pytest-html, Locust reports, Grafana dashboard placeholders
- Cloud device grid: BrowserStack integration for 20+ real devices (sample configs)

This repo is a scaffold — replace sample apps, credentials and device/app IDs with your real values.


## Sample Metrics & Dashboards
- Locust can emit metrics to InfluxDB -> Grafana. (placeholder)
- A sample Grafana dashboard JSON should be imported to show response time percentiles.

## How to run (local)
- Install dependencies (see requirements.txt)
- Run Selenium tests: `pytest tests/web -q`
- Run Playwright test: `pytest tests/playwright -q`
- Run Appium mobile tests: start Appium server, then `pytest tests/mobile -q`
- Run Locust: `locust -f performance/locustfile.py --headless -u 50 -r 5 --run-time 1m --host https://api.example.com`
