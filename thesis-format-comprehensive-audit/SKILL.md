---
name: thesis-format-comprehensive-audit
description: |
  论文DOCX格式综合审计技能。
  
  基于GB/T 7714-2015 + ThuThesis标准，执行10大关键检查点 + 6大常见问题检测 + 合规性验证。
  
  检查清单：
  1. 参考文献编号格式 ([1]~[n] vs Author/Year)
  2. 参考文献完整性 (作者/题名/刊名/年/卷期/页)
  3. 超链接与书签对应
  4. 中文论文行距 (1.5倍)
  5. 字体与字号规范 (宋体12pt、黑体14pt等)
  6. 标题层级嵌套 (无跳级)
  7. 图表编号与引用
  8. 页面边距与页码
  9. 段落格式污染 (隐藏字/删除线/混用颜色)
  10. 文献类型标识 (M/J/D等)
  
  常见问题检测：
  - 超链接失效
  - 编号断档 [1][3][5]
  - 参考文献格式混乱
  - 行距/段落间距不符
  - 字体混乱 (多字体混用)
  - DOI/URL未链接
  
  输出：
  - JSON审计报告 (scores、issues、recommendations)
  - 最终评级 (A/B/C/D)
  - 改进方案与修复脚本
  
  触发词：格式审计、格式检查、DOCX审计、格式自检、规范性检查、GB/T检查

version: 1.0
compatibility: thesis-deai-writing, thesis-docx-format-pipeline
author: thesis-automation

---

# 论文DOCX格式综合审计技能

## 一、快速启动

### 审计当前论文格式
```bash
.venv\Scripts\python.exe scripts/thesis/docx_format_comprehensive_audit.py \
  --docx "01-thesis/新版本/论文.docx"
```

### 生成完整报告
```bash
.venv\Scripts\python.exe scripts/thesis/docx_format_comprehensive_audit.py \
  --docx "论文.docx" \
  --report "analysis_output/format_audit_report.json" \
  --json
```

---

## 二、10大关键检查点详解

### 1️⃣ 参考文献编号格式
**标准**：`[1]`, `[2]`, ... `[n]` 或 `Author(Year)`  
**检查内容**：编号风格一致性、数字格式规范  
**失败条件**：编号混用两种格式  
**修复**：`fix_ref_numbering_format.py`

### 2️⃣ 参考文献完整性
**标准**（期刊）：作者 · 题名 · 刊名 · 年 · 卷(期) · 页  
**完整性阈值**：≥80%  
**检查内容**：
- 缺作者个数
- 缺刊名个数  
- 缺卷期个数
- 缺页码个数

**修复**：`reference_completeness_filler.py`

### 3️⃣ 超链接与书签对应
**标准**：正文`[n]` ← 100% → 文献表书签  
**检查内容**：
- 超链接总数
- 书签总数
- 对应完全性

**失败条件**：hyperlinks > 0 且 bookmarks = 0  
**修复**：运行 `citation_reference_consistency_audit.py`

### 4️⃣ 中文论文行距
**标准**：1.5倍行距，段落间距0pt  
**违规阈值**：>20% 段落违规  
**修复**：`normalize_paragraph_format.py`

### 5️⃣ 字体与字号规范
**标准**：
- 正文：宋体(SimSun) 12pt
- 一级标题：黑体(SimHei) 14pt
- 二级标题：黑体 13pt
- 参考文献：宋体 10.5pt

**检查内容**：非规范字体清单、字号分布  
**修复**：`normalize_fonts.py`

### 6️⃣ 标题层级嵌套
**标准**：Heading1 → Heading2 → Heading3（无跳级）  
**违规**：Heading1 → Heading3  
**修复**：`fix_heading_hierarchy.py`

### 7️⃣ 图表编号与引用
**标准**：图1、图2...和表1、表2...连续，与正文引用一致  
**检查内容**：
- 图编号个数
- 表编号个数
- 缺失编号

### 8️⃣ 页面边距与页码
**标准**：上下2.54cm, 左2.5cm, 右2.54cm  
**允许偏差**：±0.2cm  
**修复**：`normalize_page_margins.py`

### 9️⃣ 段落格式污染
**禁止项**：
- 隐藏文字
- 删除线
- 混用颜色(非黑色)

**清洁度阈值**：污染点<5处  
**修复**：`clean_format_contamination.py`

### 🔟 文献类型标识
**标准**：`[M]` 专著、`[J]` 期刊、`[D]` 学位论文、`[C]` 会议论文、`[R]` 报告  
**检查**：是否标注类型  
**修复**：`add_ref_type_markers.py`

---

## 三、6大常见问题检测

### 问题1：超链接失效
**现象**：点击`[1]`无反应  
**原因**：书签名不匹配、rels关系损坏  
**检测**：统计超链接数 vs 书签数  
**修复**：
```bash
python scripts/thesis/citation_reference_consistency_audit.py \
  --source "论文.docx" --report "audit.json"
# 若 broken_hyperlinks > 0，运行：
python scripts/thesis/rebuild_hyperlinks.py --docx "论文.docx"
```

### 问题2：编号断档
**现象**：`[1][3][5]` 缺 `[2][4]`  
**原因**：删除文献未同步编号  
**检测**：扫描 `[\d+]` 模式，检查连续性  
**修复**：
```bash
python scripts/thesis/renumber_references.py \
  --docx "论文.docx" --dry-run  # 预览
python scripts/thesis/renumber_references.py \
  --docx "论文.docx" --apply   # 执行
```

### 问题3：参考文献格式混乱
**现象**：
- 混用中英文标点：`，` vs `,`
- 缺页码号
- 作者名格式不一致

