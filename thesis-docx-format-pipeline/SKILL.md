---
name: thesis-docx-format-pipeline
description: Rebuilds and finalizes thesis docx files in this repository using the verified pipeline: txt→docx rebuild, heading cleanup, reference cleanup, superscript citations, citation consistency audit, citation self-check, reference renumbering, and optional marathon citation enhancement. Use when the user asks to 写回 docx, 全文重建, 格式收口, 参考文献净化, 角标引注, 引注一致性检查, 重编号, 引用治理, or to continue thesis docx formatting/finalization.
---

# 论文 DOCX 重建与格式收口

## 职责定位（格式主路由）

本 Skill 负责“文档重建与格式收口”。

负责：
1. txt -> docx 重建。
2. 标题、题注、版式收口。
3. 角标引注样式与一致性审计产物生成。
4. PDF 视觉巡检准备与执行。

不负责（委托）：
1. A/B/C/D 未引分类处置。
2. 参考文献重编号与断档消除。
3. 正文任务主意图抽取与内容层判断。

上述两项统一委托 `thesis-citation-governance`。

正文任务的意图与多 Skill 字段交接统一参考：

- `docs/workflow-governance/writing-intent-card-protocol.md`
- `docs/workflow-governance/skill-parameter-contract.md`

## 适用场景

当用户提出以下意图时，自动使用本技能：

- 将最新版 txt 写回到旧模板 docx
- 全文重建 docx，而不是片段映射写回
- 修复标题编号、重复序号、题注、参考文献、角标引注
- 继续已有 docx 格式工作
- 做正文引注与参考文献一致性审计
- 引用自检（查找未引条目 / 悬空引注）
- 参考文献重编号（消除断档，恢复连续序号）
- 图表资源补充、题注样式修复、图表写回回归测试

## 图表资源（网络检索）

1. Mermaid（流程图/机制图）
- https://github.com/mermaid-js/mermaid
- https://github.com/mermaid-js/mermaid-cli

2. draw.io / diagrams.net（可编辑图版）
- https://github.com/hediet/vscode-drawio

3. Plotly（交互图表）
- https://github.com/plotly/plotly.py

4. pyecharts（中文生态图表）
- https://github.com/pyecharts/pyecharts
- https://github.com/pyecharts/pyecharts-gallery

5. SciencePlots（学术图风格）
- https://github.com/garrettj403/SciencePlots

> 用法建议：先在 Python 侧生成高分辨率 PNG/SVG，再在 DOCX 流程中做题注、编号与版式统一。

## 本项目已验证可用的主流程

### 1. 全文重建

使用模板保留前后置结构，将正文整段替换：

```powershell
.venv\Scripts\python.exe scripts\thesis\txt_to_docx_rebuild.py \
  --template "01-thesis/新版本/20260223窗的通透性研究  - 副本.docx" \
  --txt "01-thesis/新版本/窗的通透性研究-主稿-20260310.txt" \
  --body-start-anchor "绪论" \
  --body-end-anchor "参考文献" \
  --out "01-thesis/新版本/窗的通透性研究-全文重建-YYYYMMDD.docx" \
  --audit-report "01-thesis/新版本/全文重建审计报告-YYYYMMDD.json"
```

脚本：
- scripts/thesis/txt_to_docx_rebuild.py

### 2. 标题与轻量格式收口

清理标题中的手打编号，避免与自动编号叠加：

```powershell
.venv\Scripts\python.exe scripts\thesis\docx_format_finalize.py \
  --source "01-thesis/新版本/窗的通透性研究-全文重建-YYYYMMDD.docx" \
  --output "01-thesis/新版本/窗的通透性研究-全文重建-YYYYMMDD-格式收口-v1.docx" \
  --report "01-thesis/新版本/格式收口审计报告-YYYYMMDD-v1.json"
```

脚本：
- scripts/thesis/docx_format_finalize.py

### 3. 参考文献净化

去除参考文献区噪声、去重并统一编号：

```powershell
.venv\Scripts\python.exe scripts\thesis\reference_format_cleaner.py \
  --source "...-格式收口-v1.docx" \
  --output "...-格式收口-v2-参考文献净化.docx" \
  --report "01-thesis/新版本/参考文献净化报告-YYYYMMDD-v2.json"
```

脚本：
- scripts/thesis/reference_format_cleaner.py

### 4. 将已有 [n] 引注转为角标

