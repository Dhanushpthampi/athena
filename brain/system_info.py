import subprocess


def run(cmd):
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return result.stdout.strip()


def get_system_state():

    return {
        "kernel": run("echo HELLO_FROM_DHANUSH_MACHINE"),
        "packages": run("pacman -Q | head -n 20"),
        "disk": run("df -h"),
        "memory": run("free -h"),
        "cpu": run("lscpu | head -n 10"),
        "running_services": run("systemctl --type=service --state=running | head -n 10")
    }
