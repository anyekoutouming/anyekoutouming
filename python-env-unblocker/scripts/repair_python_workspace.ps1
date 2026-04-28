param(
    [string]$WorkspacePath = (Get-Location).Path
)

$ErrorActionPreference = 'Stop'
Set-Location $WorkspacePath

$venvPython = Join-Path $WorkspacePath '.venv\Scripts\python.exe'
$vscodeDir = Join-Path $WorkspacePath '.vscode'
$settingsPath = Join-Path $vscodeDir 'settings.json'

if (-not (Test-Path $vscodeDir)) {
    New-Item -ItemType Directory -Path $vscodeDir | Out-Null
}

if (-not (Test-Path $venvPython)) {
    if (Get-Command uv -ErrorAction SilentlyContinue) {
        uv venv .venv
    }
    else {
        py -3 -m venv .venv
    }
}

$settings = @{
    'python.defaultInterpreterPath' = '${workspaceFolder}\\.venv\\Scripts\\python.exe'
    'python.terminal.activateEnvironment' = $true
    'python.analysis.extraPaths' = @('${workspaceFolder}')
} | ConvertTo-Json -Depth 5

Set-Content -Path $settingsPath -Value $settings -Encoding UTF8

Write-Host 'Workspace settings written to:' $settingsPath
Write-Host 'Interpreter verification:'
& $venvPython -c "import sys; print(sys.executable); print(sys.version)"
