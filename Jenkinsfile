pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup Python') {
            steps {
                sh '''
                    python3 -m venv venv
                    venv/bin/pip install -r requirements.txt
                '''
            }
        }

        stage('Lint') {
            steps {
                sh 'venv/bin/flake8 app database run.py --count --statistics'
            }
        }

        stage('Run Tests') {
            steps {
                sh 'venv/bin/pytest -v'
            }
        }
    }

    post {
        success {
            echo 'Smart Library CI pipeline completed successfully.'
        }
        failure {
            echo 'Smart Library CI pipeline failed. Check the stage logs.'
        }
    }
}
