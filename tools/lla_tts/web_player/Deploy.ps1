param(
    [switch]$PrepareOnly,
    [switch]$TestOnly
)
$ErrorActionPreference = 'Stop'

# Block releases before any Cloudflare request if the local regression suite fails.
$node = Get-Command node -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
if (!$node) { throw 'Node.js 24 or newer is required to run the player tests.' }
$testFile = Join-Path $PSScriptRoot 'player.test.cjs'
if (!(Test-Path -LiteralPath $testFile -PathType Leaf)) { throw "Missing required test file: $testFile" }
$browserDir = Join-Path $PSScriptRoot 'browser-tests'
foreach ($dependency in 'playwright-core', 'aplayer') {
    $module = Join-Path (Join-Path $browserDir 'node_modules') $dependency
    if (!(Test-Path -LiteralPath $module -PathType Container)) {
        throw 'Browser tests are not set up. From the repository root run: npm ci --prefix tools/lla_tts/web_player/browser-tests'
    }
}
$browserTest = Join-Path $browserDir 'player.browser.test.cjs'
& $node.Source --test $testFile $browserTest
if ($LASTEXITCODE -ne 0) { throw 'Player regression tests failed. No release was prepared or sent.' }
if ($TestOnly) { return }
$project = 'llaplayer'
$release = Join-Path ([IO.Path]::GetTempPath()) ('llaplayer-release-' + [guid]::NewGuid().ToString('N'))
$dist = Join-Path $release 'dist'
$files = 'index.html', 'playlist.json', '_worker.js'
foreach ($file in $files) {
    if (!(Test-Path -LiteralPath (Join-Path $PSScriptRoot $file) -PathType Leaf)) {
        throw "Missing required release file: $file"
    }
}
$catalog = Get-Content -LiteralPath (Join-Path $PSScriptRoot 'playlist.json') -Raw -Encoding utf8 | ConvertFrom-Json
$count = @($catalog.groups | ForEach-Object { $_.tracks } | Where-Object { $_ }).Count
if ($count -eq 0) { throw 'playlist.json has no tracks.' }
New-Item -ItemType Directory -Path $dist | Out-Null
foreach ($file in $files) {
    Copy-Item -LiteralPath (Join-Path $PSScriptRoot $file) -Destination $dist
}
Push-Location $release
try {
    & npx wrangler pages download config $project
    if ($LASTEXITCODE -ne 0) { throw 'Could not download the current Pages configuration.' }
    $config = Join-Path $release 'wrangler.toml'
    $toml = Get-Content -LiteralPath $config -Raw
    # Some Pages exports include an empty [placement] table for default placement.
    # Omit only empty tables; a configured placement mode must stay unchanged.
    $emptyPlacement = '(?m)^[ \t]*\[(?:env\.(?:production|preview)\.)?placement\][ \t]*(?:#[^\r\n]*)?(?:\r?\n|\z)(?=(?:[ \t]*(?:#[^\r\n]*)?\r?\n)*[ \t]*(?:\[|\z))'
    $emptyInlinePlacement = '(?m)^[ \t]*placement[ \t]*=[ \t]*\{[ \t]*\}[ \t]*(?:#[^\r\n]*)?(?:\r?\n|\z)'
    $toml = ($toml -replace $emptyPlacement, '') -replace $emptyInlinePlacement, ''
    function Has-ProductionBinding($text, $resource, $name) {
        $escape = [regex]::Escape($resource)
        $binding = [regex]::Escape($name)
        $pattern = '(?m)^\s*\[\[(?:env\.production\.)?' + $escape + '\]\]\s*\r?\n(?:[^\[\r\n][^\r\n]*\r?\n)*?[ \t]*binding\s*=\s*["'']' + $binding + '["'']'
        return $text -match $pattern
    }
    if (!(Has-ProductionBinding $toml 'r2_buckets' 'MEDIA') -or !(Has-ProductionBinding $toml 'd1_databases' 'DB')) {
        throw 'Stopped: the downloaded config does not declare the production MEDIA and DB bindings.'
    }
    $toml = 'pages_build_output_dir = "./dist"' + [Environment]::NewLine + ($toml -replace '(?m)^pages_build_output_dir\s*=.*\r?\n?', '')
    Set-Content -LiteralPath $config -Value $toml -Encoding utf8
    Write-Host "Prepared $count tracks: $($files -join ', ')"
    if ($PrepareOnly) {
        Write-Host "Local release package: $dist"
        return
    }
    & npx wrangler pages deploy .\dist --project-name $project --branch main
    if ($LASTEXITCODE -ne 0) { throw 'Pages deployment failed.' }
} finally {
    Pop-Location
}
