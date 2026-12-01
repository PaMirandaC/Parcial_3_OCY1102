pipeline {
    agent any
    stages {
        stage('Build') {
            steps {
                sh '''
                    python3 -m venv .venv
                    . .venv/bin/activate
                    pip install -r requirements.txt
                    python -m py_compile app.py
                '''
            }
        }
        stage('Test') {
            steps {
                catchError(buildResult: 'UNSTABLE', stageResult: 'FAILURE') {
                    sh '''
                        . .venv/bin/activate
                        python -m unittest -v
                    '''
                }
            }
        }
        stage('SAST y dependencias') {
            steps {
                sh '''
                    . .venv/bin/activate
                    pip install bandit pip-audit
                    bandit -r . --exclude ./.venv,./test_app.py -f txt -o bandit-report.txt || true
                    cat bandit-report.txt
                    pip-audit -r requirements.txt || true
                '''
                archiveArtifacts artifacts: 'bandit-report.txt', allowEmptyArchive: true
            }
        }
        stage('Deploy') {
            steps {
                sh '''
                    docker build -t parcial3 .
                    docker rm -f parcial3 || true
                    docker run -d --name parcial3 -p 5000:5000 parcial3
                    sleep 5
                    curl -s "http://host.docker.internal:5000/?input=Hola"
                '''
            }
        }
        stage('ZAP') {
            steps {
                sh '''
                    docker rm -f zap || true
                    docker run --name zap -t ghcr.io/zaproxy/zaproxy:stable zap-full-scan.py -t "http://host.docker.internal:5000/?input=test" -r zap-report.html -m 2 -I || true
                    docker cp zap:/zap/wrk/zap-report.html . || true
                    docker rm -f zap
                '''
                archiveArtifacts artifacts: 'zap-report.html', allowEmptyArchive: true
            }
        }
    }
}