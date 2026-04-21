# 🛠 Troubleshooting Guide

## Common Issues
* **Port Conflict:** If the lab fails to start, check if port `5432` is already in use by another local PostgreSQL instance.
* **Docker Permissions:** Ensure your user has permissions to run Docker commands or run the orchestrator with `sudo`.
* **Ansible Missing:** If the script fails, verify Ansible is installed via `pip install ansible`.

## Resetting the Environment
If a student breaks the database configuration, run:
`python3 scripts/orchestrator.py stop`
`python3 scripts/orchestrator.py start`