
pipeline {
    agent {
        docker {
            image 'skrubzeey/diabetes-pipeline:latest'
        }
    }

    environment {
        HOME = "${WORKSPACE}/.home"
        PYTHONUSERBASE = "${WORKSPACE}/.home/.local"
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
                sh 'python -m uv sync --locked --no-install-project'

                echo 'Sprawdzanie narzędzi...'
                sh 'python -m uv run pytest --version'
                sh 'python -m uv run ruff --version'
            }
        }

        stage('Lint') {
            steps {
                echo 'Sprawdzanie formatowania kodu...'
                sh 'python -m uv run ruff format --check .'

                echo 'Sprawdzanie jakości kodu...'
                sh 'python -m uv run ruff check .'
            }
        }

        stage('Test') {
            steps {
                echo 'Uruchamianie testów jednostkowych...'
                sh 'python -m uv run pytest -v'
            }
        }

        stage('Train model') {
            steps {
                echo 'Przygotowanie katalogu na model...'
                sh 'mkdir -p models'

                echo 'Trenowanie modelu...'
                sh '''
                    DATA_PATH="$WORKSPACE/data" \
                    MODEL_DIR="$WORKSPACE/models" \
                    TEST_SIZE=0.2 \
                    RANDOM_SEED=42 \
                    python -m uv run python train.py
                '''

                echo 'Przygotowanie artefaktu model.pkl...'
                sh 'cp models/pipeline.pkl models/model.pkl'
            }
        }
    }

    post {
        success {
            archiveArtifacts artifacts: 'models/model.pkl',
                             fingerprint: true
        }
    }
}
