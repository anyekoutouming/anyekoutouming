---
name: thesis-deai-writing
description: Runs a reusable thesis docx optimization workflow with minimal AI-trace style, including txt-to-docx rebuild, format cleanup, reference normalization, superscript citations, citation consistency audit, and archive governance. Use when user asks for 论文格式收口, docx 写回, 去AI痕迹, 引注修复, 参考文献净化, or long-run thesis finalization.
---

# Thesis De-AI Writing Pipeline

## 适用场景

在以下需求中优先调用本 skill：

- 论文 txt 写回 docx
- 论文格式收口
- 参考文献净化
- 角标引注生成与补齐
- 引注一致性审计
- 去 AI 痕迹（流程层面：减少重复版本、固定流水线、统一终排）

## 执行原则

1. 单一正文源：只认一个主稿 txt。
2. 单一主工作版 docx：每轮只保留一个工作版。
3. 固定流水线：重建 → 收口 → 文献 → 角标 → 审计 → 马拉松补注。
4. 中间文件归档：同日过程文件下沉到归档目录。
5. 终排在 Office：目录/图表目录/交叉引用最终更新必须在 WPS/Word 完成。

## 流水线（通用）

### Step 0. AI痕迹预评分（推荐在 Step 1 前执行）

建立改写基线，写回完成后对比 Δ 改善量。

**五类扫描维度（各20分，满分100分）：**

| # | 维度 | 检查内容 |
|---|------|---------|
| 1 | 三段式套路 | "首先/其次/最后"枚举结构密度 |
| 2 | 机械连接词 | "值得注意的是/综上所述/总而言之"频率 |
| 3 | 空洞宏大词 | "赋能/闭环/系统性/生态"类无边界词 |
| 4 | AI高频词 | "助力/彰显/颠覆/赋予"等词频次 |
| 5 | 模板句式 | "随着…的不断发展/在当今…时代"等句式 |

**评级：** A（80-100，无明显AI味）/ B（60-79，轻度）/ C（40-59，中度）/ D（<40，重度，优先处理）

**操作方式：**
- 若 `scripts/thesis/` 内存在检测脚本，优先调用。
- 否则对主稿 txt 快速逐类扫描，标注"多/少/无"，给出整体评级。
- 将基线评分记入当日工作记录；写回完成后重新评分，输出 Δ。

### Step 1. 全文重建

优先使用项目脚本（若存在）：

- scripts/thesis/txt_to_docx_rebuild.py

### Step 2. 格式收口

优先使用项目脚本（若存在）：

- scripts/thesis/docx_format_finalize.py

### Step 3. 参考文献净化

优先使用项目脚本（若存在）：

- scripts/thesis/reference_format_cleaner.py

**引注保护原则：** 净化过程中，方括号引注 `[1]`、脚注标记 `①②` 及正文内夹注（作者，年）不得被改写或删除。若使用 AI 辅助润色，需在处理前记录引注位置列表，润色后逐一回填并核验。

### Step 4. 角标引注

优先使用项目脚本（若存在）：

- scripts/thesis/apply_superscript_citations.py

### Step 5. 一致性审计

优先使用项目脚本（若存在）：

- scripts/thesis/citation_reference_consistency_audit.py

### Step 6. 马拉松补引注（可选）

优先使用项目脚本（若存在）：

- scripts/thesis/citation_marathon_enhancer.py

### Step 7. 旧版引注迁移（可选）

仅作为辅助，不承诺全量命中：

- scripts/thesis/citation_transfer_from_old_docx.py

## 脚本探测与降级策略

1. 若工作区存在 `scripts/thesis/*.py`，优先复用项目脚本。
2. 若缺失脚本，先生成轻量版本再执行，不破坏现有文件。
3. 所有输出均新建版本号，不覆盖上一步成果。
4. 每一步都产出报告 json，便于复盘与回滚。

## 命名与版本建议

1. 重建版：`*-全文重建-YYYYMMDD.docx`
2. 收口版：`*-格式收口-vN.docx`
3. 文献净化版：`*-参考文献净化.docx`
4. 角标版：`*-角标引注.docx`
5. 马拉松版：`*-马拉松补引注.docx`

## 归档建议

1. 根目录只保留：主稿 txt、当前主工作 docx、终排清单、最终一致性报告。
2. 中间版统一移动到：`归档/过程文件-YYYYMMDD/`。
3. 子目录建议：`写回与渲染中间版`、`校验与报告`、`测试样本`。

## 验收标准

1. 标题层级正常，无手打编号叠加。
2. 参考文献编号连续，无缺号、无重号。
3. 正文引注编号均可在文后找到。
4. 交叉引用与目录在 Office 中更新完成。

## 输出要求

每次执行后必须给出：

1. 产出文件路径列表
2. 核心统计（引注总数、唯一引注号、缺号/重号）
3. 剩余风险与下一步动作

详细参考见 [reference.md](reference.md)。
