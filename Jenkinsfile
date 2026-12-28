pipeline {
    agent {
        docker {
            image 'skrubzeey/diabetes-pipeline:latest'
        }
    }

    parameters {
        string(
            name: 'EPOCHS',
            defaultValue: '10',
            description: 'Maksymalna liczba iteracji treningu modelu'
        )
    }

    environment {
        HOME = "${WORKSPACE}/.home"
        PYTHONUSERBASE = "${WORKSPACE}/.home/.local"
        MIN_ACCURACY = '1.10'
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

        stage('Data prep') {
            steps {
                echo 'Przygotowanie i podział danych...'
                sh '''
                    DATA_PATH="$WORKSPACE/data" \
                    TEST_SIZE=0.2 \
                    RANDOM_SEED=42 \
                    python -m uv run python prepare_data.py
                '''
            }
        }

        stage('Train') {
            steps {
                echo 'Przygotowanie katalogu na model...'
                sh 'mkdir -p models'

                echo "Trenowanie modelu z parametrem EPOCHS=${params.EPOCHS}..."
                sh """
                    DATA_PATH="$WORKSPACE/prepared_data" \
                    MODEL_DIR="$WORKSPACE/models" \
                    python -m uv run python train.py --epochs "${params.EPOCHS}"
                """

                echo 'Przygotowanie artefaktu model.pkl...'
                sh 'cp models/pipeline.pkl models/model.pkl'
            }
        }

        stage('Evaluate') {
            steps {
                echo "Ewaluacja modelu z minimalnym progiem ${MIN_ACCURACY}..."
                sh '''
                    MODEL_DIR="$WORKSPACE/models" \
                    python -m uv run python evaluate.py --min-accuracy "$MIN_ACCURACY"
                '''
            }
        }
    }

    post {
        success {
            archiveArtifacts artifacts: 'models/model.pkl, metrics.json',
                             fingerprint: true
        }
    }
}
