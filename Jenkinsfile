pipeline {

    agent any

    environment {
        SCANNER_HOME = tool 'SonarScanner'
    }

    stages {

        stage('Checkout Source Code') {
            steps {
                checkout scm
            }
        }

        stage('Display Branch') {
            steps {
                echo "Building Branch: ${env.BRANCH_NAME}"
            }
        }

        stage('Install Python Dependencies') {
            steps {
                bat 'python -m pip install --upgrade pip'
                bat 'pip install -r requirements.txt'
            }
        }

        stage('Run Unit Tests') {
            steps {
                bat 'pytest'
            }
        }

        stage('SonarQube Analysis') {
            steps {
                withSonarQubeEnv('SonarQube') {
                    bat "\"%SCANNER_HOME%\\bin\\sonar-scanner.bat\""
                }
            }
        }

        stage('Quality Gate') {
            steps {
                timeout(time: 10, unit: 'MINUTES') {
                    waitForQualityGate abortPipeline: true
                }
            }
        }

        stage('Build Application') {
            steps {
                bat 'echo Building Python Flask Application...'
            }
        }

        stage('Deploy') {
            steps {
                script {

                    if (env.BRANCH_NAME == "dev") {

                        echo "Deploying to Development Environment"

                        bat '''
                        if not exist Dev mkdir Dev
                        copy app.py Dev\\
                        '''

                    }

                    else if (env.BRANCH_NAME == "staging") {

                        echo "Deploying to Staging Environment"

                        bat '''
                        if not exist Staging mkdir Staging
                        copy app.py Staging\\
                        '''

                    }

                    else if (env.BRANCH_NAME == "main") {

                        input(
                            message: 'Deploy to Production?',
                            ok: 'Deploy'
                        )

                        echo "Deploying to Production Environment"

                        bat '''
                        if not exist Production mkdir Production
                        copy app.py Production\\
                        '''
                    }

                }
            }
        }

        stage('Run Flask Application') {
            when {
                branch 'dev'
            }

            steps {
                bat 'start python app.py'
            }
        }

    }

    post {

        success {
            echo "========================================"
            echo "Pipeline Executed Successfully"
            echo "========================================"
        }

        failure {
            echo "========================================"
            echo "Pipeline Failed"
            echo "========================================"
        }

        always {
            echo "Pipeline Finished"
        }

    }

}