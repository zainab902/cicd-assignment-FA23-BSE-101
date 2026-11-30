pipeline {
    agent any

    environment {
        IMAGE   = 'cicd-site'
        STAGING = 'cicd-staging'
        LIVE    = 'cicd-live'
        NET     = 'cicd-net'
    }

    triggers {
        githubPush()
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Package') {
            steps {
                sh 'docker build -t $IMAGE:$BUILD_NUMBER -t $IMAGE:latest .'
                sh 'docker build -t cicd-tests tests/'
            }
        }

        stage('Start Staging') {
            steps {
                sh '''
                    docker network create $NET || true
                    docker rm -f $STAGING || true
                    docker run -d --name $STAGING --network $NET $IMAGE:$BUILD_NUMBER
                    sleep 3
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    rm -rf results && mkdir -p results
                    docker rm -f cicd-test-run || true
                    STATUS=0
                    docker run --name cicd-test-run --network $NET \
                        -e BASE_URL=http://$STAGING cicd-tests || STATUS=$?
                    docker cp cicd-test-run:/tests/results/. results/ || true
                    docker rm -f cicd-test-run || true
                    exit $STATUS
                '''
            }
            post {
                always {
                    junit allowEmptyResults: true, testResults: 'results/*.xml'
                    archiveArtifacts artifacts: 'results/*.png', allowEmptyArchive: true
                }
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    docker rm -f $LIVE || true
                    docker run -d --name $LIVE -p 8081:80 $IMAGE:$BUILD_NUMBER
                '''
            }
        }
    }

    post {
        always {
            sh 'docker rm -f $STAGING || true'
        }
    }
}
