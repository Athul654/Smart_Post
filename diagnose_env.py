import sys
import subprocess
import os

log_file = "diagnose_log.txt"

def log(msg):
    with open(log_file, "a") as f:
        f.write(msg + "\n")
    print(msg)

log(f"Python executable: {sys.executable}")
log(f"Current working directory: {os.getcwd()}")
log(f"sys.path: {sys.path}")

try:
    import psycopg2
    log("psycopg2 is importable.")
except ImportError:
    log("psycopg2 is NOT importable.")

log("Attempting to install psycopg2-binary via subprocess...")
try:
    result = subprocess.run(
        [sys.executable, "-m", "pip", "install", "psycopg2-binary"],
        capture_output=True,
        text=True
    )
    log(f"Return code: {result.returncode}")
    log(f"Stdout: {result.stdout}")
    log(f"Stderr: {result.stderr}")
except Exception as e:
    log(f"Subprocess failed: {e}")

try:
    import psycopg2
    log("psycopg2 is importable after installation attempt.")
except ImportError:
    log("psycopg2 is STILL NOT importable.")
