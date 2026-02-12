import os
import sys
import subprocess
import time

LOG_FILE = "run_log.txt"

def log(msg):
    with open(LOG_FILE, "a") as f:
        f.write(msg + "\n")
    print(msg)

def run_command(command):
    log(f"Running: {command}")
    try:
        # Use shell=True to find commands in path
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        log("STDOUT: " + result.stdout)
        log("STDERR: " + result.stderr)
        if result.returncode != 0:
            log(f"Failed with return code {result.returncode}")
            return False
        return True
    except Exception as e:
        log(f"Exception: {e}")
        return False

def main():
    # Clear log
    with open(LOG_FILE, "w") as f:
        f.write("Starting run script...\n")
    
    # 1. Check Python
    log(f"Python: {sys.executable}")
    log(f"CWD: {os.getcwd()}")

    # 2. Check Django
    try:
        import django
        log(f"Django: {django.get_version()}")
    except ImportError:
        log("Django not installed. Installing...")
        run_command(f"\"{sys.executable}\" -m pip install django")
    
    # 3. Migrate
    log("Migrating database...")
    run_command(f"\"{sys.executable}\" manage.py migrate")
    
    # 4. Check system
    log("Checking system...")
    run_command(f"\"{sys.executable}\" manage.py check")

    # 5. Run Server (in separate process or just try to start it)
    log("Starting server...")
    # We can't block here forever if we want to return, but for the user we want to run it.
    # We'll just print usage.
    print("Now run: python manage.py runserver")
    log("Finished setup. Please run 'python manage.py runserver'")

if __name__ == "__main__":
    main()
