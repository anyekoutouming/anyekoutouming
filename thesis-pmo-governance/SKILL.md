---
name: thesis-pmo-governance
description: Runs the thesis project governance workflow for PMO and file management in 01-thesis/新版本. Use when the user asks to run or optimize 项目管理、文件管理、归档治理、任务看板、当前任务同步、批量文件操作、清理临时文件、备份关键文件, or asks to enforce PMO mechanisms. It generates dashboard, checks structure hygiene, syncs current task, and provides file operations like archival, backup, cleanup, and batch organization.
---

# 论文项目 PMO 与文件治理执行 Skill

## 适用范围

- 工作区：`01-thesis/新版本/`
- PMO：`01-thesis/新版本/pmo/`
- 脚本：`01-thesis/新版本/scripts/`
- 关键文件：
  - `01-thesis/新版本/pmo/任务列表-待执行.md`
  - `01-thesis/新版本/pmo/项目看板-自动.md`
  - `01-thesis/新版本/pmo/当前任务-自动更新.txt`
  - `01-thesis/新版本/pmo/governance-config.json`
- 归档目录：`01-thesis/新版本/归档/`
- 备份目录：`01-thesis/新版本/归档/备份-YYYYMMDD/`

## 触发表述

当用户提到以下意图时执行本 Skill：

### PMO 与看板
- 项目管理机制、PMO 机制、管理体系落地
- 生成项目看板、同步当前任务、每日治理检查
- 执行治理脚本、运行 PMO 自动化

### 文件管理与归档
- 文件管理体系、归档治理、文件卫生检查
- apply 归档、批量归档、整理文件
- 清理临时文件、清理多余输出版
- 备份关键文件、创建备份
- 移动文件、复制文件、批量操作文件
- 整理目录结构、文件分类

## 执行规则

### 治理检查规则
1. 默认执行 **check 模式**（只检查、只生成看板，不移动文件）。
2. 只有用户明确说"归档/应用修复/apply"时，才执行 `-Mode apply`。
3. 任务同步脚本仅推送 **P0/P1 + [待执行]**，跳过 P2 与执行中任务。
4. 若发现脚本中文乱码导致 PowerShell 解析异常，先将脚本保存为 UTF-8 BOM 后重试。

### 文件操作安全规则
1. **删除文件前必须列出清单并要求用户确认**
2. **移动文件前显示预览：源路径 → 目标路径**
3. **备份操作自动创建时间戳目录：`归档/备份-YYYYMMDD/`**
4. **禁止操作以下目录：**
   - 系统关键目录（pmo/, scripts/）中的配置文件
   - 正在执行中的任务相关文件
   - README 和说明文档
5. **批量操作限制：单次不超过 50 个文件，超过需再次确认**

## 标准流程

### Step 1: 运行治理检查（必做）

```powershell
& "01-thesis/新版本/scripts/pmo-file-governance.ps1"
```

输出：
- 更新 `pmo/项目看板-自动.md`
- 检查目录完整性、关键文件、文件卫生

### Step 2: 同步当前任务（必做）

```powershell
& "01-thesis/新版本/scripts/poll-task-every-5min.ps1"
```

输出：
- 更新 `pmo/当前任务-自动更新.txt`

### Step 3: 读取并汇报（必做）

读取并汇报以下内容：

- `pmo/项目看板-自动.md`：
  - 待执行数、执行中数、已完成数
  - 下一条建议执行任务（P0/P1）
  - 缺失目录/文件
  - 建议归档项
- `pmo/当前任务-自动更新.txt`：当前建议执行任务

### Step 4: 仅在用户明确要求时执行 apply

```powershell
& "01-thesis/新版本/scripts/pmo-file-governance.ps1" -Mode apply
```

说明：
- apply 目前仅自动归档“多余输出版”（保留最新一份）
- 归档目录：`01-thesis/新版本/归档/过程文件-YYYYMMDD/`
---

## 文件管理扩展功能

### 功能 1：批量归档过程文件

