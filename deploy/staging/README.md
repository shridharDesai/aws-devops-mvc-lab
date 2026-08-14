# Staging Environment

Application: AWS DevOps MVC Lab

Environment: staging

Runtime: .NET 8

Deployment target: AWS

Deployment flow:

GitHub
→ Pull Request
→ CI Build
→ Docker Image
→ Amazon ECR
→ Staging
→ Health Check
