pipeline {
    agent any
    parameters {
        string(name: 'SERVICE_NAME', defaultValue: 'app-alpha', description: 'Имя сервиса (a-z, 0-9, -)')
        string(name: 'GIT_REPO', defaultValue: '/home/kostian/devops-lab10/repos/app-alpha', description: 'Путь к Git-репозиторию')
        string(name: 'APP_PORT', defaultValue: '8101', description: 'Порт (8000-9999)')
    }
    stages {
        stage('Deploy via Ansible') {
            steps {
                sh """
                sudo -u kostian /home/kostian/.local/bin/ansible-playbook ansible/deploy.yml \
                  -e "svc_name=${params.SERVICE_NAME}" \
                  -e "repo_url=${params.GIT_REPO}" \
                  -e "port=${params.APP_PORT}"
                """
            }
        }
        stage('Check Nginx Route') {
            steps {
                sh "curl -s http://127.0.0{params.SERVICE_NAME}/"
            }
        }
    }
}
