pipeline {
 agent any
 stages{
  stage('Checkout'){steps{checkout scm}}
  stage('Install'){steps{bat 'python -m pip install --upgrade pip'; bat 'pip install -r requirements.txt'}}
  stage('Test'){steps{bat 'pytest'}}
  stage('Build'){steps{bat 'echo Building'}}
  stage('Deploy Dev'){steps{bat 'if not exist dev mkdir dev && copy app.py dev\\'}}
  stage('Deploy Staging'){steps{bat 'if not exist staging mkdir staging && copy app.py staging\\'}}
  stage('Deploy Production'){
   steps{
    input 'Deploy to Production?'
    bat 'if not exist production mkdir production && copy app.py production\\'
   }
  }
 }
}