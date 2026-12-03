#Requires -Version 5.1
<#
.SYNOPSIS
  Run a lookup and link navigation scenario in one Eudic window.

.PARAMETER NavigationFile
  JSON scenario file or a directory of test_*.json files. Defaults to test_cases next to this script.
.PARAMETER OutDir
  Destination for screenshots and summary.json.
.PARAMETER Local
  Use the dictionary already installed in Eudic.
.PARAMETER MdxDir
  Build output containing the MDX and resource files to deploy.
.PARAMETER EudicExe
  Full path to the Eudic executable. If empty, auto-detected.
.PARAMETER DictDir
  Eudic dictionary folder override for deployment. If empty, auto-detected.
.PARAMETER WordTimeoutSec
  Maximum wait in seconds for a window or result. Defaults to 10.
.PARAMETER GlobalTimeoutMin
  Time limit in minutes for the scenario. Defaults to 20.
#>
[CmdletBinding(DefaultParameterSetName = 'Deploy')]
param(
  [Parameter(Mandatory = $true)][string]$OutDir,
  [Parameter(Mandatory = $true, ParameterSetName = 'Deploy')][string]$MdxDir,
  [string]$EudicExe = '',
  [Parameter(ParameterSetName = 'Deploy')][string]$DictDir = '',
  [int]$WordTimeoutSec = 10,
  [int]$GlobalTimeoutMin = 20,
  [string]$NavigationFile,
  [Parameter(Mandatory = $true, ParameterSetName = 'Local')][switch]$Local
)

$ErrorActionPreference = 'Stop'
$global:Stopwatch = [System.Diagnostics.Stopwatch]::StartNew()

function Write-Log {
  param([string]$Message, [string]$Level = 'INFO')
  $ts = Get-Date -Format 'HH:mm:ss'
  Write-Host "[$ts] [$Level] $Message"
}

function Assert-TimeLeft {
  if ($global:Stopwatch.Elapsed.TotalMinutes -ge $GlobalTimeoutMin) {
    throw "FATAL: global timeout of ${GlobalTimeoutMin} min exceeded. Aborting."
  }
}

function Find-EudicExe {
  if ($EudicExe -and (Test-Path $EudicExe)) { return (Resolve-Path $EudicExe).Path }
  $cmd = Get-Command eudic -ErrorAction SilentlyContinue
  if ($cmd) { return $cmd.Source }
  $candidates = @(
    'C:\Program Files\Eudic\eudic.exe',
    'C:\Program Files (x86)\Eudic\eudic.exe',
    "$env:LOCALAPPDATA\Programs\Eudic\eudic.exe"
  )
  foreach ($c in $candidates) { if (Test-Path $c) { return $c } }
  $wingetHit = Get-ChildItem "$env:LOCALAPPDATA\Microsoft\WinGet\Packages" -Recurse -Filter eudic.exe -ErrorAction SilentlyContinue | Select-Object -First 1
  if ($wingetHit) { return $wingetHit.FullName }
  throw "FATAL: eudic.exe not found. Searched PATH, Program Files, and WinGet packages. Was Eudic installed? Check the install step log."
}

