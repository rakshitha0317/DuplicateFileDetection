
pipeline {
    agent any

    stages {

        stage('Checkout Code') {
            steps {
                echo 'GitHub source code retrieved'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat '"C:\\Users\\raksh\\AppData\\Local\\Python\\bin\\python.exe" -m pip install -r requirements.txt'
            }
        }

        stage('Automated Testing') {
            steps {
                bat '"C:\\Users\\raksh\\AppData\\Local\\Python\\bin\\python.exe" -m pytest -v'
            }
        }

        stage('Build Docker Image') {
            steps {
                bat '"C:\\Users\\raksh\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker.exe" build -t duplicate-file-detection:latest .'
            }
        }

        stage('Deploy Application') {
            steps {
                bat '"C:\\Users\\raksh\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker.exe" run --rm -v "%WORKSPACE%/sample_data:/data:ro" duplicate-file-detection:latest /data'
            }
        }
    }

    post {
        success {
            echo 'Complete CI/CD Pipeline Successful!'
        }

        failure {
            echo 'CI/CD Pipeline Failed!'
        }
    }
}
