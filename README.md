# 🛡️ Training Lab Orchestrator

This repository is a Proof of Concept (PoC) for an automated IT-Security training environment, directly aligned with the infrastructure requirements for the Trainingscenter role.

## 🚀 Key Features
* **Automated Deployment:** Uses **Ansible** to programmatically spin up training labs.
* **Python Orchestration:** A custom **Python**-based CLI to manage lab lifecycles (start/stop).
* **Database Infrastructure:** Configures and deploys **PostgreSQL** instances for student exercises.
* **OliveTin Integration:** Designed to be compatible with **OliveTin** for simple, web-based action triggers.

## 🛠️ Tech Stack
* **Programming:** Python 3
* **Automation:** Ansible
* **Containerization:** Docker
* **Database:** PostgreSQL
* **Documentation:** Technical Troubleshooting Guide

## 📁 Project Structure
* `playbooks/`: Ansible configuration for infrastructure setup.
* `scripts/`: Python orchestration logic.
* `docs/`: Troubleshooting and support materials for training environments.