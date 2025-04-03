pipeline {
    agent {
        docker { 
            image 'python:3.8'
            args '--network=host'
        }
    }
    environment {
        HOME = "${env.WORKSPACE}"
    }
    stages {
        stage('Git Clone') {
            steps {
                git changelog: false, url: "http://gitlab.devops.ru/maksimator/labs.git"
            }
        }
        stage('Prepare') {
            steps {
                    /* аналогично подготовительному этапу во 3 л.р.*/
                    sh 'python --version'
                    sh 'pip install virtualenv'
                    sh 'python -m virtualenv venv'
                    sh 'venv/bin/pip install -r requirements.txt'
                    
            }
        }
        stage('Test') {
            steps {
                sh 'venv/bin/python -m unittest discover -s "./test" -p "*_test.py"'
                sh 'venv/bin/flake8 . --exclude=venv,./.local' // Запуск flake8
                sh 'venv/bin/mypy .' // Запуск mypy
            }
        }
    }
}
    