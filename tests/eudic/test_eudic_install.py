import os
from pathlib import Path
import shutil
import subprocess
import tempfile
from textwrap import dedent
import unittest


WORKFLOW = (
    Path(__file__).resolve().parents[2] / ".github/workflows/eudic-render-test.yml"
)
POWERSHELL = shutil.which("pwsh.exe") or shutil.which("powershell.exe")


def workflow_step_command(name_prefix):
    workflow = WORKFLOW.read_text(encoding="utf-8")
    step = workflow.split(f"      - name: {name_prefix}", 1)[1]
    step = step.split("\n      - name:", 1)[0]
    return dedent(step.split("        run: |\n", 1)[1])


@unittest.skipUnless(POWERSHELL, "requires PowerShell on Windows")
class EudicWorkflowTest(unittest.TestCase):
    def test_mdd_step_stages_only_the_verified_release_asset(self):
        command = r"""
$ErrorActionPreference = 'Stop'
function gh {
    $expected = @('release', 'download', 'test-dependencies', '--repo', 'owner/repo',
        '--pattern', 'LDOCE6EnEn.mdd', '--output', (Join-Path $env:RUNNER_TEMP 'LDOCE6EnEn.mdd'))
    if (($args -join '|') -cne ($expected -join '|')) { throw 'Unexpected MDD download arguments.' }
    New-Item -ItemType File -Path $args[-1] | Out-Null
    $global:LASTEXITCODE = 0
}
function Get-FileHash {
    param($LiteralPath, $Algorithm)
    if ($LiteralPath -ne (Join-Path $env:RUNNER_TEMP 'LDOCE6EnEn.mdd') -or $Algorithm -ne 'SHA256') {
        throw 'Expected to verify the downloaded MDD.'
    }
    [pscustomobject]@{ Hash = $env:EUDIC_TEST_DOWNLOADED_HASH }
}
""" + workflow_step_command("Stage verified dictionary MDD")
        expected_hash = "A" * 64
        for actual_hash in (expected_hash, "B" * 64):
            with self.subTest(actual_hash=actual_hash), tempfile.TemporaryDirectory() as directory:
                output = Path(directory) / "MDX output"
                output.mkdir()
                result = subprocess.run(
                    [POWERSHELL, "-NoProfile", "-NonInteractive", "-Command", command],
                    env={
                        **os.environ,
                        "EUDIC_DEPENDENCIES_TAG": "test-dependencies",
                        "EUDIC_MDX_DIR": str(output),
                        "EUDIC_MDD_SHA256": expected_hash,
                        "EUDIC_TEST_DOWNLOADED_HASH": actual_hash,
                        "GITHUB_REPOSITORY": "owner/repo",
                        "RUNNER_TEMP": directory,
                    },
                    capture_output=True,
                    text=True,
                    errors="replace",
                    timeout=30,
                )
                logs = result.stdout + result.stderr
                self.assertEqual(result.returncode == 0, actual_hash == expected_hash, logs)
                self.assertEqual((output / "LDOCE6EnEn.mdd").is_file(), actual_hash == expected_hash)
                if actual_hash != expected_hash:
                    self.assertIn("SHA-256 mismatch", logs)

    def test_display_step_verifies_the_mode_used_for_recording(self):
        command = r"""
$ErrorActionPreference = 'Stop'
function Set-DisplayResolution {
    param([int]$Width, [int]$Height, [switch]$Force)
    if ($Width -ne 1920 -or $Height -ne 1080 -or -not $Force) {
        throw 'Unexpected display settings.'
    }
    $script:displaySet = $true
}
function Get-DisplayResolution {
    if (-not $script:displaySet) { throw 'Expected to read the mode after setting it.' }
    $actual = $env:EUDIC_TEST_ACTUAL_RESOLUTION
    if ($env:EUDIC_TEST_NUL_PADDED -eq '1') {
        return ((($actual + '  ').ToCharArray() -join [char]0) + [char]0)
    }
    return $actual
}
""" + workflow_step_command("Set CI desktop resolution")
        for actual, nul_padded in (("1920x1080", False), ("1920x1080", True), ("1024x768", True)):
            with self.subTest(actual=actual, nul_padded=nul_padded):
                result = subprocess.run(
                    [POWERSHELL, "-NoProfile", "-NonInteractive", "-Command", command],
                    env={
                        **os.environ,
                        "EUDIC_CI_DISPLAY_SIZE": "1920x1080",
                        "EUDIC_TEST_ACTUAL_RESOLUTION": actual,
                        "EUDIC_TEST_NUL_PADDED": str(int(nul_padded)),
                    },
                    capture_output=True,
                    text=True,
                    errors="replace",
                    timeout=30,
                )
                logs = result.stdout + result.stderr
                self.assertIn(f"Current desktop resolution: {actual}", logs)
                self.assertEqual(result.returncode == 0, actual == "1920x1080", logs)

        recording = workflow_step_command("Start screen recording")
        self.assertIn("'-video_size', $env:EUDIC_CI_DISPLAY_SIZE", recording)

    def test_render_step_runs_navigation_with_the_built_dictionary(self):
        command = "function powershell { [Console]::WriteLine(($args -join '|')) }\n"
        with tempfile.TemporaryDirectory() as directory:
            roaming = Path(directory) / "AppData" / "Roaming"
            result = subprocess.run(
                [POWERSHELL, "-NoProfile", "-NonInteractive", "-Command",
                 command + workflow_step_command("Run Eudic ")],
                env={
                    **os.environ,
                    "APPDATA": str(roaming),
                    "LOCALAPPDATA": str(roaming.with_name("Local")),
                    "EUDIC_MDX_DIR": "D:/build/dictionary output",
                    "EUDIC_EXE": "C:/Program Files/Eudic/eudic.exe",
                },
                capture_output=True,
                text=True,
                errors="replace",
                timeout=30,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            arguments = result.stdout.strip().split("|")
            self.assertIn("-DictDir", arguments)
            expected_dir = roaming / "Francochinois" / "eudic" / "Dictionaries"
            self.assertEqual(Path(arguments[arguments.index("-DictDir") + 1]), expected_dir)
            self.assertTrue(expected_dir.is_dir())
        self.assertNotIn("-NavigationFile", arguments)
        self.assertEqual(arguments[arguments.index("-MdxDir") + 1], "D:/build/dictionary output")
        self.assertEqual(arguments[arguments.index("-EudicExe") + 1], "C:/Program Files/Eudic/eudic.exe")
        self.assertNotIn("-ProbeFile", arguments)
        self.assertNotIn("-Local", arguments)

    def test_only_scheduled_runs_build_with_tests(self):
        mock_commands = "function python { [Console]::WriteLine(($args -join ' ')) }\nfunction git { }\n"
        command = mock_commands + workflow_step_command("Build MDX")
        for event, expected in (
            ("schedule", "run.py --test --build"),
            ("push", "run.py --build"),
            ("workflow_dispatch", "run.py --build"),
        ):
            with self.subTest(event=event):
                result = subprocess.run(
                    [POWERSHELL, "-NoProfile", "-NonInteractive", "-Command", command],
                    env={**os.environ, "GITHUB_EVENT_NAME": event},
                    capture_output=True,
                    text=True,
                    errors="replace",
                    timeout=30,
                )
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                calls = [line for line in result.stdout.splitlines() if line.startswith("run.py ")]
                self.assertEqual(calls, [expected])

    def test_install_step_validates_the_release_asset_and_installed_version(self):
        install_command = workflow_step_command("Install Eudic from GitHub Release")
        mock_commands = r"""
$ErrorActionPreference = 'Stop'
$env:ProgramFiles = $env:EUDIC_TEST_PROGRAM_FILES
$asset = 'eudic_win_v2026.11.4.exe'
$installerPath = Join-Path $env:RUNNER_TEMP $asset
function gh {
    $expected = @('release', 'download', 'test-dependencies', '--repo', $env:GITHUB_REPOSITORY,
        '--pattern', $asset, '--output', $installerPath)
    if (($args -join '|') -cne ($expected -join '|')) { throw 'Unexpected release download arguments.' }
    $global:LASTEXITCODE = [int]($env:EUDIC_TEST_DOWNLOAD_FAILS -eq '1')
}
function Get-Command { }
function Get-ItemProperty { }
function Get-FileHash {
    param($LiteralPath, $Algorithm)
    if ($LiteralPath -ne $installerPath -or $Algorithm -ne 'SHA256' -or $LASTEXITCODE -ne 0) {
        throw 'Expected to verify the downloaded installer.'
    }
    [pscustomobject]@{ Hash = $env:EUDIC_TEST_DOWNLOADED_HASH }
}
function Start-Process {
    param($FilePath, $ArgumentList, [switch]$PassThru, $WindowStyle)
    if ($FilePath -ne $installerPath -or $ArgumentList -cne '/s' -or
        $env:EUDIC_TEST_DOWNLOADED_HASH -ne $env:EUDIC_INSTALLER_SHA256) {
        throw 'Expected to launch only the verified release installer in silent mode.'
    }
    New-Item -ItemType File -Path (Join-Path $env:ProgramFiles 'eudic/eudic.exe') | Out-Null
    $process = [pscustomobject]@{ ExitCode = 0 }
    $process | Add-Member ScriptMethod WaitForExit { return $true }
    return $process
}
function Get-Item {
    param($LiteralPath)
    $version = [version]$env:EUDIC_TEST_INSTALLED_VERSION
    [pscustomobject]@{ FullName = $LiteralPath; VersionInfo = [pscustomobject]@{
        FileVersion = $version.ToString()
        FileMajorPart = $version.Major
        FileMinorPart = $version.Minor
        FileBuildPart = $version.Build
    } }
}
"""
        expected_hash = "A" * 64
        cases = (
            (False, expected_hash, "26.11.4.671", None),
            (False, "B" * 64, "26.11.4.671", "SHA-256 mismatch"),
            (False, expected_hash, "26.11.5.671", "Installed eudic.exe for release 26.11.4 was not found."),
            (True, expected_hash, "26.11.4.671", "Could not download"),
        )
        for download_fails, downloaded_hash, installed, error in cases:
            with self.subTest(error=error), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                program_files = root / "Program Files"
                (program_files / "eudic").mkdir(parents=True)
                github_output = root / "github-output.txt"
                script = root / "install.ps1"
                script.write_text(mock_commands + install_command, encoding="utf-8-sig")
                result = subprocess.run(
                    [POWERSHELL, "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-File", str(script)],
                    env={
                        **os.environ,
                        "EUDIC_DEPENDENCIES_TAG": "test-dependencies",
                        "EUDIC_VERSION": "26.11.4.0",
                        "EUDIC_INSTALLER_ASSET": "eudic_win_v2026.11.4.exe",
                        "EUDIC_INSTALLER_SHA256": expected_hash,
                        "EUDIC_TEST_DOWNLOAD_FAILS": str(int(download_fails)),
                        "EUDIC_TEST_DOWNLOADED_HASH": downloaded_hash,
                        "EUDIC_TEST_INSTALLED_VERSION": installed,
                        "EUDIC_TEST_PROGRAM_FILES": str(program_files),
                        "GITHUB_REPOSITORY": "owner/repo",
                        "GITHUB_OUTPUT": str(github_output),
                        "RUNNER_TEMP": str(root),
                    },
                    capture_output=True,
                    text=True,
                    errors="replace",
                    timeout=30,
                )
                logs = result.stdout + result.stderr
                if error:
                    self.assertNotEqual(result.returncode, 0, logs)
                    self.assertIn(error, logs)
                    self.assertFalse(github_output.exists())
                else:
                    self.assertEqual(result.returncode, 0, logs)
                    output = github_output.read_bytes()
                    encoding = "utf-16" if output.startswith(b"\xff\xfe") else "utf-8"
                    key, path = output.decode(encoding).strip().split("=", 1)
                    self.assertEqual(key, "eudic_exe")
                    self.assertEqual(Path(path), program_files / "eudic/eudic.exe")