**检测**：regex扫描标点、页码模式  
**修复**：
```bash
python scripts/thesis/normalize_reference_format.py \
  --docx "论文.docx" \
  --strict  # 严格模式：修改更多细节
```

### 问题4：行距/段落间距不符
**现象**：某些段落1.0倍行距，某些2.0倍  
**修复**：
```bash
python scripts/thesis/normalize_paragraph_format.py \
  --docx "论文.docx" \
  --target-spacing 1.5
```

### 问题5：字体混乱
**现象**：正文混有宋体、微软雅黑、Calibri  
**检测**：font_stats统计、非规范字体清单  
**修复**：
```bash
python scripts/thesis/normalize_fonts.py \
  --docx "论文.docx" \
  --body-font "宋体" \
  --title-font "黑体"
```

### 问题6：DOI/URL未链接
**现象**：`https://doi.org/...` 显示为纯文本  
**修复**：
```bash
python scripts/thesis/add_hyperlink_to_references.py \
  --docx "论文.docx" \
  --pattern "doi|http" \
  --hyperlink
```

---

## 四、GB/T 7714合规性清单

| 维度 | 检查点 | 标准值 |
|------|--------|--------|
| **编号** | 格式 | `[1]`, `[2]`... 或 Author(YYYY) |
| **编号** | 连续性 | 无断档 |
| **期刊** | 作者 | 全名或姓+名首字母 |
| **期刊** | 题名 | 必填，中文用" "，英文用" " |
| **期刊** | 刊名 | 必填，缩写应标准 |
| **期刊** | 年份 | YYYY 格式必填 |
| **期刊** | 卷期 | `卷(期)` 格式 |
| **期刊** | 页码 | `起始页-终止页` 或 `pp.页码` |
| **图书** | 出版地 | 必填 |
| **图书** | 出版者 | 完整机构名 |
| **网络** | 访问日期 | YYYY-MM-DD 格式 |
| **DOI** | 格式 | `https://doi.org/...` 或 `DOI: ...` |

---

## 五、引注对应通过门槛

### 🟢 通过条件（Critical Gates）
- ✅ `missing_in_bibliography = 0`（正文各引用都在参考文献）
- ✅ `numbering_gaps = 0`（编号连续）
- ✅ `broken_hyperlinks = 0`（超链接全部有效）

### 🟡 推荐条件（Major Gates）
- ✅ `orphan_references < 10`（无人引用的参考文献<10条）
- ✅ `formatting_violations < 5%`（格式规范率>95%）

### 🔴 严格条件（Minor Gates）
- ✅ `unused_refs` 列清供用户删除或保留

---

## 六、执行流程

### 快速诊断(2分钟)
```bash
# 1. 运行格式审计
python scripts/thesis/docx_format_comprehensive_audit.py \
  --docx "论文.docx"

# 2. 查看输出：
#   ✨ A级: 无需修改
#   ⭐ B级: 建议微调
#   ⚠️  C级: 需要修改
#   🔴 D级: 需要大幅改进
```

### 完整修复(5-10分钟)
```bash
# 1. 审计生成报告
python scripts/thesis/docx_format_comprehensive_audit.py \
  --docx "论文.docx" \
  --report "format_audit.json"

# 2. 按优先级修复：
#    P0（Critical）: 超链接、编号、完整性
#    P1（Major）: 字体、行距、边距
#    P2（Minor）: 污染度清洁

# 3. 验证通过门槛
python scripts/thesis/citation_reference_consistency_audit.py \
  --source "论文-修复后.docx" \
  --report "final_audit.json"
```

---

## 七、改进建议输出示例

```
🔧 改进建议:
   • 参考文献完整性: 运行normalize_reference_format.py
   • 字体混乱: 运行normalize_fonts.py
   • 编号断档: 运行renumber_references.py --dry-run
   • 行距问题: 运行normalize_paragraph_format.py
```

---

## 八、与其他Skill的协同

| Skill | 协同方式 |
|-------|---------|
| `thesis-docx-format-pipeline` | 上游输入，提供诊断报告 |
| `thesis-citation-governance` | 互补：本Skill检测，引用治理做修复 |
| `thesis-deai-writing` | 下游依赖：本Skill确保格式基线 |
| `thesis-pdf-visual-inspection` | 后续验证：导出PDF逐页巡检 |

---

## 九、工具命令速查

| 问题 | 命令 |
|------|------|
| 超链接失效 | `citation_reference_consistency_audit.py` |
| 编号断档 | `renumber_references.py --dry-run` |
| 格式混乱 | `normalize_reference_format.py` |
| 行距问题 | `normalize_paragraph_format.py --target-spacing 1.5` |
| 字体混乱 | `normalize_fonts.py --body-font 宋体` |
| DOI未链接 | `add_hyperlink_to_references.py --pattern doi` |

---

## 十、FAQ

**Q: 审计报告说"D级"，需要怎么办？**  
A: 先按 P0（critical_count）修复，再运行 P1、P2 修复脚本，最后验证通过门槛。

**Q: 参考文献完整性 < 80%，哪些字段最常缺？**  
A: 通常缺页码(pages)、卷期(volume)，修复优先级：pages > volume > journal_name

**Q: 可以自动修复所有问题吗？**  
A: 可以，但强烈建议先 --dry-run 预览，再 --apply。某些修复需人工确认。

**Q: 与 citation_reference_consistency_audit 有什么区别？**  
A: 本Skill是"格式诊断"，focus 排版规范；引用审计是"内容校验"，focus 参考文献完整性。通常互补执行。

