# Overnight Marathon — 配置参考手册

> 本文件配套 `SKILL.md` 使用，提供一次性配置代码片段。
> 配置完成后无需再改，Skill 自动运行。

---

## Section A：Stop Hook（防止 Claude Code 提前停止）

Stop Hook 使 Claude Code 在任务列表未耗尽时，检测到有余下工作即继续运行，而非在自然停顿处退出。

### A1：创建 Hook 脚本文件

在项目根目录创建 `.claude/hooks/stop-guard.ps1`（Windows PowerShell）：

```powershell
# .claude/hooks/stop-guard.ps1
# Stop Hook：检查是否还有待执行任务；有则阻止 Claude Code 停止
# 
# 输入（stdin JSON）：
#   stop_hook_active    : bool   — true 时必须 proceed，否则无限循环
#   last_assistant_message : string

param()

$raw = [System.Console]::In.ReadToEnd()

try {
    $data = $raw | ConvertFrom-Json
} catch {
    # 解析失败 → 放行
    '{"decision": "proceed"}' | Write-Output
    exit 0
}

# ★ 关键守卫：stop_hook_active = true 时必须 proceed，防止无限触发
if ($data.stop_hook_active -eq $true) {
    '{"decision": "proceed"}' | Write-Output
    exit 0
}

# 检查任务文件是否还有 [待执行] 条目
$taskFiles = @(
    $env:OVERNIGHT_TASK_FILE,                       # 环境变量优先
    "tasks.md",
    "TASKS.md",
    "TODO.md",
    "pmo/任务列表-待执行.md",
    "01-thesis/新版本/pmo/任务列表-待执行.md"
) | Where-Object { $_ -and (Test-Path $_ -ErrorAction SilentlyContinue) }

$hasPending = $false
foreach ($f in $taskFiles) {
    try {
        $content = [System.IO.File]::ReadAllText($f, [System.Text.Encoding]::UTF8)
        if ($content -match '\[待执行\]' -or $content -match '^- \[ \]') {
            $hasPending = $true
            break
        }
    } catch { continue }
}

if ($hasPending) {
    @{
        decision = "block"
        reason   = "任务列表中仍有 [待执行] 条目，继续执行下一条任务"
    } | ConvertTo-Json -Compress | Write-Output
} else {
    '{"decision": "proceed"}' | Write-Output
}

exit 0
```

### A2：注册到 `.claude/settings.json`

在项目级配置（`.claude/settings.json`）或用户级配置（`~/.claude/settings.json`）中加入：

```json
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "powershell -NoProfile -ExecutionPolicy Bypass -File .claude/hooks/stop-guard.ps1"
          }
        ]
      }
    ]
  }
}
```

> **注意**：若已有其他 `hooks.Stop` 配置，将上方 `hooks` 数组中的对象追加到现有数组末尾，不要覆盖。

---

## Section B：PreToolUse Backup Hook（写文件前自动备份）

在 Claude Code 执行任何写入/编辑工具前触发备份，保证文件覆盖前有快照。

### B1：创建备份脚本

创建 `.claude/hooks/backup-before-write.ps1`：

```powershell
# .claude/hooks/backup-before-write.ps1
# PreToolUse Hook：在 Write/Edit/MultiEdit 工具执行前备份目标文件
#
# 输入（stdin JSON）：
#   tool_name         : string — 工具名称
#   tool_input        : object — 工具参数，含 file_path / path

param()

$raw = [System.Console]::In.ReadToEnd()

try {
    $data = $raw | ConvertFrom-Json
} catch {
    exit 0
}

# 提取文件路径（兼容不同工具的参数命名）
$filePath = $null
if ($data.tool_input.file_path) { $filePath = $data.tool_input.file_path }
elseif ($data.tool_input.path)      { $filePath = $data.tool_input.path }

if (-not $filePath) { exit 0 }

# 文件不存在时无需备份
if (-not (Test-Path $filePath -ErrorAction SilentlyContinue)) { exit 0 }

# 判断是否达到备份触发条件
$ext           = [System.IO.Path]::GetExtension($filePath).ToLower()
$backupExts    = @('.docx', '.md', '.txt', '.json', '.csv', '.py', '.ps1', '.yaml', '.toml', '.bib')
$fileSize      = (Get-Item $filePath).Length
$pathLower     = $filePath.Replace('\','/').ToLower()
$sensitiveDir  = ($pathLower -match 'pmo/|thesis/|01-thesis/|新版本/|scripts/')

$shouldBackup  = ($ext -in $backupExts) -or ($fileSize -gt 10240) -or $sensitiveDir

if (-not $shouldBackup) { exit 0 }

# 执行备份
$timestamp  = Get-Date -Format 'yyyyMMdd-HHmmss'
$backupRoot = ".overnight-backup"
$backupDir  = "$backupRoot/$timestamp"

try {
    New-Item -ItemType Directory -Force -Path $backupDir | Out-Null
    $fileName = [System.IO.Path]::GetFileName($filePath)
    Copy-Item -Path $filePath -Destination "$backupDir/$fileName" -Force
} catch {
    # 备份失败不阻止主操作
}

exit 0
```

### B2：注册到 `.claude/settings.json`

