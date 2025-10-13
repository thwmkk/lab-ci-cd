pipeline {
    agent any
    
    stages {
        stage('Checkout Code') {
            steps {
                checkout scm
                bat 'echo "CI: Code cloned from ${env.BRANCH_NAME}"'
            }
        }
        
        stage('Install Dependencies') {
            steps {
                bat 'echo "Installing dependencies..."'
                bat 'C:\\Users\\soph\\AppData\\Local\\Programs\\Python\\Python39\\Scripts\\pip.exe install flask pytest'
                bat 'echo "Dependencies installed successfully"'
            }
        }
        
        stage('Run Tests') {
            steps {
                bat 'echo "Running tests..."'
                bat 'C:\\Users\\soph\\AppData\\Local\\Programs\\Python\\Python39\\python.exe -m pytest test_app.py -v --tb=short'
                bat 'echo "Tests completed"'
            }
        }
    }
    
    post {
        always {
            bat 'echo "CI Pipeline completed for ${env.BRANCH_NAME}"'
        }
        success {
            bat 'echo "CI SUCCESS: All tests passed!"'
        }
        failure {
            bat 'echo "CI FAILED: Tests or build failed"'
        }
    }
}