```powershell
.venv\Scripts\python.exe scripts\thesis\apply_superscript_citations.py \
  --source "...-格式收口-v2-参考文献净化.docx" \
  --output "...-格式收口-v3-角标引注.docx" \
  --report "01-thesis/新版本/角标引注生成报告-YYYYMMDD-v3.json"
```

脚本：
- scripts/thesis/apply_superscript_citations.py

### 5. 引注一致性审计

检查正文引注与文后编号是否一致：

```powershell
.venv\Scripts\python.exe scripts\thesis\citation_reference_consistency_audit.py \
  --source "...docx" \
  --report "01-thesis/新版本/引注参考文献一致性报告-YYYYMMDD.json"
```

脚本：
- scripts/thesis/citation_reference_consistency_audit.py

### 6. 统一引用自检（推荐在引注稳定后执行）

检查正文未被引用的参考文献条目，按 A/B/C/D 分类，输出 JSON+Markdown 报告：

```powershell
.venv\Scripts\python.exe scripts\thesis\citation_self_check_pipeline.py `
  --source "...docx" `
  --report-json "analysis_output/citation_self_check_YYYYMMDD.json" `
  --report-md "analysis_output/citation_self_check_YYYYMMDD.md"
```

- A 类（图注图源残留）→ 迁入文末图注附表，参考文献区删除
- B 类（学术漏引）→ 回正文补角标，或确认无对应论述后删除
- C 类（网络来源）→ 图注化或删除
- D 类（格式缺陷）→ 补全信息或直接删除

脚本：
- scripts/thesis/citation_self_check_pipeline.py
- scripts/thesis/classify_unused_refs.py

### 7. 参考文献重编号（消除断档）

在删除若干未引条目后，编号出现断档（如 [1],[3],[5]...），执行重编号恢复连续序号，同步更新正文角标、超链接和书签：

```powershell
.venv\Scripts\python.exe scripts\thesis\renumber_references.py `
  --source "...处置后.docx" `
  --output "...重编号.docx" `
  --report "analysis_output/renumber_report_YYYYMMDD.json"
```

重编号后应重跑步骤 5 一致性审计确认无误。

脚本：
- scripts/thesis/renumber_references.py

### 8. 马拉松补引注

对缺失引注段落做候选匹配并保守补注：

```powershell
.venv\Scripts\python.exe scripts\thesis\citation_marathon_enhancer.py \
  --source "...docx" \
  --output "...-马拉松补引注.docx" \
  --report "01-thesis/新版本/马拉松补引注报告-YYYYMMDD.json" \
  --max-apply 20 \
  --min-score 1
```

脚本：
- scripts/thesis/citation_marathon_enhancer.py

### 7. 从旧版 docx 尝试迁移引注

当用户明确要求“按旧版 docx 完善引注”时使用，但默认视为辅助步骤，不保证全量命中：

```powershell
.venv\Scripts\python.exe scripts\thesis\citation_transfer_from_old_docx.py \
  --old "旧版.docx" \
  --new "当前版.docx" \
  --out "迁移结果.docx" \
  --report "迁移报告.json"
```

脚本：
- scripts/thesis/citation_transfer_from_old_docx.py

### 8. 图表专项链路（新增）

#### 8.1 提取旧版图件并按题注命名

```powershell
.venv\Scripts\python.exe scripts\thesis\extract_figures_from_docx.py \
  --source "01-thesis/新版本/窗的通透性研究-全文重建-20260313-格式收口-v4-题注修复-收紧规则.docx" \
  --out-dir "04-supporting/图版提取-YYYYMMDD"
```

#### 8.2 执行图表写回回归测试（含图片/表格占位）

前置条件（新）：`test_docx_media_table_writeback.py` 支持两种插图触发方式。

1) 占位符模式（精确可控）
- `[[FIG:图6-1]]`
- `[[TABLE:表6-1]]`
- `[[FIGTABLE:组1]]`

2) 题注自动识别模式（无占位符主稿可用）
- 当正文存在 `图6-1 ...` 这类题注行，且提供了 `--figure-dir` 或有效 `--figure-manifest` 时，会自动推断并插图。
- 目录文件名建议采用 `图6-1-xxx.png` 格式。

注意：`window-info-priority-fix-top10-20260312.csv` 属于案例任务清单，不是图件清单，不能直接作为 `--figure-manifest`。

```powershell
.venv\Scripts\python.exe scripts\thesis\test_docx_media_table_writeback.py \
  --template "01-thesis/新版本/20260223窗的通透性研究  - 副本.docx" \
  --txt "01-thesis/新版本/窗的通透性研究-主稿-20260310.txt" \
  --figure-dir "04-supporting/图版提取-YYYYMMDD" \
  --audit-report "01-thesis/新版本/图表写回审计-YYYYMMDD.json" \
  --dry-run
```

