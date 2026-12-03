# Loaded by the shared screenshot runner when it receives a navigation scenario.
Add-Type -AssemblyName UIAutomationClient, UIAutomationTypes, WindowsBase, System.Windows.Forms
$script:EudicDictionaryName = 'LDOCE6 En-En'

function Wait-EudicElement {
  param([scriptblock]$Find, [string]$Description)
  $watch = [System.Diagnostics.Stopwatch]::StartNew()
  do {
    Assert-TimeLeft
    try {
      $match = & $Find
      if ($null -ne $match) { return $match }
    }
    catch [System.Windows.Automation.ElementNotAvailableException] {
      # Eudic replaces the result document during navigation.
    }
    Start-Sleep -Milliseconds 250
  } while ($watch.Elapsed.TotalSeconds -lt $WordTimeoutSec)
  throw "Timed out waiting for $Description."
}

function Get-EudicSearchBox {
  param($Window)
  $id = 'EudicApplicaiton.DictMainWindow.QWidget.QWidget.QWidget.EUMainToolContainer.EUTransparentToolBar.QFrame.EUComboBox.EULineEdit'
  $condition = [System.Windows.Automation.PropertyCondition]::new(
    [System.Windows.Automation.AutomationElement]::AutomationIdProperty, $id)
  $Window.FindFirst([System.Windows.Automation.TreeScope]::Descendants, $condition)
}

function Get-EudicResultDocument {
  param($Window, [string[]]$Entry)
  $element = [System.Windows.Automation.AutomationElement]
  $scope = [System.Windows.Automation.TreeScope]::Descendants
  $document = $Window.FindFirst($scope, [System.Windows.Automation.PropertyCondition]::new(
    $element::ControlTypeProperty, [System.Windows.Automation.ControlType]::Document))
  if ($null -eq $document) { return }
  # The search box changes before Qt replaces the old result document.
  if ($Entry -and $document.Current.Name -cnotin $Entry) { return }
  return $document
}

function Get-EudicDictionarySection {
  param($Document)
  $element = [System.Windows.Automation.AutomationElement]
  $heading = $Document.FindFirst([System.Windows.Automation.TreeScope]::Descendants,
    [System.Windows.Automation.AndCondition]::new(
      [System.Windows.Automation.PropertyCondition]::new($element::NameProperty, $script:EudicDictionaryName),
      [System.Windows.Automation.PropertyCondition]::new(
        $element::ControlTypeProperty, [System.Windows.Automation.ControlType]::Hyperlink)))
  if ($null -eq $heading) { return }
  # Qt nests the title link in a header, then the header and body in one section.
  $walker = [System.Windows.Automation.TreeWalker]::RawViewWalker
  $walker.GetParent($walker.GetParent($heading))
}

function Find-EudicVisibleResult {
  param($Window, [string]$Name, $Type, [string]$Entry, [int]$MinimumHeight, [int]$Index)
  $document = Get-EudicResultDocument $Window $Entry
  if ($null -eq $document) { return }
  $section = Get-EudicDictionarySection $document
  if ($null -eq $section) { return }
  $element = [System.Windows.Automation.AutomationElement]
  $scope = [System.Windows.Automation.TreeScope]::Descendants
  $conditions = [System.Windows.Automation.AndCondition]::new(
    [System.Windows.Automation.PropertyCondition]::new($element::NameProperty, $Name),
    [System.Windows.Automation.PropertyCondition]::new($element::ControlTypeProperty, $Type))
  $viewport = $document.Current.BoundingRectangle
  if ($null -eq $viewport -or $viewport.IsEmpty) { return }
  $position = 0
  foreach ($match in $section.FindAll($scope, $conditions)) {
    $position++
    if ($Index -and $position -ne $Index) { continue }
    $bounds = $match.Current.BoundingRectangle
    if ($null -ne $bounds -and -not $match.Current.IsOffscreen -and
        $bounds.Height -ge $MinimumHeight -and $viewport.IntersectsWith($bounds)) {
      return $match
    }
  }
}

