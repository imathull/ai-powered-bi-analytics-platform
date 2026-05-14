# AWS Deployment Plan

## Target Services

| Service | Purpose |
| --- | --- |
| EC2 or ECS | Host FastAPI and React containers |
| RDS PostgreSQL | Managed database |
| S3 | Raw upload storage and report exports |
| IAM | Least-privilege access to S3 and RDS |
| CloudWatch | Logs and monitoring |

## High-Level Steps

1. Build and push backend/frontend Docker images to Amazon ECR.
2. Create an RDS PostgreSQL instance and security group.
3. Create an S3 bucket for uploaded files and generated reports.
4. Deploy containers to ECS Fargate or EC2.
5. Set environment variables for `DATABASE_URL`, `SECRET_KEY`, and frontend API URL.
6. Point a domain to the frontend load balancer.

## Portfolio Note

If you do not deploy the paid cloud resources, include this file in GitHub as a deployment design artifact and clearly label the app as locally runnable plus cloud-ready.

