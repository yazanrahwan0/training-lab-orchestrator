import subprocess
import sys

def manage_lab(action):
    if action == "start":
        print("🛠️  Starting Lab...")
        subprocess.run(["ansible-playbook", "playbooks/deploy_postgres.yml"])
    elif action == "stop":
        print("🧹 Stopping Lab...")
        subprocess.run(["docker", "rm", "-f", "student-db-lab"])

if __name__ == "__main__":
    if len(sys.argv) > 1:
        manage_lab(sys.argv[1])
    else:
        print("Usage: python3 orchestrator.py [start|stop]")