function Select-EudicDictionary {
  param($Window, [IntPtr]$Handle, [string[]]$Entry, [string]$Query)
  $element = [System.Windows.Automation.AutomationElement]
  $scope = [System.Windows.Automation.TreeScope]::Descendants
  $treeItem = [System.Windows.Automation.PropertyCondition]::new(
    $element::ControlTypeProperty, [System.Windows.Automation.ControlType]::TreeItem)
  $condition = [System.Windows.Automation.AndCondition]::new(
    [System.Windows.Automation.PropertyCondition]::new($element::NameProperty, $script:EudicDictionaryName),
    $treeItem)
  $queryCondition = if ($Query) {
    [System.Windows.Automation.AndCondition]::new(
      [System.Windows.Automation.PropertyCondition]::new($element::NameProperty, $Query), $treeItem)
  }
  $requests = @{ selectedQuery = $false; expanded = $false }
  $item = Wait-EudicElement {
    $document = Get-EudicResultDocument $Window $Entry
    if (-not $document) {
      if ($queryCondition -and -not $requests.selectedQuery) {
        $current = Get-EudicResultDocument $Window
        $row = $Window.FindFirst($scope, $queryCondition)
        if ($current -and $row -and -not $row.Current.IsOffscreen) {
          Write-Log "Eudic opened '$($current.Current.Name)'. Selecting exact sidebar result '$Query'."
          Invoke-EudicClick $row $Handle -Mouse
          $requests.selectedQuery = $true
        }
      }
      return
    }
    $match = $Window.FindFirst($scope, $condition)
    if ($match -and -not $match.Current.IsOffscreen) { return $match }
    if ($requests.expanded) { return }

    $rowCondition = [System.Windows.Automation.AndCondition]::new(
      [System.Windows.Automation.PropertyCondition]::new($element::NameProperty, $document.Current.Name),
      $treeItem,
      [System.Windows.Automation.PropertyCondition]::new(
        [System.Windows.Automation.SelectionItemPattern]::IsSelectedProperty, $true))
    $row = $Window.FindFirst($scope, $rowCondition)
    if (-not $row -or $row.Current.IsOffscreen) { return }
    # Qt paints the disclosure arrow 12 logical pixels from the row's left edge.
    $bounds = $row.Current.BoundingRectangle
    $offset = 12 * [Win32]::GetDpiForWindow($Handle) / 96.0
    if ($bounds.IsEmpty -or $offset -le 0 -or $offset -ge $bounds.Width) { return }
    $arrow = [System.Windows.Point]::new($bounds.Left + $offset, $bounds.Top + $bounds.Height / 2)
    Write-Log "Clicking sidebar arrow for '$($document.Current.Name)' at $arrow."
    Invoke-EudicClick $row $Handle -Mouse -Point $arrow
    $requests.expanded = $true
  } "'$script:EudicDictionaryName' in the dictionary sidebar for '$($Entry -join "' or '")'"
  Invoke-EudicClick $item $Handle -Mouse
}

function Set-EudicTestWindow {
  param([IntPtr]$Handle)
  if ([Win32]::IsIconic($Handle) -or [Win32]::IsZoomed($Handle)) {
    [void][Win32]::ShowWindow($Handle, [Win32]::Restore)
  }
  $area = [System.Windows.Forms.Screen]::FromHandle($Handle).WorkingArea
  $dpi = [Win32]::GetDpiForWindow($Handle)
  if ($dpi -eq 0) { throw 'Could not determine the Eudic window DPI.' }
  # Keep the same layout as a 974x1040 window at 100% scaling.
  $scale = $dpi / 96.0
  $width = [int][Math]::Round(974 * $scale)
  $height = [int][Math]::Round(1040 * $scale)
  $left = $area.Left + [Math]::Max(0, [int](($area.Width - $width) / 2))
  $top = $area.Top + [Math]::Max(0, [int](($area.Height - $height) / 2))
  if (-not [Win32]::SetWindowPos($Handle, [IntPtr]::Zero, $left, $top, $width, $height, [Win32]::KeepZOrderAndFocus)) {
    throw "Could not set the Eudic test window to ${width}x${height} px."
  }
}

