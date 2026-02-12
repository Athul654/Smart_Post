import subprocess
import sys
import os

LOG_FILE = "setup_log.txt"

def log(message):
    with open(LOG_FILE, "a") as f:
        f.write(message + "\n")
    print(message)

def run_command(command):
    log(f"Running: {command}")
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        log("STDOUT: " + result.stdout)
        log("STDERR: " + result.stderr)
        if result.returncode != 0:
            log(f"Command failed with return code {result.returncode}")
            return False
        return True
    except Exception as e:
        log(f"Exception running command: {e}")
        return False

def main():
    # Clear log file
    with open(LOG_FILE, "w") as f:
        f.write("Starting setup...\n")
    
    log(f"Python executable: {sys.executable}")
    log(f"Current working directory: {os.getcwd()}")

    # Install Django
    if not run_command(f"\"{sys.executable}\" -m pip install django"):
        log("Failed to install Django")

    # Start project
    # Try django-admin first
    project_created = False
    if run_command("django-admin startproject aisocial ."):
        project_created = True
    else:
        log("Failed to start project with django-admin. Trying python -m django...")
        if run_command(f"\"{sys.executable}\" -m django startproject aisocial ."):
             project_created = True
        else:
             log("Failed to start project with python -m django")
    
    if project_created:
        # Start app
        if not run_command(f"\"{sys.executable}\" manage.py startapp landing"):
            log("Failed to start app")
    else:
        log("Skipping app creation because project creation failed.")

if __name__ == "__main__":
    main()
