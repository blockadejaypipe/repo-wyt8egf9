"""Build script for Campus AI Agent.

Usage:
    python build.py

This script:
1. Builds the Vue3 frontend
2. Packages everything with PyInstaller into a single .exe
"""

import os
import shutil
import subprocess
import sys


def find_command(name: str) -> str:
    """Find command executable, handling Windows .cmd/.bat extensions."""
    path = shutil.which(name)
    if path:
        return path
    # On Windows, try with .cmd extension
    if sys.platform == "win32":
        for ext in (".cmd", ".bat", ".exe"):
            path = shutil.which(name + ext)
            if path:
                return path
    print(f"Error: '{name}' not found. Please install it and ensure it's in PATH.")
    sys.exit(1)


def run_command(cmd: list[str], cwd: str = None) -> None:
    """Run a command and check for errors."""
    # Resolve the command executable for Windows compatibility (skip if already absolute)
    if not os.path.isabs(cmd[0]):
        cmd[0] = find_command(cmd[0])
    print(f"Running: {' '.join(cmd)}")
    result = subprocess.run(cmd, cwd=cwd, check=False, shell=(sys.platform == "win32"))
    if result.returncode != 0:
        print(f"Error: Command failed with code {result.returncode}")
        sys.exit(1)


def main():
    """Build the complete application."""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    frontend_dir = os.path.join(base_dir, "frontend")

    print("=" * 60)
    print("Building Campus AI Agent")
    print("=" * 60)

    # Step 1: Install frontend dependencies
    print("\n[1/3] Installing frontend dependencies...")
    run_command(["npm", "install"], cwd=frontend_dir)

    # Step 2: Build frontend
    print("\n[2/3] Building Vue3 frontend...")
    run_command(["npm", "run", "build"], cwd=frontend_dir)

    # Verify frontend build
    dist_dir = os.path.join(frontend_dir, "dist")
    if not os.path.exists(os.path.join(dist_dir, "index.html")):
        print("Error: Frontend build failed - index.html not found")
        sys.exit(1)
    print(f"Frontend built successfully: {dist_dir}")

    # Step 3: Package with PyInstaller (use python -m to avoid PATH issues)
    print("\n[3/3] Packaging with PyInstaller...")
    run_command(
        [sys.executable, "-m", "PyInstaller", "--clean", "--noconfirm", "build.spec"],
        cwd=base_dir,
    )

    # Report results
    exe_path = os.path.join(base_dir, "dist", "CampusAI.exe")
    if os.path.exists(exe_path):
        size_mb = os.path.getsize(exe_path) / (1024 * 1024)
        print("\nBuild successful!")
        print(f"Output: {exe_path}")
        print(f"Size: {size_mb:.1f} MB")
        if size_mb > 100:
            print("WARNING: File size exceeds 100MB target!")
    else:
        print("\nBuild complete. Check dist/ directory for output.")
        # On non-Windows, output might be different
        dist_path = os.path.join(base_dir, "dist")
        if os.path.exists(dist_path):
            for f in os.listdir(dist_path):
                full = os.path.join(dist_path, f)
                if os.path.isfile(full):
                    size = os.path.getsize(full) / (1024 * 1024)
                    print(f"  {f}: {size:.1f} MB")


if __name__ == "__main__":
    main()