function Set-EudicForeground {
  param([IntPtr]$Handle)
  if ([Win32]::IsIconic($Handle)) {
    [void][Win32]::ShowWindow($Handle, [Win32]::Restore)
  }
  $foreground = [Win32]::GetForegroundWindow()
  # Windows can report no foreground window while activation is changing.
  for ($attempt = 0; $attempt -lt 20 -and $foreground -ne $Handle; $attempt++) {
    [void][Win32]::SetForegroundWindow($Handle)
    Start-Sleep -Milliseconds 100
    $foreground = [Win32]::GetForegroundWindow()
  }
  if ($foreground -eq $Handle) { return }
  throw "Could not focus Eudic (target HWND: $Handle, foreground HWND: $foreground). Keep the Windows desktop unlocked and the Eudic window visible."
}

function Invoke-EudicClick {
  param($Target, [IntPtr]$Handle, [switch]$Mouse, [System.Windows.Point]$Point)
  Set-EudicForeground $Handle
  $invoke = $null
  if (-not $Mouse -and
      $Target.TryGetCurrentPattern([System.Windows.Automation.InvokePattern]::Pattern, [ref]$invoke)) {
    $invoke.Invoke()
    return
  }
  if (-not $PSBoundParameters.ContainsKey('Point')) {
    $point = New-Object System.Windows.Point
    try {
      $hasClickablePoint = $Target.TryGetClickablePoint([ref]$point)
    }
    catch {
      # Qt can throw while resolving a clickable point.
      $hasClickablePoint = $false
    }
    if (-not $hasClickablePoint) {
      # Qt supplies bounds for elements without a clickable point.
      $bounds = $Target.Current.BoundingRectangle
      if ($bounds.IsEmpty -or $Target.Current.IsOffscreen) {
        throw "No visible bounds for '$($Target.Current.Name)'."
      }
      $point = [System.Windows.Point]::new($bounds.Left + $bounds.Width / 2, $bounds.Top + $bounds.Height / 2)
    }
  }
  if (-not [Win32]::SetPhysicalCursorPos([int]$point.X, [int]$point.Y)) {
    throw "Could not move to '$($Target.Current.Name)'."
  }
  [Win32]::mouse_event([Win32]::LeftDown, 0, 0, 0, [UIntPtr]::Zero)
  [Win32]::mouse_event([Win32]::LeftUp, 0, 0, 0, [UIntPtr]::Zero)
}

