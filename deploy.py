"""Simple local deployment script for the Jenkins lab.

Copies the application into a deployment folder outside the Jenkins
workspace (the workspace is wiped by cleanWs() after every build),
then writes a small version file so you can see which build is live.
"""
import os
import shutil
import sys
from datetime import datetime

FILES_TO_DEPLOY = ["app.py", "requirements.txt"]


def deploy(target_dir):
    os.makedirs(target_dir, exist_ok=True)
    for filename in FILES_TO_DEPLOY:
        shutil.copy2(filename, os.path.join(target_dir, filename))
        print(f"Copied {filename} -> {target_dir}")

    build_number = os.environ.get("BUILD_NUMBER", "local")
    version_file = os.path.join(target_dir, "VERSION.txt")
    with open(version_file, "w") as f:
        f.write(f"Build: {build_number}\n")
        f.write(f"Deployed at: {datetime.now().isoformat()}\n")
    print(f"Deployment of build {build_number} complete: {target_dir}")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        target = sys.argv[1]
    else:
        target = os.path.join(os.getcwd(), "deployed")
    deploy(target)
    