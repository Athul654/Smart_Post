import sys
import os

with open("verify_log.txt", "w") as f:
    f.write(f"Python: {sys.version}\n")
    f.write(f"CWD: {os.getcwd()}\n")
    try:
        import django
        f.write(f"Django: {django.get_version()}\n")
    except ImportError:
        f.write("Django not installed\n")
