pipeline {
    agent {
        docker {
            image 'skrubzeey/diabetes-pipeline:latest'
            args '-v $WORKSPACE/data:/app/data -v $WORKSPACE/models:/app/models'
        }
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build') {
            steps {
                echo 'Build stage - przygotowanie projektu'
                sh 'python --version'
                sh 'pwd'
            }
        }
    }
}
