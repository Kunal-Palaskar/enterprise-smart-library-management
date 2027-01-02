
pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
    }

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

        stage('Build Docker Image') {
            steps {
                sh '''
                    docker build \
                      -t smart-library:1.0 \
                      -t smart-library:${BUILD_NUMBER} .
                '''
            }
        }

        stage('Deploy Docker Container') {
            steps {
                sh '''
                    docker rm -f smart-library || true

                    docker run -d \
                        --name smart-library \
                        -p 5001:5000 \
                        -v smart-library-data:/data \
                        --restart unless-stopped \
                        smart-library:1.0

                    sleep 5
                    curl --fail http://127.0.0.1:5001/api/health
                '''
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                sh '''
                    sudo /usr/local/sbin/deploy-smart-library-k8s ${BUILD_NUMBER}
                '''
            }
        }
    }

    post {
        success {
            echo 'Smart Library CI/CD and Kubernetes deployment completed successfully!'
        }
        failure {
            echo 'Pipeline failed. Check the stage logs.'
        }
    }
}
