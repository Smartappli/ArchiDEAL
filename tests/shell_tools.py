"""Shell checks shared by the Kubernetes deployment tests."""

import os
import shutil
import subprocess
import unittest
from pathlib import Path


def bash_executable() -> str | None:
    """Prefer Git Bash on Windows, where System32/bash.exe may be a WSL shim."""
    if os.name == "nt":
        git = shutil.which("git")
        if git:
            candidate = Path(git).resolve().parents[1] / "bin" / "bash.exe"
            if candidate.is_file():
                return str(candidate)
    return shutil.which("bash")


def assert_bash_script(case: unittest.TestCase, script: Path) -> None:
    case.assertTrue(os.access(script, os.X_OK), f"Not executable: {script}")
    bash = bash_executable()
    if not bash:
        case.fail("Install Bash or Git for Windows to check shell syntax.")
    result = subprocess.run(
        [bash, "-n", script.name],
        cwd=script.parent,
        check=False,
        capture_output=True,
        text=True,
    )
    case.assertEqual(result.returncode, 0, result.stderr)
