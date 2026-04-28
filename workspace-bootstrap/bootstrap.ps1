# workspace-bootstrap.ps1 — 新工作区 Python 环境一键初始化
# 从 ~/.agents/skills/workspace-bootstrap/ 复制到项目 scripts/ 后运行
# 用法：.\scripts\bootstrap.ps1  （在工作区根目录执行）

param(
    [string]$PythonVersion = "",   # 可选：指定 Python 版本，如 "3.11"
    [switch]$Force                 # 强制重建 .venv
)

$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot  # 工作区根目录

function Write-Step($msg) { Write-Host "`n== $msg ==" -ForegroundColor Cyan }
function Write-OK($msg)   { Write-Host "  [OK] $msg" -ForegroundColor Green }
function Write-WARN($msg) { Write-Host "  [WARN] $msg" -ForegroundColor Yellow }
function Write-FAIL($msg) { Write-Host "  [FAIL] $msg" -ForegroundColor Red; exit 1 }

Set-Location $Root

# ── Step 1: 诊断 ─────────────────────────────────────────────────
Write-Step "Step 1: 环境诊断"

$hasVenv   = Test-Path ".venv\Scripts\python.exe"
$hasSettings = Test-Path ".vscode\settings.json"
$hasReqs   = Test-Path "requirements.txt"

if ($hasVenv)     { Write-OK ".venv 存在" }     else { Write-WARN ".venv 不存在，将创建" }
if ($hasSettings) { Write-OK ".vscode/settings.json 存在" } else { Write-WARN "缺少 .vscode/settings.json，将创建" }
if ($hasReqs)     { Write-OK "requirements.txt 存在" }     else { Write-WARN "缺少 requirements.txt" }

# ── Step 2: 创建 .venv ──────────────────────────────────────────
Write-Step "Step 2: 创建 .venv"

if (-not $hasVenv -or $Force) {
    $uvAvailable = Get-Command uv -ErrorAction SilentlyContinue
    if ($uvAvailable) {
        if ($PythonVersion) {
            uv venv .venv --python $PythonVersion
        } else {
            uv venv .venv
        }
        Write-OK "uv venv 创建完成"
    } else {
        python -m venv .venv
        Write-OK "python -m venv 创建完成（建议安装 uv 加速）"
    }
} else {
    Write-OK ".venv 已存在，跳过创建"
}

$pythonExe = "$Root\.venv\Scripts\python.exe"
if (-not (Test-Path $pythonExe)) { Write-FAIL "python.exe 未找到，venv 创建失败" }

# ── Step 3: 写入 .vscode/settings.json ──────────────────────────
Write-Step "Step 3: 配置 .vscode/settings.json"

if (-not (Test-Path ".vscode")) { New-Item -ItemType Directory ".vscode" | Out-Null }

if (-not $hasSettings) {
    $settingsContent = @"
{
  "python.defaultInterpreterPath": "`${workspaceFolder}\\.venv\\Scripts\\python.exe",
  "python.terminal.activateEnvironment": true
}
"@
    $settingsContent | Set-Content ".vscode\settings.json" -Encoding UTF8
    Write-OK ".vscode/settings.json 已创建"
} else {
    $settings = Get-Content ".vscode\settings.json" -Raw
    $needsUpdate = $false
    if ($settings -notmatch "defaultInterpreterPath") {
        Write-WARN "settings.json 缺少 defaultInterpreterPath，请手动补充"
        $needsUpdate = $true
    }
    if ($settings -notmatch "activateEnvironment") {
        Write-WARN "settings.json 缺少 activateEnvironment，请手动补充"
        $needsUpdate = $true
    }
    if (-not $needsUpdate) { Write-OK "settings.json 字段完整" }
}

# ── Step 4: 安装依赖 ─────────────────────────────────────────────
Write-Step "Step 4: 安装依赖"

$uvAvailable = Get-Command uv -ErrorAction SilentlyContinue

if ($hasReqs) {
    if ($uvAvailable) {
        & $pythonExe -m pip install --quiet uv 2>$null
        uv pip install -r requirements.txt --python $pythonExe
    } else {
        & $pythonExe -m pip install -r requirements.txt --quiet
    }
    Write-OK "依赖安装完成（来自 requirements.txt）"
} else {
    Write-WARN "无 requirements.txt，安装基础依赖..."
    & $pythonExe -m pip install pyyaml requests openpyxl python-docx --quiet
    # 写出 requirements.txt
    & $pythonExe -m pip freeze | Set-Content "requirements.txt" -Encoding UTF8
    Write-OK "基础依赖安装完成，requirements.txt 已生成"
}

# ── Step 5: 验证 ────────────────────────────────────────────────
Write-Step "Step 5: 验证"

$result = & $pythonExe -c "import yaml, requests, openpyxl; print('OK')" 2>&1
if ($result -eq "OK") {
    Write-OK "核心包验证通过（yaml / requests / openpyxl）"
} else {
    Write-WARN "验证失败：$result"
}

Write-Host ""
Write-Host "Bootstrap 完成！" -ForegroundColor Green
Write-Host "下一步：在 VS Code 中按 Ctrl+Shift+P → 'Python: Select Interpreter' 选择 .venv" -ForegroundColor DarkGray
