pipeline {
    agent any
    
    stages {
        stage('Clone Code') {
            steps {
                echo "Cloning code from GitHub..."
                git url: "https://github.com/Adithi456/flask-app-pipeline.git", branch: "main"
            }
        }
        
        stage('Build Docker Image') {
            steps {
                echo "Building Docker image..."
                sh 'docker build -t flask-app:v1.0 .'
            }
        }

        stage('Run Container') {
            steps {
                echo "Running Flask container..."
                sh 'docker run -d -p 5000:5000 --name flask-app flask-app:v1.0'
            }
        }
    }
}