function Test-EudicStepResult {
  param($Window, $Step, $ResultType, [int]$MinimumHeight, [string]$DocumentEntry = $Step.entry)
  foreach ($marker in $Step.visible) {
    if (-not (Find-EudicVisibleResult $Window $marker $ResultType -Entry $DocumentEntry `
        -MinimumHeight $MinimumHeight)) { return $false }
  }
  $textType = [System.Windows.Automation.ControlType]::Text
  foreach ($marker in $Step.visibleText) {
    # The HTML separator can leave a leading space in the accessible name.
    $match = Find-EudicVisibleResult $Window $marker $textType -Entry $DocumentEntry
    if (-not $match) {
      $match = Find-EudicVisibleResult $Window " $marker" $textType -Entry $DocumentEntry
    }
    if (-not $match) { return $false }
  }
  foreach ($marker in $Step.hidden) {
    if (Find-EudicVisibleResult $Window $marker $textType -Entry $DocumentEntry) { return $false }
  }
  return $true
}

function Find-EudicStepDocument {
  param($Window, $Step, [string[]]$Entries, [string]$SearchValue, $ResultType, [int]$MinimumHeight)
  if ($SearchValue -cnotin $Entries) { return }
  $document = Get-EudicResultDocument $Window $Entries
  if ($document -and (Get-EudicDictionarySection $document) -and
      (Test-EudicStepResult $Window $Step $ResultType $MinimumHeight -DocumentEntry $document.Current.Name)) {
    return $document
  }
}

function Assert-EudicClickPrecondition {
  param($Window, $Step, [string]$Entry)
  if (-not $Step.before) { return }
  $expected = @{ entry = $Entry; visible = $Step.before.visible; hidden = $Step.before.hidden }
  $document = Get-EudicResultDocument $Window $Entry
  if (-not $document -or -not (Get-EudicDictionarySection $document) -or
      -not (Test-EudicStepResult $Window $expected ([System.Windows.Automation.ControlType]::Text))) {
    throw "Click precondition failed in '$Entry'. Expected text '$($expected.visible -join "', '")' visible and '$($expected.hidden -join "', '")' hidden."
  }
}

function Assert-EudicPlayback {
  param([int[]]$ProcessIds)
  $watch = [System.Diagnostics.Stopwatch]::StartNew()
  do {
    if ([EudicAudio]::PeakForProcesses($ProcessIds) -gt 0.001) { return }
    Start-Sleep -Milliseconds 40
  } while ($watch.Elapsed.TotalSeconds -lt 3)
  throw 'No audio output was detected in the Eudic process after clicking the pronunciation.'
}

function Test-EudicScenarioSkip {
  param($Item, [string]$RunMode, [string]$Path)
  $skip = $Item.PSObject.Properties['skip']
  if (-not $skip) { return $false }
  if ($skip.Value -isnot [array] -or
      @($skip.Value | Where-Object { $_ -cnotin @('all', 'local', 'regular', 'triggered') }).Count) {
    throw "The skip field in '$Path' must be an array of all, local, regular, or triggered."
  }
  return ('all' -cin $skip.Value -or $RunMode -cin $skip.Value)
}

function Get-EudicScenarioSteps {
  param([string]$Path, [string]$RunMode = 'triggered')
  $source = Get-Item -LiteralPath $Path
  $files = if ($source.PSIsContainer) {
    Get-ChildItem -LiteralPath $source.FullName -Filter 'test_*.json' -File | Sort-Object Name
  } else {
    $source
  }
  if (-not $files) { throw "No Eudic scenario files matching 'test_*.json' found in '$Path'." }
  foreach ($file in $files) {
    $fileSteps = Get-Content -LiteralPath $file.FullName -Raw -Encoding UTF8 | ConvertFrom-Json
    if (@($fileSteps).Count -eq 0) { throw "The Eudic navigation scenario has no steps in '$($file.FullName)'." }
    foreach ($item in $fileSteps) {
      $group = $item.PSObject.Properties['steps']
      $groupSkipped = $group -and (Test-EudicScenarioSkip $item $RunMode $file.FullName)
      $items = if ($group) { $group.Value } else { $item }
      foreach ($step in $items) {
        $stepSkipped = Test-EudicScenarioSkip $step $RunMode $file.FullName
        if ($groupSkipped -or $stepSkipped) {
          $step | Add-Member NoteProperty skipReason "Excluded by scenario for $RunMode run."
        }
        $step
      }
    }
  }
}

function Invoke-EudicNavigation {
  param([string]$ExePath, [string]$ScenarioPath, [string]$OutputPath,
    [ValidateSet('local', 'regular', 'triggered')][string]$RunMode = 'triggered', [switch]$HasMdd)
  $steps = @(Get-EudicScenarioSteps $ScenarioPath $RunMode)
  foreach ($step in $steps) {
    if ($step.skipReason) { continue }
    if ($step.requiresMdd -and -not ($HasMdd -or $RunMode -eq 'local')) {
      $step | Add-Member NoteProperty skipReason 'Dictionary MDD was not deployed.'
      continue
    }
    if ($step.action -notin @('search', 'click', 'back') -or -not $step.entry -or
        $null -eq $step.visible -or
        ($step.clickType -and $step.clickType -notin @('Text', 'Hyperlink', 'Image')) -or
        ($step.resultType -and $step.resultType -notin @('Text', 'Hyperlink', 'Image')) -or
        ($step.action -eq 'search' -and -not $step.text) -or
        ($step.action -eq 'click' -and ($null -eq $step.text -or (-not $step.text -and -not $step.clickType))) -or
        (-not $step.visible -and $step.resultType -ne 'Image')) {
      throw 'Each navigation step needs a search, click, or back action, an entry, and a visible result. Search and click also need text.'
    }
    if ($step.PSObject.Properties['alternateEntry'] -and ($step.action -ne 'search' -or
        $step.alternateEntry -isnot [string] -or [string]::IsNullOrWhiteSpace($step.alternateEntry) -or
        $step.alternateEntry -ceq $step.entry)) {
      throw 'alternateEntry must be a distinct nonempty entry name on a search step.'
    }
    if ($step.PSObject.Properties['clickIndex'] -and ($step.action -ne 'click' -or
        $step.clickIndex -isnot [int] -or $step.clickIndex -lt 1)) {
      throw 'clickIndex must be a positive integer on a click step.'
    }
  }
  $activeSteps = @($steps | Where-Object { -not $_.skipReason })
  if ($activeSteps.audio) { Add-Type -Path (Join-Path $PSScriptRoot 'eudic_audio.cs') }

  $proc = $null
  if ($activeSteps.Count) {
    $processName = [IO.Path]::GetFileNameWithoutExtension($ExePath)
    $proc = Get-Process -Name $processName -ErrorAction SilentlyContinue |
      Where-Object { $_.Path -eq $ExePath -and $_.MainWindowHandle -ne [IntPtr]::Zero } |
      Select-Object -First 1
    if (-not $proc) { $proc = Start-Process -FilePath $ExePath -WindowStyle Normal -PassThru }
    $handle = Wait-EudicElement {
      $proc.Refresh()
      if ($proc.HasExited) { throw 'Eudic exited during startup.' }
      if ($proc.MainWindowHandle -ne [IntPtr]::Zero) { $proc.MainWindowHandle }
    } 'the Eudic main window'
    Set-EudicTestWindow $handle
    $window = [System.Windows.Automation.AutomationElement]::FromHandle($handle)
    $valuePattern = [System.Windows.Automation.ValuePattern]::Pattern
  }
  $results = @()
  $failed = $false
  $lastEntry = $null
  $number = 0
  foreach ($step in $steps) {
    $description = if ($step.label) { $step.label } else { $step.text }
    if ($step.action -eq 'back') { $description = $step.entry }
    $result = [ordered]@{ action = $step.action; text = $description; entry = $step.entry; visible = $step.visible }
    if ($step.skipReason) {
      $result.status = 'SKIP'
      $result.detail = $step.skipReason
      $results += [pscustomobject]$result
      Write-Log "SKIP $($step.action) '${description}': $($step.skipReason)"
      continue
    }
    $number++
    $shot = '{0:D2}-{1}.png' -f $number, $step.action
    $entries = @($step.entry)
    if ($step.alternateEntry) {
      $entries += $step.alternateEntry
      $result.alternateEntry = $step.alternateEntry
    }
    if ($step.clickIndex) { $result.clickIndex = $step.clickIndex }
    $expected = "'$($entries -join "' or '")' with '$($step.visible -join "', '")' visible and '$($step.hidden -join "', '")' hidden"
    if ($step.visibleText) {
      $result.visibleText = $step.visibleText
      $expected += " and text '$($step.visibleText -join "', '")' visible"
    }
    $minimumHeight = $step.minimumHeight
    try {
      if ($step.action -eq 'search') {
        $search = Wait-EudicElement { Get-EudicSearchBox $window } 'the Eudic search box'
        Set-EudicForeground $handle
        $search.SetFocus()
        $search.GetCurrentPattern($valuePattern).SetValue([string]$step.text)
        if (-not $search.Current.HasKeyboardFocus) { throw 'The Eudic search box did not receive focus.' }
        [System.Windows.Forms.SendKeys]::SendWait('{ENTER}')
        Select-EudicDictionary $window $handle $entries -Query $step.text
        $resultType = [System.Windows.Automation.ControlType]::Hyperlink
      } elseif ($step.action -eq 'back') {
        Set-EudicForeground $handle
        [System.Windows.Forms.SendKeys]::SendWait('%{LEFT}')
        $resultType = [System.Windows.Automation.ControlType]::Hyperlink
      } else {
        $clickType = [System.Windows.Automation.ControlType]::Hyperlink
        if ($step.clickType) { $clickType = [System.Windows.Automation.ControlType]::($step.clickType) }
        $target = Wait-EudicElement {
          Find-EudicVisibleResult $window $step.text $clickType -Entry $lastEntry `
            -MinimumHeight $step.clickMinimumHeight -Index $step.clickIndex
        } "the $($clickType.ProgrammaticName) '$($step.text)'"
        if ($step.imageGrows) {
          $minimumHeight = [Math]::Ceiling($target.Current.BoundingRectangle.Height * 1.25)
        }
        if ($step.audio) {
          # Qt WebEngine can render sound in a subprocess.
          $audioProcessIds = @($proc.Id) + @(Get-CimInstance Win32_Process -Filter (
            "ParentProcessId = $($proc.Id) AND Name = 'QtWebEngineProcess.exe'") |
            ForEach-Object ProcessId)
          if ([EudicAudio]::PeakForProcesses($audioProcessIds) -gt 0.001) {
            throw 'Eudic is already playing audio before the pronunciation click.'
          }
        }
        Assert-EudicClickPrecondition $window $step $lastEntry
        Invoke-EudicClick $target $handle
        if ($step.audio) { Assert-EudicPlayback $audioProcessIds }
        $resultType = [System.Windows.Automation.ControlType]::Text
      }
      if ($step.resultType) { $resultType = [System.Windows.Automation.ControlType]::($step.resultType) }

      $document = Wait-EudicElement {
        $search = Get-EudicSearchBox $window
        if ($search) {
          Find-EudicStepDocument $window $step $entries ($search.GetCurrentPattern($valuePattern).Current.Value) `
            $resultType $minimumHeight
        }
      } $expected
      $lastEntry = $document.Current.Name
      Get-Screenshot -WindowHandle $handle -Path (Join-Path $OutputPath $shot)
      if ($step.alternateEntry) { $result.documentEntry = $lastEntry }
      $result.screenshot = $shot
      $result.status = 'PASS'
      Write-Log "PASS $($step.action) '$description' ($shot)"
    }
    catch {
      $failed = $true
      $result.status = 'FAIL'
      $result.detail = $_.Exception.Message
      Write-Log "FAIL $($step.action) '${description}': $($result.detail)" 'ERROR'
      $failureShot = 'stages/{0:D2}-{1}-failed.png' -f $number, $step.action
      try {
        Get-Screenshot -WindowHandle $handle -Path (Join-Path $OutputPath $failureShot)
        $result.screenshot = $failureShot
      }
      catch { Write-Log "Could not capture navigation failure screenshot: $_" 'WARN' }
    }
    $results += [pscustomobject]$result
    if ($failed) { break }
  }
  $summary = [ordered]@{ process_id = $proc.Id; mode = $RunMode; total = $activeSteps.Count; results = $results }
  $summary | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $OutputPath 'summary.json') -Encoding utf8
  return [int]$failed
}