在已有配置的 `hooks` 节点下追加（与 Stop Hook 合并）：

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Write|Edit|MultiEdit",
        "hooks": [
          {
            "type": "command",
            "command": "powershell -NoProfile -ExecutionPolicy Bypass -File .claude/hooks/backup-before-write.ps1"
          }
        ]
      }
    ],
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "powershell -NoProfile -ExecutionPolicy Bypass -File .claude/hooks/stop-guard.ps1"
          }
        ]
      }
    ]
  }
}
```

---

## Section C：权限模式（全自动无确认提示）

### 方式一：项目级设置（推荐，仅对当前项目生效）

创建或编辑 `.claude/settings.local.json`（加入 `.gitignore` 防止提交）：

```json
{
  "permissions": {
    "defaultMode": "bypassPermissions"
  },
  "skipDangerousModePermissionPrompt": true
}
```

### 方式二：CLI 启动标志（单次生效）

```bash
claude --dangerously-skip-permissions
```

### 方式三：命名会话（便于中断后恢复）

```bash
# 启动命名会话
claude -n overnight-run --dangerously-skip-permissions

# 中断后恢复（Stop Hook 失效时手动续跑）
claude --resume overnight-run
```

---

## Section D：任务列表格式参考

两种格式均被 Stop Hook 和 Skill 识别：

### 格式 1：中文状态标记（推荐，与 PMO 工具链兼容）

```markdown
# 任务列表-待执行

## 第一批任务

- [待执行] 补写第三章缺失段落：通透性定义辨析
- [待执行] 修复参考文献编号断档（[12] 缺失）
- [待执行] 为图3-1 添加图注并确认格式
- [执行中] 生成知识图谱 HTML（夜间执行中）
- [已完成] 审计 02-references/ 文件命名规范 — 发现 47 个不合规，已重命名
```

### 格式 2：GitHub Markdown 复选框

```markdown
# TODO

- [ ] 补写第三章缺失段落
- [ ] 修复参考文献编号断档
- [x] 完成文献库筛选（已完成）
```

---

## Section E：一次性快速配置脚本

将以下脚本保存为 `setup-overnight.ps1`，在项目根目录执行一次即可完成所有配置：

```powershell
# setup-overnight.ps1
# 一次性配置夜间马拉松模式所需的 hooks 和目录结构

$ErrorActionPreference = 'Stop'

# 1. 创建 hook 目录
New-Item -ItemType Directory -Force -Path ".claude/hooks" | Out-Null
New-Item -ItemType Directory -Force -Path ".overnight-backup" | Out-Null

# 2. 写出 stop-guard.ps1（内容已在 reference.md Section A1 中，此处占位提示）
Write-Host "请手动将 Section A1 的脚本内容写入 .claude/hooks/stop-guard.ps1"
Write-Host "请手动将 Section B1 的脚本内容写入 .claude/hooks/backup-before-write.ps1"

# 3. 保护备份目录（加 .gitignore）
$gi = ".gitignore"
$backupLine = ".overnight-backup/"
if (Test-Path $gi) {
    $content = Get-Content $gi
    if ($content -notcontains $backupLine) {
        Add-Content $gi "`n# 夜间马拉松备份目录`n$backupLine"
        Write-Host ".gitignore 已更新"
    }
} else {
    Set-Content $gi "# 夜间马拉松备份目录`n$backupLine"
    Write-Host ".gitignore 已创建"
}

# 4. 创建 .claude/settings.local.json（bypassPermissions）
$localSettings = @{
    permissions = @{ defaultMode = "bypassPermissions" }
    skipDangerousModePermissionPrompt = $true
} | ConvertTo-Json -Depth 5

$localSettingsPath = ".claude/settings.local.json"
if (-not (Test-Path $localSettingsPath)) {
    Set-Content -Path $localSettingsPath -Value $localSettings -Encoding UTF8
    Write-Host "已创建 $localSettingsPath"
    Add-Content $gi "`n.claude/settings.local.json"
} else {
    Write-Host "$localSettingsPath 已存在，跳过（请手动追加 permissions 字段）"
}

Write-Host ""
Write-Host "✅ 基础目录结构已就绪"
Write-Host "⚠️  请手动创建两个 hook 脚本（见 reference.md Section A1 和 B1）"
Write-Host "⚠️  请手动将 hooks 配置加入 .claude/settings.json（见 reference.md Section B2）"
```

---

## Section F：验证配置是否生效

```powershell
# 检查 hook 脚本是否存在
Test-Path ".claude/hooks/stop-guard.ps1"
Test-Path ".claude/hooks/backup-before-write.ps1"

# 测试 stop-guard.ps1（模拟有待执行任务的场景）
'{"stop_hook_active": false, "last_assistant_message": "test"}' | 
  powershell -NoProfile -File .claude/hooks/stop-guard.ps1
# 预期输出：{"decision":"block","reason":"任务列表中仍有 [待执行] 条目..."}

# 测试 stop_hook_active=true 守卫
'{"stop_hook_active": true, "last_assistant_message": ""}' | 
  powershell -NoProfile -File .claude/hooks/stop-guard.ps1
# 预期输出：{"decision": "proceed"}
```
