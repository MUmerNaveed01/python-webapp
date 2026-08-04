```groovy
pipeline {

    agent any

    environment {
        SCANNER_HOME = tool 'SonarScanner'

        TRIVY = 'C:\\trivy_0.73.0_windows-64bit\\trivy.exe'
        GRYPE = 'C:\\Users\\umerh\\AppData\\Local\\Microsoft\\WinGet\\Links\\grype.exe'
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

        stage('Trivy Scan') {
            steps {
                echo "Running Trivy Security Scan..."

                bat '''
                "%TRIVY%" --version
                "%TRIVY%" fs --severity HIGH,CRITICAL --format table . > trivy-report.txt
                '''

                archiveArtifacts artifacts: 'trivy-report.txt',
                    allowEmptyArchive: true
            }
        }

        stage('Grype Scan') {
            steps {
                echo "Running Grype Security Scan..."

                bat '''
                "%GRYPE%" version
                "%GRYPE%" dir:. -o table > grype-report.txt
                '''

                archiveArtifacts artifacts: 'grype-report.txt',
                    allowEmptyArchive: true
            }
        }

        stage('SonarQube Analysis') {
            steps {
                withSonarQubeEnv('SonarQube') {
                    bat "\"%SCANNER_HOME%\\bin\\sonar-scanner.bat\""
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

                    } else if (env.BRANCH_NAME == "staging") {

                        echo "Deploying to Staging Environment"

                        bat '''
                        if not exist Staging mkdir Staging
                        copy app.py Staging\\
                        '''

                    } else if (env.BRANCH_NAME == "main") {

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

                echo "Starting Flask Application..."

                bat '''
                start "" cmd /c "python app.py"
                '''

                bat 'ping 127.0.0.1 -n 11 > nul'
            }
        }

        stage('OWASP ZAP Scan') {

            when {
                branch 'dev'
            }

            steps {

                echo "Running OWASP ZAP Quick Scan..."

                bat '''
                cd /d "C:\\Program Files\\ZAP\\Zed Attack Proxy"

                java -Xmx512m -jar zap-2.17.0.jar ^
                -cmd ^
                -port 8090 ^
                -quickurl http://127.0.0.1:5000 ^
                -quickprogress ^
                -quickout "%WORKSPACE%\\zap-report.txt"
                '''
            }
        }

    }

    post {

        always {

            archiveArtifacts artifacts: 'trivy-report.txt',
                allowEmptyArchive: true

            archiveArtifacts artifacts: 'grype-report.txt',
                allowEmptyArchive: true

            archiveArtifacts artifacts: 'zap-report.txt',
                allowEmptyArchive: true

            echo "========================================"
            echo "Pipeline Finished"
            echo "========================================"
        }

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
    }
}
```
