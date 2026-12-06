import subprocess
import sys

command = "cls" if sys.platform == "win32" else "clear"


def clear_CLI():
    subprocess.run(command, shell=True)
