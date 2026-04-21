# 🛡️ Training Lab Orchestrator

This project provides an automated framework for deploying and managing IT-Security training environments. It is specifically designed to streamline the lifecycle of "Capture The Flag" (CTF) labs and security exercises.

## 🌟 Overview
The Orchestrator bridges the gap between infrastructure and education. By using **Infrastructure as Code (IaC)**, we ensure that every student receives a consistent, clean, and pre-configured environment for their training sessions.

## 🛠️ Tech Stack & Integration
* **Python 3:** Powering the core CLI logic for lab lifecycle management.
* **Ansible:** Automating the deployment and configuration of laboratory components.
* **Docker:** Providing containerized isolation for security tools and vulnerable targets.
* **PostgreSQL:** Primary database target for security audits and training scenarios.
* **OliveTin:** Integrated for simple, web-based execution of backend orchestration tasks.

## 📂 Repository Structure
* `scripts/`: Python orchestration logic.
* `playbooks/`: Ansible configuration for infrastructure setup.
* `docs/`: Technical support and troubleshooting documentation for training environments.

## 🛡️ Quality Assurance & Monitoring
The project includes a dedicated health-check utility to ensure training environment stability:
* **`scripts/health_check.py`**: Monitors the operational status of lab containers and provides instant feedback for troubleshooting.

## 🌐 Self-Service Portal (OliveTin)
To support non-technical instructors, this project includes an **OliveTin** configuration. This allows for a web-based "one-click" management system:
* **Start Lab**: Triggers the Python orchestrator to deploy the Ansible-managed Docker container.
* **Health Check**: Executes the QA monitoring script to verify lab status.
* **Reset**: Stops and cleans up the environment instantly.

## 🚀 Getting Started
To deploy a new training instance, execute the orchestrator:
`python3 scripts/orchestrator.py start`

