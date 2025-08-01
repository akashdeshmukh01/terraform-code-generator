pipeline {
    agent any
    parameters {
        choice(name: 'CLOUD_PROVIDER', choices: ['AWS'], description: 'Select cloud provider')

        booleanParam(name: 'NETWORKING', defaultValue: false, description: 'Networking (VPC, subnets)')
        booleanParam(name: 'EC2', defaultValue: false, description: 'EC2 instance')
        booleanParam(name: 'RDS_MYSQL', defaultValue: false, description: 'RDS MySQL')
        booleanParam(name: 'ECR', defaultValue: false, description: 'Elastic Container Registry')
        booleanParam(name: 'EKS', defaultValue: false, description: 'EKS cluster')

        booleanParam(name: 'ENV_DEV', defaultValue: false, description: 'Include Dev environment')
        booleanParam(name: 'ENV_STAGE', defaultValue: false, description: 'Include Stage environment')
        booleanParam(name: 'ENV_PROD', defaultValue: false, description: 'Include Prod environment')
    }
    stages {
        stage('Generate Terraform Code') {
            steps {
                sh '''
                python3 scripts/generate_code.py
                '''
            }
        }
        stage('Archive Terraform Project') {
            steps {
                archiveArtifacts artifacts: 'terraform-project/**', fingerprint: true
            }
        }
    }
}

