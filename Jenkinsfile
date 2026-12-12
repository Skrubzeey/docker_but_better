
pipeline {
    agent {
        docker {
            image 'skrubzeey/diabetes-pipeline:latest'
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
                echo 'Instalowanie uv...'
                sh 'python -m pip install --no-cache-dir uv'

                echo 'Instalowanie zależności projektu...'
                sh 'uv sync --locked --no-install-project'

                sh 'uv run pytest --version'
                sh 'uv run ruff --version'
            }
        }

        stage('Lint') {
            steps {
                sh 'uv run ruff format --check .'
                sh 'uv run ruff check .'
            }
        }

        stage('Test') {
            steps {
                sh 'uv run pytest -v'
            }
        }
    }
}
