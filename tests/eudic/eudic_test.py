"""Run the shared Eudic navigation test with the user's installed dictionary."""

import shutil
import subprocess
import sys


def run_eudic_test(root, eudic_exe):
    powershell = shutil.which("powershell.exe")
    if powershell is None:
        print("The Eudic test requires Windows PowerShell.", file=sys.stderr)
        return 1
    suite = root / "tests/eudic"
    output_dir = root / "build/eudic-local/navigation"
    command = [
        powershell, "-NoProfile", "-ExecutionPolicy", "Bypass", "-File",
        str(suite / "run-eudic-test.ps1"),
        "-Local",
        "-OutDir", str(output_dir),
    ]
    if eudic_exe is not None:
        command.extend(["-EudicExe", str(eudic_exe.resolve())])
    return subprocess.call(command)
