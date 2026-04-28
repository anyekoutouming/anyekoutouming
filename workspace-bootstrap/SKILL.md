# workspace-bootstrap Skill

## 触发场景
- 用户说"帮我初始化 Python 环境"、"新工作区配置"、"venv 卡住了"、"解释器选不上"
- 打开新工作区后 VS Code 提示"Select Interpreter"
- 终端中 `import xxx` 报 `ModuleNotFoundError`
- 需要在新项目复用已有 venv + 依赖

---

## 执行流程

### Step 1 — 环境诊断（先做）
检查以下文件是否存在：
1. `.venv/Scripts/python.exe`（Windows）或 `.venv/bin/python`（macOS/Linux）
2. `.vscode/settings.json`，且包含 `python.defaultInterpreterPath`
3. `requirements.txt`

```powershell
# Windows 快速诊断
Test-Path .venv\Scripts\python.exe
Test-Path .vscode\settings.json
Test-Path requirements.txt
```

### Step 2 — 创建 .venv（如不存在）
优先使用 `uv`（更快），回退到 `python -m venv`：

```powershell
# 方式 A：uv（推荐）
uv venv .venv

# 方式 B：系统 Python 回退
python -m venv .venv
```

### Step 3 — 写入 .vscode/settings.json（如不存在或缺字段）
```json
{
  "python.defaultInterpreterPath": "${workspaceFolder}\\.venv\\Scripts\\python.exe",
  "python.terminal.activateEnvironment": true
}
```
> **关键**：缺少这两行是"解释器卡住"的最常见原因。

### Step 4 — 安装依赖
```powershell
# 激活 venv
.venv\Scripts\Activate.ps1

# 如有 requirements.txt
uv pip install -r requirements.txt
# 或
.venv\Scripts\python.exe -m pip install -r requirements.txt

# 无 requirements.txt 时安装核心依赖
uv pip install pyyaml requests openpyxl python-docx
```

### Step 5 — 冻结依赖（首次或更新后）
```powershell
.venv\Scripts\python.exe -m pip freeze > requirements.txt
```

---

## 常见问题速查

| 症状 | 根因 | 修复 |
|------|------|------|
| VS Code 弹"Select Interpreter" | 缺 `.vscode/settings.json` | 执行 Step 3 |
| 终端里 `python` 是系统版本 | `activateEnvironment: false` 或 settings 缺失 | 执行 Step 3 |
| `import requests` 失败 | venv 未激活 / 包未装 | `uv pip install requests` |
| ✅/❌ 引发 UnicodeEncodeError | Windows 控制台编码 | 脚本开头加 `$env:PYTHONUTF8=1` 或 Python 里 `sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')` |
| `.venv` 找不到但磁盘有 | 路径含空格未引号包裹 | settings.json 用 `${workspaceFolder}` 变量，避免硬编码路径 |

---

## 一键 Bootstrap 脚本
调用项目内的 `scripts/bootstrap_workspace.ps1`（或从该 Skill 目录复制 `bootstrap.ps1` 到项目）：

```powershell
# 从 Skill 目录复制模板到新项目
Copy-Item "$env:USERPROFILE\.agents\skills\workspace-bootstrap\bootstrap.ps1" .\scripts\
.\scripts\bootstrap.ps1
```

---

## 验证成功
执行完成后确认：
```powershell
.venv\Scripts\python.exe -c "import yaml, requests, openpyxl; print('OK')"
```
输出 `OK` 即为成功。
