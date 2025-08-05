# run.py (for now, just run a sample command)
import subprocess
import sys
import os

# Get the current Python executable (which should be from the virtual environment)
python_executable = sys.executable

# Get the directory where this script is located
script_dir = os.path.dirname(os.path.abspath(__file__))

# Simulate a CLI command (e.g., list books)
subprocess.run([python_executable, os.path.join(script_dir, "main.py"), "list"])