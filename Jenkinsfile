
pipeline {
    agent {
        docker {
            image 'skrubzeey/diabetes-pipeline:latest'
        }
    }

    environment {
        HOME = "${WORKSPACE}/.home"
        PATH = "${WORKSPACE}/.home/.local/bin:${PATH}"
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build') {
            steps {
                echo 'Przygotowanie katalogu użytkownika...'
                sh 'mkdir -p "$HOME"'

                echo 'Instalowanie uv...'
                sh 'python -m pip install --user --no-cache-dir uv'

                echo 'Instalowanie zależności projektu...'
                sh 'uv sync --locked --no-install-project'

                echo 'Sprawdzanie narzędzi...'
                sh 'uv run pytest --version'
                sh 'uv run ruff --version'
            }
        }

        stage('Lint') {
            steps {
                echo 'Sprawdzanie formatowania kodu...'
                sh 'uv run ruff format --check .'

                echo 'Sprawdzanie jakości kodu...'
                sh 'uv run ruff check .'
            }
        }

        stage('Test') {
            steps {
                echo 'Uruchamianie testów jednostkowych...'
                sh 'uv run pytest -v'
            }
        }
    }
}
