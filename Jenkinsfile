pipeline {
  agent any
  environment {
    IMAGE = 'appsegura'
    NET   = 'formativa_3_default'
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
        '''
      }
    }
  }
}