function Find-DictDir {
  param([string]$ExePath)
  if ($DictDir -and (Test-Path $DictDir)) { return (Resolve-Path $DictDir).Path }
  $installDir = Split-Path $ExePath -Parent
  # Eudic's Windows data folders are %LOCALAPPDATA%\Francochinois\eudic
  # (local dictionaries + cache) and %APPDATA%\Francochinois\eudic
  # (settings) — from a tested 26.9.1 winget install, 2026-09-28. The old
  # candidates used 'Eudic\Dictionary' / 'Documents\Eudic\Dictionary'
  # (singular, wrong vendor dir) and never matched: on a fresh runner Eudic
  # had never launched, so no folder existed at all and run #2 died here
  # (run-eudic-test.ps1:105) before any .mdx was copied. The zip fallback
  # makes it worse: eudic_win.exe is extracted standalone to
  # $env:TEMP\eudic-official with no install-dir Dictionary folder.
  # Order: prefer an existing folder; otherwise create the standard one.
  $candidates = @(
    (Join-Path $env:LOCALAPPDATA 'Francochinois\eudic\Dictionaries'),
    (Join-Path $env:LOCALAPPDATA 'Francochinois\eudic'),
    (Join-Path $env:APPDATA 'Francochinois\eudic\Dictionaries'),
    (Join-Path $env:APPDATA 'Francochinois\eudic'),
    (Join-Path $env:USERPROFILE 'Documents\Eudic\Dictionaries'),
    (Join-Path $installDir 'Dictionaries'),
    (Join-Path $installDir 'Dictionary'),
    (Join-Path $installDir 'Dict')
  )
  foreach ($c in $candidates) {
    if (-not (Test-Path $c)) { continue }
    # A *\Dictionaries folder is Eudic's by name; any other candidate only
    # counts if it already holds .mdx files (e.g. a data root where Eudic
    # keeps dictionaries directly). Never copy into a bare data root.
    $hasMdx = Get-ChildItem $c -Filter *.mdx -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($hasMdx -or ($c -match 'Dictionaries')) {
      Write-Log "Dictionary folder (existing): $c"
      return $c
    }
  }
  # Nothing exists even after the first launch (Eudic may create its folders
  # lazily). Create the standard user-dictionary folder and use it; the
  # probe lookups + screenshots will show whether Eudic actually loads the
  # .mdx from there — a wrong folder fails visibly, not silently.
  $standard = Join-Path $env:LOCALAPPDATA 'Francochinois\eudic\Dictionaries'
  New-Item -ItemType Directory -Force -Path $standard | Out-Null
  Write-Log "No Eudic dictionary folder existed; created standard folder: $standard" 'WARN'
  return $standard
}

Add-Type -AssemblyName System.Drawing
Add-Type @'
using System;
using System.Runtime.InteropServices;
public static class Win32 {
  [StructLayout(LayoutKind.Sequential)]
  public struct WindowRect {
    public int Left, Top, Right, Bottom;
  }
  [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
  [DllImport("user32.dll")] public static extern uint GetDpiForWindow(IntPtr hWnd);
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr hWnd, out WindowRect rect);
  [DllImport("user32.dll")] public static extern bool PrintWindow(IntPtr hWnd, IntPtr hdc, uint flags);
  [DllImport("user32.dll")] public static extern bool IsIconic(IntPtr hWnd);
  [DllImport("user32.dll")] public static extern bool IsZoomed(IntPtr hWnd);
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr hWnd, int command);
  [DllImport("user32.dll")] public static extern bool SetWindowPos(IntPtr hWnd, IntPtr insertAfter, int x, int y, int width, int height, uint flags);
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr hWnd);
  [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
  [DllImport("user32.dll")] public static extern bool SetPhysicalCursorPos(int x, int y);
  [DllImport("user32.dll")] public static extern void mouse_event(uint flags, uint dx, uint dy, int data, UIntPtr extraInfo);
  public const uint LeftDown = 0x0002;
  public const uint LeftUp = 0x0004;
  public const uint RenderFullContent = 2;
  public const int Restore = 9;
  public const uint KeepZOrderAndFocus = 0x0014;
}
'@
[void][Win32]::SetProcessDPIAware()

function Get-Screenshot {
  param([IntPtr]$WindowHandle, [string]$Path)
  $bounds = New-Object 'Win32+WindowRect'
  if (-not [Win32]::GetWindowRect($WindowHandle, [ref]$bounds)) {
    throw 'Could not get the Eudic window bounds.'
  }
  $bmp = New-Object System.Drawing.Bitmap(($bounds.Right - $bounds.Left), ($bounds.Bottom - $bounds.Top))
  try {
    $g = [System.Drawing.Graphics]::FromImage($bmp)
    try {
      $hdc = $g.GetHdc()
      try {
        if (-not [Win32]::PrintWindow($WindowHandle, $hdc, [Win32]::RenderFullContent)) {
          throw 'Could not capture the Eudic window.'
        }
      }
      finally { $g.ReleaseHdc($hdc) }
    }
    finally { $g.Dispose() }
    $bmp.Save($Path, [System.Drawing.Imaging.ImageFormat]::Png)
  }
  finally { $bmp.Dispose() }
}

