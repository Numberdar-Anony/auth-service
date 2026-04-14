pipeline {
    agent any
    environment {
        IMAGE_NAME = "localhost:5000/auth-service"
        IMAGE_TAG = "latest"
    }
    stages {
        stage('Build') {
            steps {
                sh 'docker build -t ${IMAGE_NAME}:${IMAGE_TAG} .'
            }
        }
        stage('Push') {
            steps {
                sh 'docker push ${IMAGE_NAME}:${IMAGE_TAG}'
            }
        }
    }
}