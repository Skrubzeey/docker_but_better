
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
                echo 'Przygotowanie katalogu użytkownika...'
                sh '''
                    export HOME="$WORKSPACE/.home"
                    mkdir -p "$HOME"
                    export PATH="$HOME/.local/bin:$PATH"

                    echo "HOME=$HOME"
                    echo "PATH=$PATH"

                    echo 'Instalowanie uv...'
                    python -m pip install --user --no-cache-dir uv

                    echo 'Instalowanie zależności projektu...'
                    uv sync --locked --no-install-project

                    echo 'Sprawdzanie narzędzi...'
                    uv run pytest --version
                    uv run ruff --version
                '''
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
