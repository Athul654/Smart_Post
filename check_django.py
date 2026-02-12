import os
import sys
import django
from django.conf import settings

# Configure settings manually to avoid importing manage.py if it's broken
sys.path.append(os.getcwd())
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'aisocial.settings')

def run_check():
    log = []
    log.append(f"CWD: {os.getcwd()}")
    log.append(f"Sys Path: {sys.path}")
    
    try:
        django.setup()
        log.append("Django setup successful")
    except Exception as e:
        log.append(f"Django setup failed: {e}")
        with open("django_error.log", "w") as f:
            f.write("\n".join(log))
        return

    from django.core.management import call_command
    from io import StringIO
    
    out = StringIO()
    try:
        call_command('check', stdout=out, stderr=out)
        log.append("Check command output:")
        log.append(out.getvalue())
    except Exception as e:
        log.append(f"Check command failed: {e}")
        log.append("Output so far:")
        log.append(out.getvalue())

    with open("django_error.log", "w") as f:
        f.write("\n".join(log))

if __name__ == "__main__":
    run_check()
