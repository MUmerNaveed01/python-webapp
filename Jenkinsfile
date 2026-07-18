pipeline {

    agent any

    stages {

        stage('Checkout') {
            steps {
                git branch: 'main',
                url: 'https://github.com/MUmerNaveed01/python-webapp'
            }
        }


        stage('Install Dependencies') {
            steps {
                bat 'python -m pip install --upgrade pip'
                bat 'pip install -r requirements.txt'
            }
        }


        stage('Run Tests') {
            steps {
                bat 'pytest'
            }
        }


        stage('Build') {
            steps {
                bat 'echo Building Flask Application'
            }
        }


        stage('Deploy Dev') {
            steps {
                bat '''
                if not exist dev mkdir dev
                copy app.py dev\\
                '''
            }
        }


        stage('Deploy Staging') {
            steps {
                bat '''
                if not exist staging mkdir staging
                copy app.py staging\\
                '''
            }
        }


        stage('Deploy Production') {
            steps {
                input message: 'Deploy to Production?', ok: 'Proceed'

                bat '''
                if not exist production mkdir production
                copy app.py production\\
                '''
            }
        }


        stage('Run Application') {
            steps {
                bat 'start python app.py'
            }
        }

    }


    post {

        success {
            echo 'Pipeline Completed Successfully ✅'
        }

        failure {
            echo 'Pipeline Failed ❌'
        }

    }
}