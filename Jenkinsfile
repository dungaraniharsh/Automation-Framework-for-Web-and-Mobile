pipeline {
  agent any
  environment {
    BROWSERSTACK_USERNAME = credentials('browserstack-username')
    BROWSERSTACK_ACCESS_KEY = credentials('browserstack-access-key')
  }
  stages {
    stage('Checkout') { steps { checkout scm } }
    stage('Setup') {
      steps {
        sh 'python3 -m venv venv || true'
        sh '. venv/bin/activate && pip install -r requirements.txt'
      }
    }
    stage('Run Unit + UI Tests') {
      steps {
        sh 'pytest tests/web tests/playwright tests/mobile --maxfail=1 --dist=loadfile || true'
      }
    }
    stage('Run Load Tests') {
      steps {
        sh 'locust -f performance/locustfile.py --headless -u 50 -r 5 --run-time 1m --host https://api.example.com'
      }
    }
    stage('Archive Reports') {
      steps {
        archiveArtifacts artifacts: 'reports/**', fingerprint: true
      }
    }
  }
}