function Stop-Eudic {
  Get-Process eudic -ErrorAction SilentlyContinue | Stop-Process -Force -ErrorAction SilentlyContinue
  Start-Sleep -Seconds 1
}

function Initialize-Eudic {
  param([string]$ExePath)
  # Eudic creates its data folders (incl. the dictionary folder) only when
  # it runs. On a fresh runner it has never run, so no candidate folder
  # exists yet — run #2 died in Find-DictDir for exactly this reason.
  # Launch once, wait briefly for the window, screenshot the first-run UI,
  # then kill it; the folders it created stay behind.
  Write-Log 'First launch: starting Eudic once so it creates its data folders...'
  Stop-Eudic
  try {
    $proc = Start-Process -FilePath $ExePath -PassThru
    $deadline = (Get-Date).AddSeconds(30)
    while ((Get-Date) -lt $deadline) {
      $proc.Refresh()
      if ($proc.HasExited) { break }
      if ($proc.MainWindowHandle -ne [IntPtr]::Zero) { break }
      Start-Sleep -Seconds 1
    }
    Start-Sleep -Seconds 5  # let it finish first-run setup
    try {
      $proc.Refresh()
      if (-not $proc.HasExited -and $proc.MainWindowHandle -ne [IntPtr]::Zero) {
        $initShot = Join-Path $global:StageDir '00-eudic-first-launch.png'
        Get-Screenshot -WindowHandle $proc.MainWindowHandle -Path $initShot
        Write-Log "Stage screenshot (first launch): $initShot"
      }
    }
    catch { Write-Log "Could not capture first-launch screenshot: $_" 'WARN' }
  }
  catch { Write-Log "First launch failed (continuing anyway): $_" 'WARN' }
  finally { Stop-Eudic }
}

# ---------------- main ----------------
New-Item -ItemType Directory -Force -Path $OutDir | Out-Null
$global:StageDir = Join-Path $OutDir 'stages'
New-Item -ItemType Directory -Force -Path $global:StageDir | Out-Null
$exePath = Find-EudicExe
$ver = (Get-Item $exePath).VersionInfo.FileVersion
Write-Log "Eudic found: $exePath (FileVersion $ver)"
$deployedDictDir = $null
$hasMdd = $false
if ($PSCmdlet.ParameterSetName -eq 'Local') {
  Write-Log 'Local run. Using the dictionary already installed in Eudic.'
} else {
  Initialize-Eudic -ExePath $exePath
  $deployedDictDir = Find-DictDir -ExePath $exePath
  Write-Log "Dictionary folder: $deployedDictDir"

  $buildFiles = Get-ChildItem -LiteralPath $MdxDir -File
  $mdxFiles = @($buildFiles | Where-Object Extension -eq '.mdx')
  if ($mdxFiles.Count -eq 0) { throw "FATAL: no .mdx found in $MdxDir. Did the build step produce one?" }
  $resources = @($buildFiles | Where-Object { $_.Extension -in '.css', '.js', '.jpg', '.mdd' })
  foreach ($file in ($mdxFiles + $resources)) {
    Copy-Item -LiteralPath $file.FullName -Destination $deployedDictDir -Force
    Write-Log "Copied $($file.Name) -> $deployedDictDir"
  }
  $hasMdd = $resources.Name -contains 'LDOCE6EnEn.mdd'
}

. (Join-Path $PSScriptRoot 'eudic_navigation.ps1')
if (-not $NavigationFile) { $NavigationFile = Join-Path $PSScriptRoot 'test_cases' }
$runMode = if ($Local) { 'local' } elseif ($env:GITHUB_EVENT_NAME -eq 'schedule') { 'regular' } else { 'triggered' }
exit (Invoke-EudicNavigation -ExePath $exePath -ScenarioPath $NavigationFile -OutputPath $OutDir -RunMode $runMode -HasMdd:$hasMdd)
