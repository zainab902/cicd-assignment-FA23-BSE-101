# cicd-assignment-FA23-BSE-101
Cloud Computing - Lab Assignment 3 (Zainab Sultan, FA23-BSE-101)

Run manually:
    docker build -t cicd-site .
    docker build -t cicd-tests tests/
    docker network create cicd-net
    docker run -d --name cicd-staging --network cicd-net -p 8080:80 cicd-site
    docker run --rm --network cicd-net -e BASE_URL=http://cicd-staging cicd-tests