**触发**：用户说"归档过程文件"、"整理临时文件"、"批量归档"

**操作流程**：
1. 扫描新版本根目录及子目录，识别临时/过程文件：
   - `*-temp-*.txt`
   - `*-临时*.txt`
   - `*-草稿*.txt`
   - `*-测试*.txt`
   - 多余的输出版本（保留最新一份）
2. 预览列表，要求用户确认
3. 移动到 `归档/过程文件-YYYYMMDD/`

**PowerShell 示例**：
```powershell
$baseDir = "01-thesis/新版本"
$dateTag = (Get-Date).ToString('yyyyMMdd')
$archiveDir = Join-Path $baseDir "归档\过程文件-$dateTag"

# 扫描临时文件
$patterns = @('*-temp-*.txt', '*-临时*.txt', '*-草稿*.txt', '*-测试*.txt')
$tempFiles = $patterns | ForEach-Object { 
    Get-ChildItem -Path $baseDir -Filter $_ -Recurse -File 
} | Where-Object { $_.DirectoryName -notmatch 'archive|归档|backup|备份' }

# 显示预览
Write-Host "找到 $($tempFiles.Count) 个临时文件：" -ForegroundColor Cyan
$tempFiles | ForEach-Object { Write-Host "  - $($_.FullName)" }

# 确认后移动
if (确认) {
    New-Item -ItemType Directory -Path $archiveDir -Force | Out-Null
    $tempFiles | ForEach-Object { 
        Move-Item -Path $_.FullName -Destination $archiveDir -Force 
    }
    Write-Host "已归档 $($tempFiles.Count) 个文件到 $archiveDir" -ForegroundColor Green
}
```

### 功能 2：备份关键文件

**触发**：用户说"备份关键文件"、"创建备份"、"备份当前版本"

**操作流程**：
1. 识别关键文件：
   - `窗的通透性研究-*.txt`（当前工作版本）
   - `pmo/任务列表-待执行.md`
   - `pmo/项目看板-自动.md`
   - `README-当前文件索引.md`
   - `项目管理机制说明.md`
2. 复制到 `归档/备份-YYYYMMDD-HHMMSS/`
3. 输出备份清单

**PowerShell 示例**：
```powershell
$baseDir = "01-thesis/新版本"
$timestamp = (Get-Date).ToString('yyyyMMdd-HHmmss')
$backupDir = Join-Path $baseDir "归档\备份-$timestamp"

# 关键文件列表
$keyFiles = @(
    (Get-ChildItem "$baseDir\窗的通透性研究-*.txt" | Sort-Object LastWriteTime -Descending | Select-Object -First 1).FullName,
    "$baseDir\pmo\任务列表-待执行.md",
    "$baseDir\pmo\项目看板-自动.md",
    "$baseDir\README-当前文件索引.md",
    "$baseDir\项目管理机制说明.md"
) | Where-Object { Test-Path $_ }

# 创建备份
New-Item -ItemType Directory -Path $backupDir -Force | Out-Null
$keyFiles | ForEach-Object {
    Copy-Item -Path $_ -Destination $backupDir -Force
    Write-Host "✓ 已备份: $(Split-Path $_ -Leaf)" -ForegroundColor Green
}

Write-Host "`n备份完成: $backupDir" -ForegroundColor Cyan
```

### 功能 3：清理多余输出版本

**触发**：用户说"清理输出版"、"只保留最新版本"、"删除旧输出版"

**操作流程**：
1. 扫描 `窗的通透性研究-输出版-*.txt`
2. 按时间排序，保留最新一份
3. 将其余移动到归档目录

**PowerShell 示例**：
```powershell
$baseDir = "01-thesis/新版本"
$dateTag = (Get-Date).ToString('yyyyMMdd')
$archiveDir = Join-Path $baseDir "归档\过程文件-$dateTag"

# 查找所有输出版
$outputFiles = Get-ChildItem "$baseDir\窗的通透性研究-输出版-*.txt" |
    Sort-Object LastWriteTime -Descending

