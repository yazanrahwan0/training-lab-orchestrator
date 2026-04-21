import subprocess
import sys

def check_lab_status():
    print("🔍 Starting Health Check for Training Lab...")
    
    # Check if Docker container 'student-db-lab' is running
    cmd = ["docker", "inspect", "-f", "{{.State.Running}}", "student-db-lab"]
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    if "true" in result.stdout.strip():
        print("✅ Health Check Passed: PostgreSQL container is active.")
        return True
    else:
        print("❌ Health Check Failed: Container is not running!")
        print("💡 Hint: Run 'python3 scripts/orchestrator.py start' to redeploy.")
        return False

if __name__ == "__main__":
    check_lab_status()