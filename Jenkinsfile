pipeline {
  agent any
  environment {
    IMAGE = 'appsegura'
    NET   = 'monitoring_default'
  }
  stages {
    stage('Build') {
      steps { sh 'docker build -t $IMAGE .' }
    }
    stage('Test de seguridad') {
      steps {
        catchError(buildResult: 'UNSTABLE', stageResult: 'FAILURE') {
          sh 'docker run --rm $IMAGE python test_app.py'
        }
      }
    }
    stage('Auditoría de dependencias') {
      steps {
        catchError(buildResult: 'UNSTABLE', stageResult: 'FAILURE') {
          sh 'docker run --rm $IMAGE sh -c "pip install -q pip-audit && pip-audit -r requirements.txt"'
        }
      }
    }
    stage('Deploy') {
      steps {
        sh '''
          docker rm -f appsegura || true
          docker run -d --name appsegura --network $NET -p 5000:5000 $IMAGE
          sleep 5
        '''
      }
    }
    stage('OWASP ZAP') {
      steps {
        catchError(buildResult: 'UNSTABLE', stageResult: 'FAILURE') {
          sh '''
            docker rm -f zap || true
            docker volume rm -f zapwrk || true
            docker volume create zapwrk
            docker run --name zap --user root --network $NET -v zapwrk:/zap/wrk:rw \
              ghcr.io/zaproxy/zaproxy:stable \
              zap-baseline.py -t http://appsegura:5000/?input=test -r zap_report.html
          '''
        }
      }
      post {
        always {
          sh 'docker cp zap:/zap/wrk/zap_report.html . || true'
          sh 'docker rm -f zap || true'
          archiveArtifacts artifacts: 'zap_report.html', allowEmptyArchive: true
        }
      }
    }
  }
}