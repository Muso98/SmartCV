import subprocess
import time

with open("server_log.txt", "w") as f:
    p = subprocess.Popen(
        ['venv\\Scripts\\python', 'manage.py', 'runserver', '8081', '--noreload'],
        stdout=f,
        stderr=subprocess.STDOUT,
        text=True
    )
    time.sleep(5)
    p.terminate()
