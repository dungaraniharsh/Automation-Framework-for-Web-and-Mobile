# Architecture
- Test runners (pytest/locust/maven) -> CI (Jenkins/GitHub Actions) -> Reports (Allure, pytest-html, Locust) -> Grafana (visualize metrics)
- BrowserStack for device farm (20+ devices) integration via BrowserStack SDK and CI credentials.