if ($outputFiles.Count -gt 1) {
    $latest = $outputFiles[0]
    $toArchive = $outputFiles[1..($outputFiles.Count-1)]
    
    Write-Host "保留最新: $($latest.Name)" -ForegroundColor Green
    Write-Host "归档 $($toArchive.Count) 个旧版本：" -ForegroundColor Yellow
    $toArchive | ForEach-Object { Write-Host "  - $($_.Name)" }
    
    # 确认后归档
    if (确认) {
        New-Item -ItemType Directory -Path $archiveDir -Force | Out-Null
        $toArchive | Move-Item -Destination $archiveDir -Force
    }
}
```

### 功能 4：文件分类整理

**触发**：用户说"整理文件结构"、"按类型分类"、"文件分类"

**操作流程**：
1. 扫描根目录所有文件
2. 按扩展名和文件名模式分类
3. 建议移动到相应子目录（功能模块/窗的通透性研究-分章/等）
4. 预览后执行

**分类规则**：
```powershell
$classificationRules = @{
    '功能模块/*.md' = @('功能说明-*.md', '模块-*.md')
    '窗的通透性研究-分章/' = @('窗的通透性研究-第*.txt', '窗的通透性研究-章节*.txt')
    'pmo/' = @('任务*.md', '看板*.md', '*交接单*.md')
    'scripts/' = @('*.ps1', '*.bat', '*.py')
    '归档/杂项/' = @('*-废弃*.txt', '*-old*.txt')
}
```

### 功能 5：查找重复文件

**触发**：用户说"查找重复文件"、"检测重复"、"去重"

**操作流程**：
1. 计算文件 MD5/SHA256 哈希
2. 识别内容完全相同的文件
3. 展示重复组，建议保留哪个（按命名规范）
4. 用户确认后删除/归档重复项

**PowerShell 示例**：
```powershell
$baseDir = "01-thesis/新版本"
$files = Get-ChildItem $baseDir -Recurse -File | 
    Where-Object { $_.Extension -in @('.txt', '.md') }

# 计算哈希并分组
$hashGroups = $files | Group-Object { 
    (Get-FileHash $_.FullName -Algorithm SHA256).Hash 
} | Where-Object { $_.Count -gt 1 }

foreach ($group in $hashGroups) {
    Write-Host "`n重复文件组（$($group.Count) 个）：" -ForegroundColor Yellow
    $group.Group | ForEach-Object { 
        Write-Host "  - $($_.FullName) [$($_.LastWriteTime)]" 
    }
    # 建议保留最新/最符合命名规范的
}
```
## 结果回传模板

### 治理检查结果回传

执行后按以下结构回传：

1. 本次执行模式：`check` 或 `apply`
2. 任务态势摘要：总数/待执行/执行中/已完成
3. 下一条建议执行：任务名 + 依据
4. 结构完整性：缺失目录/文件
5. 文件卫生：输出版数量、多余输出版数量、建议归档项
6. 若 apply：列出实际归档文件清单

### 文件操作结果回传

执行文件管理操作后回传：

```
✓ 文件操作完成

操作类型: [归档/备份/清理/分类/去重]
操作模式: [预览/执行]

文件统计:
  - 扫描: X 个文件
  - 匹配: Y 个文件
  - 成功: Z 个文件
  - 跳过: N 个文件
  - 错误: M 个文件

目标位置: <目录路径>

详细清单:
  ✓ <文件1> → <目标1>
  ✓ <文件2> → <目标2>
  ✗ <文件3> - 错误原因

