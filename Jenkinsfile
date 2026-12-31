
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Checking out Smart Library project'
                checkout scm
            }
        }

        stage('Setup Python') {
            steps {
                sh '''
                    python3 --version
                    python3 -m venv venv
                    venv/bin/pip install --upgrade pip
                    venv/bin/pip install -r requirements.txt
                '''
            }
        }

        stage('Run Tests') {
            steps {
                sh '''
                    venv/bin/pytest -v
                '''
            }
        }
    }

    post {
        success {
            echo 'Smart Library CI Pipeline Successful!'
        }
        failure {
            echo 'Smart Library CI Pipeline Failed!'
        }
    }
}
