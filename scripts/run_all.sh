#!/bin/bash
set -e
echo "Running pytest suite..."
pytest -q --maxfail=1 --alluredir=reports/allure || true
echo "Running locust headless (small)..."
locust -f performance/locustfile.py --headless -u 20 -r 5 --run-time 30s --host https://api.example.com || true
echo "Done. Reports are in reports/"
