# Reference

## 本项目已验证可复用脚本

- scripts/thesis/txt_to_docx_rebuild.py
- scripts/thesis/docx_format_finalize.py
- scripts/thesis/reference_format_cleaner.py
- scripts/thesis/apply_superscript_citations.py
- scripts/thesis/citation_reference_consistency_audit.py
- scripts/thesis/citation_marathon_enhancer.py
- scripts/thesis/citation_transfer_from_old_docx.py

## 最小执行顺序

1. txt_to_docx_rebuild
2. docx_format_finalize
3. reference_format_cleaner
4. apply_superscript_citations
5. citation_reference_consistency_audit
6. citation_marathon_enhancer (optional)

## 常见风险

1. 旧版 docx 与新版正文结构差异大，无法一键迁移全部引注。
2. 自动补引注会产生低置信候选，必须人工复核。
3. 文档正在 WPS/Word 中打开时，移动/覆盖会失败。

## 建议检查清单

1. 标题是否出现重复序号，如“5.4.2 5.4.2”。
2. 参考文献区是否混入说明文字。
3. 正文是否仍存在大量无引注段落。
4. 目录、图表目录、交叉引用是否完成 Office 更新。

## 建议模板（执行摘要）

- 当前主稿 txt: <path>
- 当前主工作版 docx: <path>
- 本轮新产出: <list>
- 引注总数: <n>
- 唯一引注号: <n>
- 缺号/重号: <n>/<n>
- 剩余风险: <list>
- 下一步: <one action>
