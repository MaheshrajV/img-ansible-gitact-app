# Full Stack DevOps Project using GitHub Actions, Ansible, Amazon ECR and Amazon EKS

## Project Overview

This project demonstrates a complete CI/CD pipeline for deploying a containerized Full Stack Application on Amazon EKS.

The solution uses:

* GitHub for Source Code Management
* GitHub Actions for CI/CD Automation
* Ansible for Docker Image Build Automation
* Amazon ECR for Container Registry
* Amazon EKS for Kubernetes Orchestration
* AWS Load Balancer for Application Access
* Docker for Containerization
* Kubernetes Deployments and Services for Application Management

---

# Architecture Diagram

```text
Developer
    │
    ▼

GitHub Repository
    │
    ▼

GitHub Actions

    │
    ├── Build Frontend Image
    ├── Build Backend Image
    │
    ▼

Ansible Playbook

    │
    ▼

Amazon ECR

    │
    ▼

Amazon EKS

    │
    ├── Frontend Deployment
    ├── Backend Deployment
    │
    ▼

Kubernetes Services

    │
    ▼

AWS Load Balancer

    │
    ▼

End Users
```

---

# Network Architecture

```text
VPC (10.0.0.0/16)

├── Public Subnet A (10.0.1.0/24)
│   ├── Internet Gateway
│   ├── NAT Gateway
│   └── Load Balancer
│
├── Public Subnet B (10.0.2.0/24)
│
├── Private Subnet A (10.0.3.0/24)
│   ├── EKS Worker Node
│   ├── Frontend Pods
│   └── Backend Pods
│
└── Private Subnet B (10.0.4.0/24)
    ├── EKS Worker Node
    ├── Frontend Pods
    └── Backend Pods
```

---

# Project Structure

```text
fullstack-devops-project/

├── frontend/
│   ├── Dockerfile
│   ├── index.html
│   ├── styles.css
│   └── app.js
│
├── backend/
│   ├── Dockerfile
│   ├── app.py
│   └── requirements.txt
│
├── ansible/
│   └── build-images.yml
│
├── k8s/
│   ├── frontend-deployment.yaml
│   ├── frontend-service.yaml
│   ├── backend-deployment.yaml
│   └── backend-service.yaml
│
└── .github/
    └── workflows/
        ├── build-images.yml
        └── deploy-eks.yml
```

---

# AWS Resources Used

## Networking

* VPC
* Internet Gateway
* NAT Gateway
* Public Subnets
* Private Subnets
* Route Tables

## Compute

* Amazon EKS Cluster
* EKS Managed Node Group

## Registry

* Amazon ECR

## Load Balancing

* AWS Load Balancer

## IAM

### Cluster Role

Policy:

* AmazonEKSClusterPolicy

### Node Role

Policies:

* AmazonEKSWorkerNodePolicy
* AmazonEC2ContainerRegistryReadOnly
* AmazonEKS_CNI_Policy

---

# CI Pipeline

The CI pipeline performs the following tasks:

1. Triggered on code push.
2. Checks out source code.
3. Configures AWS credentials.
4. Logs in to Amazon ECR.
5. Installs Ansible.
6. Builds frontend Docker image.
7. Builds backend Docker image.
8. Pushes images to Amazon ECR.

Workflow:

```text
Git Push
    │
    ▼

GitHub Actions

    │
    ▼

Ansible Build

    │
    ▼

Amazon ECR
```

---

# CD Pipeline

The CD pipeline performs:

1. Updates kubeconfig.
2. Connects to Amazon EKS.
3. Applies Kubernetes manifests.
4. Restarts deployments.
5. Performs rolling updates.

Workflow:

```text
Amazon ECR
    │
    ▼

GitHub Actions

    │
    ▼

kubectl apply

    │
    ▼

Amazon EKS
```

---

# Deployment Process

## Build and Push Images

```bash
git add .
git commit -m "Application update"
git push origin master
```

GitHub Actions automatically:

* Builds Docker Images
* Pushes Images to ECR

---

## Deploy Application

GitHub Actions automatically:

```bash
kubectl apply -f k8s/
kubectl rollout restart deployment frontend
kubectl rollout restart deployment backend
```

---

# Verification

## Check Pods

```bash
kubectl get pods
```

## Check Deployments

```bash
kubectl get deployments
```

## Check Services

```bash
kubectl get svc
```

## Check Nodes

```bash
kubectl get nodes
```

---

# Common Issues and Fixes

## Node Group Stuck in Creating

Cause:

* Missing NAT Gateway Route
* Incorrect IAM Role
* Incorrect Subnet Configuration

Fix:

* Verify Private Route Table
* Verify Node IAM Policies
* Recreate Node Group

---

## CoreDNS Pending

Cause:

* No Worker Nodes Available

Fix:

* Ensure Node Group is Active

---

## kubectl Unable to Connect

Error:

```text
no such host
```

Fix:

```bash
aws eks update-kubeconfig \
--region ap-southeast-1 \
--name fullstack-eks
```

---

## Git Push Rejected

Error:

```text
fetch first
```

Fix:

```bash
git pull origin master --rebase
git push origin master
```

---

## ImagePullBackOff

Cause:

* Incorrect ECR Repository Name
* Missing Node Permissions

Fix:

* Verify Image URI
* Verify AmazonEC2ContainerRegistryReadOnly Policy

---

## Frontend Unable to Reach Backend

Cause:

* Incorrect API Endpoint
* Backend Service Not Exposed

Fix:

* Verify Backend Service
* Verify Frontend API URL

---

# Technology Stack

* AWS EKS
* AWS ECR
* AWS VPC
* IAM
* Docker
* Kubernetes
* GitHub Actions
* Ansible
* HTML
* CSS
* JavaScript
* Python Flask

---

# Learning Outcomes

This project demonstrates practical experience with:

* AWS Cloud Infrastructure
* Docker Containerization
* Kubernetes Orchestration
* Amazon EKS
* Amazon ECR
* CI/CD Automation
* GitHub Actions
* Ansible Automation
* Kubernetes Networking
* Load Balancing
* Infrastructure Troubleshooting
* DevOps Best Practices

---

# Author

Mahesh Raj V

DevOps | AWS | Docker | Kubernetes | CI/CD | Ansible
