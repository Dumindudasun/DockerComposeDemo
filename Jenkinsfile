pipeline {
    agent any

    stages {
        stage('Clone Repository') {
            steps {
                git 'https://github.com/<your-username>/jenkins-compose-demo.git'
            }
        }

        stage('Build and Deploy with Docker Compose') {
            steps {
                echo "Starting multi-container app..."
                bat 'docker-compose up -d --build'
            }
        }

        stage('Verify Services') {
            steps {
                echo "Checking running containers..."
                bat 'docker ps'
            }
        }

        stage('Test Application') {
            steps {
                echo "Testing Flask app response..."
                bat 'curl http://localhost:5000'
            }
        }
    }

    post {
        always {
            echo "Cleaning up containers..."
            bat 'docker-compose down'
        }
    }
}