若需强制使用占位符模式，可在 txt 中显式放置 `[[FIG:图x-y]]` 等标记并提供 `--figure-manifest`。

#### 8.3 题注与图号收口（避免正文图号句被误判为题注）

```powershell
.venv\Scripts\python.exe scripts\thesis\docx_format_finalize.py \
  --source "...-格式收口-v3-角标引注.docx" \
  --output "...-格式收口-v4-题注修复.docx" \
  --report "01-thesis/新版本/格式收口审计报告-YYYYMMDD-v4-题注修复.json"
```

#### 8.4 导出 PDF 并执行图表视觉巡检

```powershell
.venv\Scripts\python.exe scripts\thesis\export_docx_to_pdf.py \
  --docx "...-格式收口-v4-题注修复.docx" \
  --pdf "...-格式收口-v4-题注修复.pdf"

.venv\Scripts\python.exe scripts\thesis\pdf_visual_inspection.py \
  --pdf "...-格式收口-v4-题注修复.pdf" \
  --out-dir "01-thesis/新版本/visual-inspection/终排图表-YYYYMMDD" \
  --report-json "01-thesis/新版本/visual-inspection/终排图表-YYYYMMDD/report.json" \
  --report-md "01-thesis/新版本/visual-inspection/终排图表-YYYYMMDD/report.md"
```

## 决策规则

### 优先使用全文重建，而不是片段写回

如果新版 txt 章节结构已经明显不同于模板正文，不要再尝试逐段映射写回，直接使用全文重建。

### 先保证结构正确，再追求引注覆盖率

顺序固定为：

1. 全文重建
2. 标题/题注/轻量格式收口
3. 参考文献净化
4. 角标引注
5. 一致性审计
6. 调用 `thesis-citation-governance` 完成“引用自检 -> 未引处置 -> 重编号 -> 复核”
7. 马拉松补引注（可选，针对 B 类漏引段落）
8. 重编号后再次一致性审计（终稿前必做）

### 图表处理优先级（新增）

1. 先修题注样式与编号一致性，再替换图件内容。
2. 图件替换优先用独立清单（manifest）驱动，不直接手工批量改正文。
3. 图表问题先跑 PDF 视觉巡检再修，避免在 DOCX 中盲改。

### 图表目录规范（新增）

- 图版源文件：`04-supporting/图表文件/`
- 文档提图结果：`04-supporting/图版提取-YYYYMMDD/`
- 巡检报告目录：`01-thesis/新版本/visual-inspection/终排图表-YYYYMMDD/`
- 图表写回审计：`01-thesis/新版本/图表写回审计-YYYYMMDD.json`

### 旧版引注迁移不是主手段

旧版 docx 与当前版若段落差异较大，只能作为辅助来源。不要承诺“一键全迁移全部引注”。

## 当前项目的主工作版本约定

如果没有用户另行指定，当前可继续终排的主版本默认是：

- 01-thesis/新版本/窗的通透性研究-全文重建-20260313-格式收口-v4-题注修复-收紧规则.docx

## 归档约定

- 当日中间版本放入：01-thesis/新版本/归档/过程文件-YYYYMMDD/
- 保留根目录中的：主稿 txt、当前主工作 docx、终排清单、最终一致性报告
- 被 WPS/Word 占用的文件不要强制移动；记录后续手动归档

## 最后一步必须由 Office 完成的事项

以下动作不要假装由脚本完全替代：

- 更新目录
- 更新图目录/表目录
- 更新交叉引用域
- 最终页面检查

## 附加资料

详细命令、当前文件命名链路与常见问题见：

- [reference.md](reference.md)

## 闭环门控接口

本 Skill 在闭环中负责最后两段：格式完善与交付验收准备。

进入本阶段前应满足：

1. 文献与引用门控通过（若未通过，先转 `thesis-citation-governance`）。
2. KG 到正文补写已完成术语检查。

离开本阶段前必须产出：

1. 引注一致性报告。
2. 引用自检报告。
3. PDF 视觉巡检报告。

建议将以上路径交给 `thesis-closure-gate` 进行总验收。

## 失败回退建议

1. 高风险步骤前保留一个可回滚版本（带日期和阶段后缀）。
2. 若重编号后审计不通过，回退到重编号前版本并重跑自检。
3. 若 PDF 巡检不通过，优先修题注与页内布局，再重检。