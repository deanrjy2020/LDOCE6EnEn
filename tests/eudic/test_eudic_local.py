from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import run


SCRIPT = Path(__file__).resolve().with_name("run-eudic-test.ps1")
NAVIGATION = SCRIPT.with_name("eudic_navigation.ps1")
POWERSHELL = shutil.which("powershell.exe")


class EudicCommandTest(unittest.TestCase):
    def test_runs_local_navigation_and_returns_its_status(self):
        exe = run.ROOT / "custom install" / "eudic.exe"
        expected = [
            "powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File",
            str(SCRIPT), "-Local",
            "-OutDir", str(run.ROOT / "build/eudic-local/navigation"),
        ]
        for options, script_options in (
            ([], []),
            (["--eudic-exe", str(exe)], ["-EudicExe", str(exe)]),
        ):
            with (
                self.subTest(options=options),
                patch("sys.argv", ["run.py", "--eudic-test", *options]),
                patch("shutil.which", return_value="powershell.exe"),
                patch("subprocess.call", return_value=3) as call,
            ):
                self.assertEqual(run.main(), 3)
                call.assert_called_once_with(expected + script_options)


@unittest.skipUnless(POWERSHELL, "requires Windows PowerShell")
class EudicLocalTest(unittest.TestCase):
    def test_foreground_activation_waits_for_the_target_window(self):
        script_path = str(NAVIGATION).replace("'", "''")
        check = r"""
$ErrorActionPreference = 'Stop'
. 'SCRIPT_PATH'
function Start-Sleep { }
Add-Type @'
using System;
public static class Win32 {
    public const int Restore = 9;
    public static int Requests;
    public static bool CanActivate = true;
    public static bool IsIconic(IntPtr handle) { return false; }
    public static bool ShowWindow(IntPtr handle, int command) { return true; }
    public static bool SetForegroundWindow(IntPtr handle) { return ++Requests > 1 && CanActivate; }
    public static IntPtr GetForegroundWindow() {
        return (IntPtr)(Requests > 1 && CanActivate ? 1 : 0);
    }
}
'@
Set-EudicForeground ([IntPtr]1)
if ([Win32]::Requests -lt 2) { throw 'Expected another activation attempt.' }
[Win32]::CanActivate = $false
try {
    Set-EudicForeground ([IntPtr]1)
    throw 'Expected a failure when Eudic never gets focus.'
}
catch {
    if ($_.Exception.Message -notlike 'Could not focus Eudic*') { throw }
}
exit 0
""".replace("SCRIPT_PATH", script_path)
        result = subprocess.run(
            [POWERSHELL, "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-Command", check],
            capture_output=True,
            text=True,
            errors="replace",
            timeout=30,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_click_uses_bounds_when_uia_cannot_supply_a_clickable_point(self):
        script_path = str(NAVIGATION).replace("'", "''")
        check = r"""
$ErrorActionPreference = 'Stop'
. 'SCRIPT_PATH'
function Set-EudicForeground { }
Add-Type @'
using System;
public static class Win32 {
    public const uint LeftDown = 2;
    public const uint LeftUp = 4;
    public static string Point;
    public static uint ClickFlags;
    public static bool SetPhysicalCursorPos(int x, int y) { Point = x + "," + y; return true; }
    public static void mouse_event(uint flags, uint dx, uint dy, int data, UIntPtr extra) { ClickFlags |= flags; }
}
'@
$target = [pscustomobject]@{ Current = [pscustomobject]@{
    Name = 'LDOCE6 En-En'
    BoundingRectangle = [System.Windows.Rect]::new(10, 20, 100, 40)
    IsOffscreen = $false
} }
$target | Add-Member ScriptMethod TryGetClickablePoint { param([ref]$Point); throw 'No clickable point.' }
Invoke-EudicClick $target ([IntPtr]1) -Mouse
if ([Win32]::Point -cne '60,40' -or [Win32]::ClickFlags -ne 6) {
    throw 'The bounds centre should receive a mouse click.'
}
""".replace("SCRIPT_PATH", script_path)
        result = subprocess.run(
            [POWERSHELL, "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-Command", check],
            capture_output=True,
            text=True,
            errors="replace",
            timeout=30,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_click_preconditions_reject_the_wrong_toggle_state(self):
        script_path = str(NAVIGATION).replace("'", "''")
        check = r"""
$ErrorActionPreference = 'Stop'
. 'SCRIPT_PATH'
function Get-EudicResultDocument {
    param($Window, $Entry)
    if ($Entry -ceq 'ice cream') { return $Window }
}
function Get-EudicDictionarySection {
    param($Document)
    return $Document
}
function Find-EudicVisibleResult {
    param($Window, $Name, $Type, $Entry, $MinimumHeight)
    if ($Entry -ceq 'ice cream' -and $Name -cin $Window.Visible) { return $true }
}
$marker = 'EXAMPLES FROM OTHER DICTIONARIES'
$collapsed = @{ before = @{ hidden = @($marker) } }
$expanded = @{ before = @{ visible = @($marker) } }
$window = @{ Visible = @() }
function Assert-WrongStateRejected {
    param($Step)
    try {
        Assert-EudicClickPrecondition $window $Step 'ice cream'
        throw 'The wrong state was accepted.'
    }
    catch {
        if ($_.Exception.Message -notlike 'Click precondition failed*') { throw }
    }
}
Assert-EudicClickPrecondition $window $collapsed 'ice cream'
Assert-WrongStateRejected $expanded
$window.Visible += $marker
Assert-EudicClickPrecondition $window $expanded 'ice cream'
Assert-WrongStateRejected $collapsed
exit 0
""".replace("SCRIPT_PATH", script_path)
        result = subprocess.run(
            [POWERSHELL, "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-Command", check],
            capture_output=True,
            text=True,
            errors="replace",
            timeout=30,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_sets_fixed_logical_window_size_and_restores_maximized_window_first(self):
        script_path = str(NAVIGATION).replace("'", "''")
        check = r"""
$ErrorActionPreference = 'Stop'
. 'SCRIPT_PATH'
Add-Type @'
using System;
public static class Win32 {
    public const int Restore = 9;
    public const uint KeepZOrderAndFocus = 0x14;
    public static bool Restored;
    public static string Size;
    public static uint Dpi;
    public static bool IsIconic(IntPtr handle) { return false; }
    public static bool IsZoomed(IntPtr handle) { return true; }
    public static bool ShowWindow(IntPtr handle, int command) { Restored = command == Restore; return true; }
    public static uint GetDpiForWindow(IntPtr handle) { return Dpi; }
    public static bool SetWindowPos(IntPtr handle, IntPtr after, int x, int y, int width, int height, uint flags) {
        if (!Restored) { throw new InvalidOperationException("Restore must happen before resize."); }
        Size = width + "x" + height;
        return true;
    }
}
'@
foreach ($case in @(
    @{ Dpi = 96; Size = '974x1040' }
    @{ Dpi = 144; Size = '1461x1560' }
    @{ Dpi = 192; Size = '1948x2080' }
)) {
    [Win32]::Dpi = $case.Dpi
    [Win32]::Restored = $false
    Set-EudicTestWindow ([IntPtr]1)
    if ([Win32]::Size -cne $case.Size) {
        throw "Unexpected window size '$([Win32]::Size)' at $($case.Dpi) DPI."
    }
}
""".replace("SCRIPT_PATH", script_path)
        result = subprocess.run(
            [POWERSHELL, "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-Command", check],
            capture_output=True,
            text=True,
            errors="replace",
            timeout=30,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_default_runner_uses_its_scenario_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            suite = root / "tests/eudic"
            suite.mkdir(parents=True)
            runner = suite / SCRIPT.name
            shutil.copyfile(SCRIPT, runner)
            navigation = suite / NAVIGATION.name
            expected = str(suite / "test_cases").replace("'", "''")
            navigation.write_text(
                "function Invoke-EudicNavigation {\n"
                "  param($ExePath, $ScenarioPath, $OutputPath, $RunMode, [switch]$HasMdd)\n"
                "  if ($RunMode -ne 'local') { throw 'Expected local run mode.' }\n"
                "  # Compare canonical directory spellings, not raw strings: the\n"
                "  # runner builds its path from $PSScriptRoot while this test builds\n"
                "  # its expectation from a tempfile path, and the two spellings can\n"
                "  # differ in case or short-name form for the same directory.\n"
                "  $actual = Join-Path (Get-Item -LiteralPath (Split-Path -Parent $ScenarioPath)).FullName (Split-Path -Leaf $ScenarioPath)\n"
                f"  $expectedPath = Join-Path (Get-Item -LiteralPath (Split-Path -Parent '{expected}')).FullName (Split-Path -Leaf '{expected}')\n"
                "  if ($actual -ne $expectedPath) {\n"
                "    throw \"The runner did not pass its scenario directory. Actual: '$actual'. Expected: '$expectedPath'.\"\n"
                "  }\n"
                "  return 0\n"
                "}\n",
                encoding="utf-8",
            )
            result = subprocess.run(
                [POWERSHELL, "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass",
                 "-File", str(runner), "-Local", "-EudicExe", POWERSHELL, "-OutDir", str(root / "output")],
                capture_output=True,
                text=True,
                errors="replace",
                timeout=30,
            )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_mdd_steps_respect_resources_and_run_mode(self):
        script_path = str(NAVIGATION).replace("'", "''")
        scenario_path = str(SCRIPT.with_name("test_cases") / "test_basic.json").replace("'", "''")
        check = r"""
$ErrorActionPreference = 'Stop'
. 'SCRIPT_PATH'
function Add-Type { }
function Get-Process {
    $count = @($activeSteps | Where-Object requiresMdd).Count
    throw "Selected $count MDD steps."
}
foreach ($case in @(
    @{ Mode = 'triggered'; HasMdd = $false; Count = 0 }
    @{ Mode = 'triggered'; HasMdd = $true; Count = 2 }
    @{ Mode = 'regular'; HasMdd = $true; Count = 2 }
    @{ Mode = 'local'; HasMdd = $false; Count = 3 }
)) {
    try {
        Invoke-EudicNavigation -ExePath 'eudic.exe' -ScenarioPath 'SCENARIO_PATH' -OutputPath '.' `
            -RunMode $case.Mode -HasMdd:$case.HasMdd
        throw 'Expected the scenario to reach process discovery.'
    } catch {
        if ($_.Exception.Message -ne "Selected $($case.Count) MDD steps.") { throw }
    }
}
exit 0
""".replace("SCRIPT_PATH", script_path).replace("SCENARIO_PATH", scenario_path)
        result = subprocess.run(
            [POWERSHELL, "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-Command", check],
            capture_output=True,
            text=True,
            errors="replace",
            timeout=30,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_loads_all_scenario_files_in_filename_and_step_order(self):
        script_path = str(NAVIGATION).replace("'", "''")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name, content in (
                ("test_z.json", '[{"entry":"third"}]'),
                ("test_a.json",
                 '[{"entry":"first"},{"skip":["all"],"steps":[{"entry":"skipped"}]},'
                 '{"steps":[{"entry":"enabled"},{"entry":"only-triggered","skip":["local","regular"]}]},'
                 '{"entry":"second"}]'),
                ("test_extra.json", '[{"entry":"extra"}]'),
                ("skip.json", '[{"skip":["all"],"steps":[{"action":"search","text":"skip me","entry":"skip me"}]}]'),
                ("extra.json", "Ignore this file."),
                ("README.txt", "Ignore this file."),
            ):
                (root / name).write_text(content, encoding="utf-8")
            check = r"""
$ErrorActionPreference = 'Stop'
. 'SCRIPT_PATH'
$steps = @(Get-EudicScenarioSteps 'SCENARIO_DIR')
if (($steps.entry -join ',') -cne 'first,skipped,enabled,only-triggered,second,extra,third') {
    throw 'Scenario files and their steps must load in order.'
}
if ((@($steps | Where-Object skipReason).entry -join ',') -cne 'skipped') {
    throw 'Expected only the all-mode group to be skipped in triggered mode.'
}
$regular = @(Get-EudicScenarioSteps 'SCENARIO_DIR' 'regular')
if ((@($regular | Where-Object skipReason).entry -join ',') -cne 'skipped,only-triggered') {
    throw 'Expected both the group and the single step to be skipped in regular mode.'
}
$single = @(Get-EudicScenarioSteps (Join-Path 'SCENARIO_DIR' 'test_z.json'))
if (($single.entry -join ',') -cne 'third') { throw 'A single file must load alone.' }
function Get-Process { throw 'An all-skipped scenario must not open Eudic.' }
function Write-Log { }
$status = Invoke-EudicNavigation -ExePath 'eudic.exe' -RunMode regular `
    -ScenarioPath (Join-Path 'SCENARIO_DIR' 'skip.json') -OutputPath 'SCENARIO_DIR'
$summary = Get-Content -LiteralPath (Join-Path 'SCENARIO_DIR' 'summary.json') -Raw | ConvertFrom-Json
if ($status -ne 0 -or $summary.total -ne 0 -or $summary.results[0].status -ne 'SKIP' -or
    $summary.results[0].detail -notlike '*regular run*') {
    throw 'An all-skipped scenario must report the skipped step and its reason.'
}
""".replace("SCRIPT_PATH", script_path).replace("SCENARIO_DIR", directory.replace("'", "''"))
            result = subprocess.run(
                [POWERSHELL, "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-Command", check],
                capture_output=True,
                text=True,
                errors="replace",
                timeout=30,
            )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_back_step_can_omit_click_text(self):
        script_path = str(NAVIGATION).replace("'", "''")
        check = r"""
$ErrorActionPreference = 'Stop'
. 'SCRIPT_PATH'
function Get-Process { throw 'Scenario validated before opening Eudic.' }
$expected = 'Scenario validated before opening Eudic.'
try {
    Invoke-EudicNavigation -ExePath 'eudic.exe' -ScenarioPath 'SCENARIO_PATH' -OutputPath '.'
    throw 'Scenario should have reached Get-Process.'
}
catch {
    if ($_.Exception.Message -cne $expected) { throw }
}
exit 0
""".replace("SCRIPT_PATH", script_path)
        with tempfile.TemporaryDirectory() as directory:
            scenario = Path(directory) / "back.json"
            scenario.write_text(
                '[{"action":"back","entry":"tear up","visible":"tear up at tear"}]',
                encoding="utf-8",
            )
            result = subprocess.run(
                [POWERSHELL, "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-Command",
                 check.replace("SCENARIO_PATH", str(scenario).replace("'", "''"))],
                capture_output=True,
                text=True,
                errors="replace",
                timeout=30,
            )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_selects_longman_through_the_left_dictionary_tree(self):
        script_path = str(NAVIGATION).replace("'", "''")
        check = r"""
$ErrorActionPreference = 'Stop'
. 'SCRIPT_PATH'
function Get-EudicResultDocument {
    param($Window, $Entry)
    if ($Entry -ceq 'bank') { return $true }
}
function Wait-EudicElement {
    param([scriptblock]$Find, [string]$Description)
    & $Find
}
function Invoke-EudicClick {
    param($Target, [IntPtr]$Handle, [switch]$Mouse)
    if (-not $Mouse -or $Target.Current.Name -cne 'LDOCE6 En-En') {
        throw 'Expected a mouse click on the Longman tree item.'
    }
    $script:clicked = $true
}
$window = [pscustomobject]@{}
$window | Add-Member ScriptMethod FindFirst {
    param($Scope, $Condition)
    $properties = $Condition.GetConditions()
    if ($properties[0].Value -cne 'LDOCE6 En-En' -or
        $properties[1].Value -ne [System.Windows.Automation.ControlType]::TreeItem.Id) {
        throw 'Expected the dictionary name and TreeItem control type.'
    }
    [pscustomobject]@{ Current = [pscustomobject]@{ Name = 'LDOCE6 En-En'; IsOffscreen = $false } }
}
Select-EudicDictionary $window ([IntPtr]1) 'bank'
if (-not $script:clicked) { throw 'The dictionary tree item was never clicked.' }
""".replace("SCRIPT_PATH", script_path)
        result = subprocess.run(
            [POWERSHELL, "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-Command", check],
            capture_output=True,
            text=True,
            errors="replace",
            timeout=30,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_search_selects_exact_sidebar_row_after_wrong_suggestion(self):
        script_path = str(NAVIGATION).replace("'", "''")
        check = r"""
$ErrorActionPreference = 'Stop'
. 'SCRIPT_PATH'
function Get-EudicResultDocument {
    param($Window, $Entry)
    if (-not $Entry -or $Window.Entry -cin $Entry) {
        [pscustomobject]@{ Current = [pscustomobject]@{ Name = $Window.Entry } }
    }
}
function Wait-EudicElement {
    param([scriptblock]$Find, [string]$Description)
    for ($poll = 0; $poll -lt 4; $poll++) {
        $match = & $Find
        if ($match) { return $match }
    }
    throw "Timed out waiting for $Description."
}
function Write-Log { }
function Invoke-EudicClick {
    param($Target, [IntPtr]$Handle, [switch]$Mouse)
    if (-not $Mouse) { throw 'Expected a mouse click.' }
    $name = $Target.Current.Name
    $script:clicks += $name
    if ($name -ceq 'alias') { $window.Entry = 'expected entry' }
}
$window = [pscustomobject]@{ Entry = 'wrong suggestion'; Polls = 0; HasExactRow = $true }
$window | Add-Member ScriptMethod FindFirst {
    param($Scope, $Condition)
    $properties = $Condition.GetConditions()
    if ($properties[1].Value -ne [System.Windows.Automation.ControlType]::TreeItem.Id) {
        throw 'Expected a sidebar TreeItem.'
    }
    $name = $properties[0].Value
    if ($name -ceq 'alias') {
        $this.Polls++
        if (-not $this.HasExactRow -or $this.Polls -eq 1) { return }
    } elseif ($name -cne 'LDOCE6 En-En' -or $this.Entry -cne 'expected entry') {
        throw "Unexpected sidebar lookup for '$name'."
    }
    [pscustomobject]@{ Current = [pscustomobject]@{ Name = $name; IsOffscreen = $false } }
}
$script:clicks = @()
Select-EudicDictionary $window ([IntPtr]1) 'expected entry' -Query 'alias'
if (($script:clicks -join ',') -cne 'alias,LDOCE6 En-En') { throw 'Incorrect recovery clicks.' }
$script:clicks = @()
Select-EudicDictionary $window ([IntPtr]1) 'expected entry' -Query 'alias'
if (($script:clicks -join ',') -cne 'LDOCE6 En-En') { throw 'An already correct result needs no recovery.' }
$script:clicks = @()
$window.Entry = 'wrong suggestion'
$window.HasExactRow = $false
try {
    Select-EudicDictionary $window ([IntPtr]1) 'expected entry' -Query 'alias'
    throw 'A missing exact row should fail.'
}
catch {
    if ($_.Exception.Message -notlike 'Timed out waiting for*') { throw }
}
if ($script:clicks.Count) { throw 'A missing exact row must not cause a click.' }
exit 0
""".replace("SCRIPT_PATH", script_path)
        result = subprocess.run(
            [POWERSHELL, "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-Command", check],
            capture_output=True,
            text=True,
            errors="replace",
            timeout=30,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_search_requires_links_and_definition_text(self):
        script_path = str(NAVIGATION).replace("'", "''")
        check = r"""
$ErrorActionPreference = 'Stop'
. 'SCRIPT_PATH'
function Find-EudicVisibleResult {
    param($Window, $Name, $Type, $Entry, $MinimumHeight)
    if ($Entry -cne 'get off') { throw 'The marker escaped its result entry.' }
    if ($Name -cin $Window[$Type.ProgrammaticName]) { return $true }
}
$step = [pscustomobject]@{
    entry = 'get off'
    visible = @('get off phrasal verb at get')
    visibleText = @('to receive something', 'to leave a place')
}
$hyperlink = [System.Windows.Automation.ControlType]::Hyperlink
$window = @{
    'ControlType.Hyperlink' = @($step.visible[0], 'to leave a place')
    'ControlType.Text' = @('to receive something')
}
if (Test-EudicStepResult $window $step $hyperlink) {
    throw 'A missing text marker was accepted as a link.'
}
$window['ControlType.Text'] += ' to leave a place'
if (-not (Test-EudicStepResult $window $step $hyperlink)) {
    throw 'The linked result and both definitions should pass.'
}
$window['ControlType.Hyperlink'] = @()
if (Test-EudicStepResult $window $step $hyperlink) { throw 'A missing link was accepted.' }
""".replace("SCRIPT_PATH", script_path)
        result = subprocess.run(
            [POWERSHELL, "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-Command", check],
            capture_output=True,
            text=True,
            errors="replace",
            timeout=30,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_step_checks_every_visible_marker_and_rejects_visible_hidden_content(self):
        script_path = str(NAVIGATION).replace("'", "''")
        check = r"""
$ErrorActionPreference = 'Stop'
. 'SCRIPT_PATH'
function Find-EudicVisibleResult {
    param($Window, $Name, $Type, $Entry, $MinimumHeight)
    if ($Entry -cne 'bank') {
        throw 'The expected entry must scope every marker.'
    }
    if ($Name -in $Window.Visible) { return $true }
}
$text = [System.Windows.Automation.ControlType]::Text
$step = [pscustomobject]@{
    entry = 'bank'
    visible = @('PLACE FOR MONEY', 'RIVER/LAKE'); hidden = @('MENU FOR bank')
}
$window = [pscustomobject]@{ Visible = @('PLACE FOR MONEY') }
if (Test-EudicStepResult $window $step $text) { throw 'A missing visible marker passed.' }
$window.Visible += 'RIVER/LAKE'
if (-not (Test-EudicStepResult $window $step $text)) { throw 'Both visible markers were rejected.' }
$window.Visible += 'MENU FOR bank'
if (Test-EudicStepResult $window $step $text) { throw 'An unexpectedly visible marker passed.' }
""".replace("SCRIPT_PATH", script_path)
        result = subprocess.run(
            [POWERSHELL, "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-Command", check],
            capture_output=True,
            text=True,
            errors="replace",
            timeout=30,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_visible_marker_must_belong_to_the_destination_document(self):
        script_path = str(NAVIGATION).replace("'", "''")
        check = r"""
$ErrorActionPreference = 'Stop'
. 'SCRIPT_PATH'
function Get-EudicDictionarySection {
    param($Document)
    $Document.Section
}
$bounds = [System.Windows.Rect]::new(0, 0, 100, 100)
$marker = [pscustomobject]@{
    Current = [pscustomobject]@{ BoundingRectangle = $bounds; IsOffscreen = $false }
}
$document = [pscustomobject]@{
    Current = [pscustomobject]@{ Name = 'take off'; BoundingRectangle = $bounds }
    Section = [pscustomobject]@{ Marker = $marker }
}
$document.Section | Add-Member ScriptMethod FindAll { $this.Marker }
$window = [pscustomobject]@{ Document = $document }
$window | Add-Member ScriptMethod FindFirst { $this.Document }
$text = [System.Windows.Automation.ControlType]::Text
if (Find-EudicVisibleResult $window 'take off' $text -Entry 'take') {
    throw 'The marker in the previous entry was accepted.'
}
$document.Current.Name = 'take'
if (-not (Find-EudicVisibleResult $window 'take off' $text -Entry 'take')) {
    throw 'The visible marker in the destination was rejected.'
}
$other = [pscustomobject]@{
    Current = [pscustomobject]@{ BoundingRectangle = $bounds; IsOffscreen = $false }
}
$document.Section.Marker = @($marker, $other)
$selected = Find-EudicVisibleResult $window 'take off' $text -Entry 'take' -Index 2
if (-not [object]::ReferenceEquals($selected, $other)) {
    throw 'The second same-name result was not selected.'
}
$marker.Current.BoundingRectangle = [System.Windows.Rect]::new(0, 200, 100, 100)
if (Find-EudicVisibleResult $window 'take off' $text -Entry 'take' -Index 1) {
    throw 'An offscreen indexed result fell through to the second match.'
}
$selected = Find-EudicVisibleResult $window 'take off' $text -Entry 'take'
if (-not [object]::ReferenceEquals($selected, $other)) {
    throw 'The default should select the first visible match.'
}
$document.Section.Marker = $marker
if (Find-EudicVisibleResult $window 'take off' $text -Entry 'take') {
    throw 'A marker outside the result viewport was accepted.'
}
$document.Section = $null
if (Find-EudicVisibleResult $window 'take off' $text -Entry 'take') {
    throw 'A result without the Longman section was accepted.'
}
""".replace("SCRIPT_PATH", script_path)
        result = subprocess.run(
            [
                POWERSHELL, "-NoProfile", "-NonInteractive", "-ExecutionPolicy",
                "Bypass", "-Command", check,
            ],
            capture_output=True,
            text=True,
            errors="replace",
            timeout=30,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_alias_lookup_requires_an_exact_title_and_destination_content(self):
        script_path = str(NAVIGATION).replace("'", "''")
        check = r"""
$ErrorActionPreference = 'Stop'
. 'SCRIPT_PATH'
function Get-EudicDictionarySection {
    param($Document)
    $Document.Section
}
function Find-EudicVisibleResult {
    param($Window, $Name, $Type, $Entry, $MinimumHeight)
    if ($Entry -cne $Window.Document.Current.Name) { throw 'Marker used a different document title.' }
    if ($Window.Document.Section -ceq $Name) { return $true }
}
$document = [pscustomobject]@{
    Current = [pscustomobject]@{ Name = 'theater' }
    Section = 'a building with a stage'
}
$window = [pscustomobject]@{ Document = $document }
$window | Add-Member ScriptMethod FindFirst { $this.Document }
$step = [pscustomobject]@{ entry = 'theatre'; visible = 'a building with a stage' }
$type = [System.Windows.Automation.ControlType]::Text
$entries = @('theatre', 'theater')
if (Find-EudicStepDocument $window $step @('theatre') 'theater' $type) {
    throw 'An ordinary lookup accepted an alternate name.'
}
foreach ($title in $entries) {
    $document.Current.Name = $title
    foreach ($searchValue in $entries) {
        if (-not (Find-EudicStepDocument $window $step $entries $searchValue $type)) {
            throw "Rejected allowed title '$title' with search value '$searchValue'."
        }
    }
}
if (Find-EudicStepDocument $window $step $entries 'Theater' $type) {
    throw 'An unexpected search value passed.'
}
$document.Current.Name = 'Theatre'
if (Find-EudicStepDocument $window $step $entries 'theater' $type) {
    throw 'An unexpected document title passed.'
}
$document.Current.Name = 'theatre'
$document.Section = 'unrelated text'
if (Find-EudicStepDocument $window $step $entries 'theater' $type) {
    throw 'An expected title passed without the destination marker.'
}
$document.Section = $null
if (Find-EudicStepDocument $window $step $entries 'theater' $type) {
    throw 'A title without a Longman section passed.'
}
""".replace("SCRIPT_PATH", script_path)
        result = subprocess.run(
            [POWERSHELL, "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-Command", check],
            capture_output=True,
            text=True,
            errors="replace",
            timeout=30,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_powershell_loads_local_runner_without_launching_eudic(self):
        # The script rejects an empty scenario before starting lookups.
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            scenario = root / "empty-scenario.json"
            scenario.write_text("[]", encoding="utf-8")
            result = subprocess.run(
                [
                    POWERSHELL, "-NoProfile", "-NonInteractive", "-ExecutionPolicy",
                    "Bypass", "-File", str(SCRIPT), "-Local", "-EudicExe", POWERSHELL,
                    "-NavigationFile", str(scenario), "-OutDir", str(root / "screenshots"),
                ],
                capture_output=True,
                text=True,
                errors="replace",
                timeout=30,
            )
        output = result.stdout + result.stderr
        self.assertNotEqual(result.returncode, 0, output)
        self.assertIn("Using the dictionary already installed in Eudic.", output)
        self.assertIn("navigation scenario has no steps", output)

    def test_only_deploy_mode_prepares_dictionary_files(self):
        # Isolate deployment from the app and desktop commands.
        script_path = str(SCRIPT).replace("'", "''")
        check = r"""
$ErrorActionPreference = 'Stop'
$tokens = $null
$errors = $null
$script = [System.Management.Automation.Language.Parser]::ParseFile(
    'SCRIPT_PATH', [ref]$tokens, [ref]$errors)
if ($errors) { throw ($errors -join "`n") }

$parameters = @{}
foreach ($parameter in $script.ParamBlock.Parameters) {
    $parameters[$parameter.Name.VariablePath.UserPath] = $parameter
}
foreach ($name in @('Local', 'MdxDir', 'DictDir')) {
    $set = if ($name -eq 'Local') { 'Local' } else { 'Deploy' }
    $parameterSets = @($parameters[$name].Attributes.NamedArguments |
        Where-Object ArgumentName -eq 'ParameterSetName' |
        ForEach-Object { $_.Argument.Value })
    if ($parameterSets.Count -ne 1 -or $parameterSets[0] -ne $set) {
        throw "Expected -$name in parameter set $set"
    }
}

$mode = $script.EndBlock.Statements | Where-Object {
    $_ -is [System.Management.Automation.Language.IfStatementAst] -and
    $_.Clauses[0].Item1.Extent.Text -eq '$PSCmdlet.ParameterSetName -eq ''Local'''
}
if (-not $mode -or -not $mode.ElseClause) { throw 'Missing local/deploy branches' }
$deployment = $mode.ElseClause.Extent
foreach ($name in @('Initialize-Eudic', 'Find-DictDir', 'Copy-Item')) {
    $calls = @($script.FindAll({
        param($node)
        $node -is [System.Management.Automation.Language.CommandAst] -and
        $node.GetCommandName() -eq $name
    }, $true))
    if (-not $calls -or ($calls | Where-Object {
        $_.Extent.StartOffset -lt $deployment.StartOffset -or
        $_.Extent.EndOffset -gt $deployment.EndOffset
    })) { throw "Expected $name only in the deployment branch" }
}
$MdxDir = Join-Path 'TEST_ROOT' 'dictionary build'
$destination = Join-Path 'TEST_ROOT' 'deployed dictionary'
function Initialize-Eudic { }
function Find-DictDir { $destination }
function Write-Log { }
& ([scriptblock]::Create($deployment.Text.Substring(1, $deployment.Text.Length - 2)))
""".replace("SCRIPT_PATH", script_path)
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "dictionary build"
            deployed = Path(directory) / "deployed dictionary"
            source.mkdir()
            deployed.mkdir()
            extensions = (".mdx", ".mdd", ".css", ".js", ".jpg")
            expected = {f"LDOCE6EnEn{ext}": ext.encode() for ext in extensions}
            for name, data in {**expected, "LDOCE6EnEn.txt": b"source export"}.items():
                (source / name).write_bytes(data)
            result = subprocess.run(
                [POWERSHELL, "-NoProfile", "-NonInteractive", "-Command",
                 check.replace("TEST_ROOT", directory.replace("'", "''"))],
                capture_output=True,
                text=True,
                errors="replace",
                timeout=30,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertEqual({path.name: path.read_bytes() for path in deployed.iterdir()}, expected)
