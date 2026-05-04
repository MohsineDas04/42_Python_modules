import sys
import os
import site

print(
    "\nMATRIX STATUS:",
    (
        "You're still plugged in\n"
        if sys.prefix == sys.base_prefix
        else "Welcome to the construct\n"
    ),
)
# sys.prefix points to the current env
# sys.base_prefix points to the global python installation
if sys.prefix != sys.base_prefix:
    path = str(os.environ.get("VIRTUAL_ENV"))
    print(f"Current Python: {sys.executable}")
    print(f"Virtual Environment: {os.path.basename(path)}")
    print(f"Environment Path: {os.environ.get('VIRTUAL_ENV')}")
    print()
    print(
        "SUCCESS: You're in an isolated environment!\n"
        "Safe to install packages without affecting the global system.\n"
    )
    print(f"Package installation path:\n{site.getsitepackages()[0]}")
else:
    print(f"Current Python: {sys.executable}")
    print("Virtual Environment: None detected")
    print()
    print(
        "WARNING: You're in the global environment!\n"
        "The machines can see everything you install.\n"
    )
    print(
        "To enter the construct, run:\n"
        "python -m venv matrix_env\n"
        "source matrix_env/bin/activate # On Unix\n"
        "matrix_env/Scripts/activate     # On Windows\n"
    )
    print("Then run this program again.")
