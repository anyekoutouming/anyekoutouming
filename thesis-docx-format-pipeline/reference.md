# 参考资料

## 当前脚本清单

- scripts/thesis/txt_to_docx_rebuild.py
- scripts/thesis/docx_format_finalize.py
- scripts/thesis/reference_format_cleaner.py
- scripts/thesis/apply_superscript_citations.py
- scripts/thesis/citation_reference_consistency_audit.py
- scripts/thesis/citation_marathon_enhancer.py
- scripts/thesis/citation_transfer_from_old_docx.py

## 当前版本链路（20260311）

1. 全文重建
- 窗的通透性研究-全文重建-20260311.docx

2. 格式收口
- 窗的通透性研究-全文重建-20260311-格式收口-v1.docx

3. 参考文献净化
- 窗的通透性研究-全文重建-20260311-格式收口-v2-参考文献净化.docx

4. 角标引注
- 窗的通透性研究-全文重建-20260311-格式收口-v3-角标引注.docx

5. 马拉松补引注
- 窗的通透性研究-全文重建-20260311-格式收口-v4-马拉松补引注.docx
- 窗的通透性研究-全文重建-20260311-格式收口-v5-马拉松补引注.docx

6. 旧版引注对齐辅助
- 窗的通透性研究-全文重建-20260311-格式收口-v6-旧版引注对齐.docx

7. 当前主工作版本
- 窗的通透性研究-全文重建-20260311-格式收口-v7-马拉松全补引注.docx

## 当前已知边界

- 旧版 docx 的引注不能稳定一键迁移到新版；只能作为辅助来源。
- 自动补引注能显著提升覆盖率，但低分候选必须人工复核。
- 参考文献编号体系已整理到连续、无缺号、无重号状态；正文仍可能存在应引未引段落。

## 终排建议

1. 以 v7 为唯一工作版。
2. 先人工复核新增角标。
3. 在 WPS/Word 中更新目录、交叉引用、图表目录。
4. 终稿导出前再执行一次一致性审计。