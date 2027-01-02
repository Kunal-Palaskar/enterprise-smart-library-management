# Enterprise Smart Library Management Platform

A web-based library management system developed using Python Flask, SQLite, and modern DevOps technologies.

## Project Overview

This project manages books, library users, borrowing, returning, and loan records through a web application and REST API.

It also demonstrates automated testing, continuous integration, containerization, and Kubernetes deployment.

## Technology Stack

- Python
- Flask
- SQLite
- HTML, CSS, JavaScript
- Git and GitHub
- AWS EC2
- Ubuntu Linux
- Jenkins
- Docker
- Kubernetes (K3s)
- Gunicorn
- Pytest
- Flake8

## Main Features

- Add and manage books
- Search books
- Manage library users
- Borrow books
- Return books
- Maintain loan records
- REST API endpoints
- Application health monitoring

## CI/CD Pipeline

Jenkins automates these stages:

1. Checkout source code from GitHub.
2. Set up the Python environment.
3. Perform code quality checks using Flake8.
4. Execute automated tests using Pytest.
5. Build the Docker image.
6. Deploy the Docker container.
7. Import the image into K3s.
8. Deploy the application to Kubernetes.
9. Verify application health.

## Docker Deployment

- Docker image: smart-library:1.0
- Application port: 5001
- Health endpoint: /api/health

## Kubernetes Deployment

- Platform: Kubernetes using K3s
- Deployment: smart-library
- Service: smart-library-service
- Service type: NodePort
- NodePort: 30050
- Persistent storage: 1Gi PersistentVolumeClaim

## Automated Testing Results

- 30 automated tests passed.
- Flake8 reported 0 errors.
- Docker deployment successful.
- Kubernetes rollout successful.
- Application health checks returned HTTP 200.

## AWS Infrastructure

The application is deployed on an Ubuntu EC2 instance using:

- AWS EC2
- Jenkins automation server
- Docker container runtime
- K3s Kubernetes cluster

## Future Enhancements

- Role-based authentication
- Advanced reporting
- Email notifications
- Monitoring dashboard
- Cloud database integration

## Author

Kunal Navanath Palaskar

## Project Status

Core application, automated testing, Docker deployment, and Kubernetes deployment successfully verified.
