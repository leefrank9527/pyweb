import os
import sys
import subprocess
import shutil
import platform


def build():
    # Configuration
    entry_point = "main.py"  # The main script of pyweb
    app_name = "PyWeb"

    # Determine the separator for path (Windows uses ';', Linux uses ':')
    sep = ";" if platform.system() == "Windows" else ":"

    print(f"Starting build for {platform.system()}...")

    # PyInstaller command
    # --noconsole: Don't show a terminal window
    # --onefile: Pack everything into a single .exe or binary
    # --clean: Clean cache before building
    params = [
        "pyinstaller",
        "--noconsole",
        "--onefile",
        "--clean",
        f"--name={app_name}",
        entry_point,
    ]

    # Run PyInstaller
    try:
        subprocess.check_call(params)
        print("\nBuild Successful!")

        # Locate the output
        extension = ".exe" if platform.system() == "Windows" else ""
        output_path = os.path.join("dist", f"{app_name}{extension}")
        print(f"Executable created at: {os.path.abspath(output_path)}")

    except subprocess.CalledProcessError as e:
        print(f"Build failed: {e}")


if __name__ == "__main__":
    build()
