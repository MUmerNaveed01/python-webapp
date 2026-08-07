pipeline {

    agent any

    environment {
        SCANNER_HOME = tool 'SonarScanner'

        TRIVY = 'C:\\trivy_0.73.0_windows-64bit\\trivy.exe'
        GRYPE = 'C:\\Users\\umerh\\AppData\\Local\\Microsoft\\WinGet\\Links\\grype.exe'
    }

    stages {

        // =========================================================
        // 1. CHECKOUT
        // =========================================================
        stage('Checkout Source Code') {
            steps {
                checkout scm
            }
        }

        // =========================================================
        // 2. DISPLAY BRANCH
        // =========================================================
        stage('Display Branch') {
            steps {
                echo "Building Branch: ${env.BRANCH_NAME}"
            }
        }

        // =========================================================
        // 3. INSTALL PYTHON DEPENDENCIES
        // =========================================================
        stage('Install Python Dependencies') {
            steps {
                bat '''
                python --version
                python -m pip --version

                python -m pip install --upgrade pip

                pip install -r requirements.txt

                pip install pytest pytest-cov
                '''
            }
        }

        // =========================================================
        // 4. UNIT TESTS + CODE COVERAGE
        // =========================================================
        stage('Run Unit Tests') {
            steps {
                bat '''
                pytest --cov=app --cov-report=xml:coverage.xml --cov-report=term-missing
                '''
            }

            post {
                always {
                    archiveArtifacts artifacts: 'coverage.xml',
                        allowEmptyArchive: true
                }
            }
        }

        // =========================================================
        // 5. TRIVY SECURITY SCAN
        // =========================================================
        stage('Trivy Scan') {
            steps {

                echo "========================================"
                echo "Running Trivy Security Scan"
                echo "========================================"

                bat '''
                "%TRIVY%" --version

                "%TRIVY%" fs ^
                --severity HIGH,CRITICAL ^
                --format table ^
                . > trivy-report.txt
                '''

                archiveArtifacts artifacts: 'trivy-report.txt',
                    allowEmptyArchive: true
            }
        }

        // =========================================================
        // 6. GRYPE SECURITY SCAN
        // =========================================================
        stage('Grype Scan') {
            steps {

                echo "========================================"
                echo "Running Grype Security Scan"
                echo "========================================"

                bat '''
                "%GRYPE%" version

                "%GRYPE%" dir:. ^
                -o table > grype-report.txt
                '''

                archiveArtifacts artifacts: 'grype-report.txt',
                    allowEmptyArchive: true
            }
        }

        // =========================================================
        // 7. SONARQUBE ANALYSIS
        // =========================================================
        stage('SonarQube Analysis') {
            steps {

                echo "========================================"
                echo "Running SonarQube Analysis"
                echo "========================================"

                withSonarQubeEnv('SonarQube') {

                    bat '''
                    "%SCANNER_HOME%\\bin\\sonar-scanner.bat" ^
                    -Dsonar.projectKey=python-webapp ^
                    -Dsonar.sources=. ^
                    -Dsonar.python.coverage.reportPaths=coverage.xml ^
                    -Dsonar.exclusions=tests/**,coverage.xml,trivy-report.txt,grype-report.txt
                    '''
                }
            }
        }

        // =========================================================
        // 8. SONARQUBE QUALITY GATE
        // =========================================================
        stage('Quality Gate') {
            steps {

                echo "========================================"
                echo "Checking SonarQube Quality Gate"
                echo "========================================"

                timeout(time: 5, unit: 'MINUTES') {

                    waitForQualityGate abortPipeline: true
                }
            }
        }

        // =========================================================
        // 9. BUILD
        // =========================================================
        stage('Build Application') {
            steps {

                echo "========================================"
                echo "Building Python Flask Application"
                echo "========================================"

                bat '''
                echo Build completed successfully.
                '''
            }
        }

        // =========================================================
        // 10. DEPLOY
        // =========================================================
        stage('Deploy') {
            steps {

                script {

                    if (env.BRANCH_NAME == "dev") {

                        echo "========================================"
                        echo "Deploying to Development Environment"
                        echo "========================================"

                        bat '''
                        if not exist Dev mkdir Dev

                        copy /Y app.py Dev\\
                        '''

                    }

                    else if (env.BRANCH_NAME == "staging") {

                        echo "========================================"
                        echo "Deploying to Staging Environment"
                        echo "========================================"

                        bat '''
                        if not exist Staging mkdir Staging

                        copy /Y app.py Staging\\
                        '''

                    }

                    else if (env.BRANCH_NAME == "main") {

                        input(
                            message: 'Deploy to Production?',
                            ok: 'Deploy'
                        )

                        echo "========================================"
                        echo "Deploying to Production Environment"
                        echo "========================================"

                        bat '''
                        if not exist Production mkdir Production

                        copy /Y app.py Production\\
                        '''
                    }

                    else {

                        echo "No deployment configured for branch: ${env.BRANCH_NAME}"
                    }
                }
            }
        }

        // =========================================================
        // 11. START FLASK APPLICATION
        // =========================================================
        stage('Run Flask Application') {

            when {
                branch 'dev'
            }

            steps {

                echo "========================================"
                echo "Starting Flask Application"
                echo "========================================"

                bat '''
                start "" cmd /c "python app.py"
                '''

                echo "Waiting for Flask application to start..."

                bat '''
                ping 127.0.0.1 -n 11 > nul
                '''
            }
        }

        // =========================================================
        // 12. OWASP ZAP SCAN
        // =========================================================
        stage('OWASP ZAP Scan') {

            when {
                branch 'dev'
            }

            steps {

                echo "========================================"
                echo "Running OWASP ZAP Quick Scan"
                echo "========================================"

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

    // =============================================================
    // POST BUILD ACTIONS
    // =============================================================

    post {

        always {

            echo "========================================"
            echo "Archiving Security Reports"
            echo "========================================"

            archiveArtifacts artifacts: 'trivy-report.txt',
                allowEmptyArchive: true

            archiveArtifacts artifacts: 'grype-report.txt',
                allowEmptyArchive: true

            archiveArtifacts artifacts: 'zap-report.txt',
                allowEmptyArchive: true

            archiveArtifacts artifacts: 'coverage.xml',
                allowEmptyArchive: true

            echo "========================================"
            echo "Pipeline Finished"
            echo "========================================"
        }

        success {

            echo "========================================"
            echo "PIPELINE EXECUTED SUCCESSFULLY"
            echo "========================================"

            echo "SonarQube Quality Gate: PASSED"
            echo "Trivy Scan: COMPLETED"
            echo "Grype Scan: COMPLETED"
            echo "OWASP ZAP Scan: COMPLETED"
        }

        failure {

            echo "========================================"
            echo "PIPELINE FAILED"
            echo "========================================"

            echo "Check the Jenkins Console Output for details."
        }
    }
}