建议: [可选的后续建议]
```

## 故障处理

### 情况 1：脚本中文乱码报错

处理：

```powershell
$p = "01-thesis/新版本/scripts/pmo-file-governance.ps1"
$c = Get-Content -Path $p -Raw -Encoding UTF8
[System.IO.File]::WriteAllText((Resolve-Path $p), $c, [System.Text.UTF8Encoding]::new($true))
```

然后重试执行脚本。

### 情况 2：当前任务文件未更新

1. 确认 `pmo/任务列表-待执行.md` 是否存在 P0/P1 `[待执行]`
2. 若无，则 `pmo/当前任务-自动更新.txt` 写“当前无 P0/P1 待执行任务”是正常行为
### 情况 3：文件被占用无法移动

处理：
1. 检查文件是否被编辑器/其他程序打开
2. 关闭占用进程或使用 `-Force` 参数
3. 若仍失败，跳过该文件并记录到错误日志

```powershell
try {
    Move-Item -Path $file -Destination $target -Force -ErrorAction Stop
} catch {
    Write-Warning "文件被占用，跳过: $file"
    $errors += $file
}
```

### 情况 4：归档目录已存在同名文件

处理：
1. 检查文件内容是否相同（哈希对比）
2. 若相同：跳过，不重复归档
3. 若不同：追加时间戳后缀 `-HHMMSS`

```powershell
if (Test-Path $targetPath) {
    $hash1 = (Get-FileHash $sourcePath).Hash
    $hash2 = (Get-FileHash $targetPath).Hash
    if ($hash1 -eq $hash2) {
        Write-Host "文件已存在且内容相同，跳过" -ForegroundColor Yellow
        continue
    } else {
        $timestamp = (Get-Date).ToString('HHmmss')
        $name = [System.IO.Path]::GetFileNameWithoutExtension($targetPath)
        $ext = [System.IO.Path]::GetExtension($targetPath)
        $targetPath = Join-Path (Split-Path $targetPath) "$name-$timestamp$ext"
    }
}
```

### 情况 5：批量操作文件过多

处理：
1. 分批处理，每批最多 50 个文件
2. 每批后暂停，等待用户确认
3. 提供"全部确认"选项（风险高，慎用）

```powershell
$batchSize = 50
for ($i = 0; $i -lt $files.Count; $i += $batchSize) {
    $batch = $files[$i..[Math]::Min($i+$batchSize-1, $files.Count-1)]
    Write-Host "`n处理第 $(($i/$batchSize)+1) 批（$($batch.Count) 个文件）" -ForegroundColor Cyan
    # 显示清单并确认
    if (确认) {
        $batch | ForEach-Object { Move-Item ... }
    }
}
```
## 与现有 Skill 协同

### Skill 协作
- **thesis-task-execute**：执行任务列表中的具体任务
- **thesis-workflow-optimization**：工作流优化总控
- **xxiii8322766509-file-manager**：通用文件管理（本 skill 专注于论文项目特定的文件治理）
- **thesis-docx-auto**：docx 转换与读取，归档前先转换

### 功能定位
- **本 Skill 专注**：PMO 看板、文件治理、任务同步、论文项目特定的批量归档/备份/清理
- **通用文件操作**：跨项目的文件操作使用 file-manager skill
- **协同场景**：
  - 执行任务时发现临时文件 → 调用本 skill 归档
  - 重大版本修改前 → 调用本 skill 备份
  - 每日/每周例行检查 → 调用本 skill 治理检查

## 最佳实践

### 日常工作流
1. **每日开始**：运行 PMO 治理检查（check 模式）
2. **工作中**：专注任务执行，临时文件自然产生
3. **每日结束**：
   - 归档过程文件（apply 模式）
   - 备份关键文件（如有重大修改）
   - 更新任务看板

### 重要节点
- **提交论文前**：
  1. 备份当前版本
  2. 清理所有临时文件
  3. 检查文件结构完整性
  4. 验证归档目录完整

- **版本切换时**：
  1. 备份旧版本关键文件
  2. 归档所有过程文件
  3. 清理工作区
  4. 更新 README 索引

### 安全原则
1. **删除前必确认**：任何删除操作都需要用户明确确认
2. **备份优先**：重要操作前先备份
3. **批量操作分批**：超过 50 个文件分批确认
4. **保留最新**：归档时总是保留最新版本
5. **记录操作日志**：重要操作写入 `pmo/操作日志.md`
