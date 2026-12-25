pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo "Current workspace: ${env.WORKSPACE}"
                sh 'ls -la'
            }
        }

        stage('Environment Info') {
            steps {
                sh '''
                    uname -a
                    git --version
                '''
            }
        }

        stage('Hello Pipeline') {
            steps {
                echo "Day 1/2 Jenkins Pipeline succeeded! Build #${env.BUILD_NUMBER}"
            }
        }
    }

    post {
        always {
            echo "Pipeline finished with status: ${currentBuild.currentResult}"
        }
    }
}
