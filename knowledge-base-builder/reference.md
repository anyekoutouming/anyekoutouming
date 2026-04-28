# Knowledge Base Builder — 本项目 (life) 路径速查

与 **SKILL.md** 中的「本项目专用说明」配合使用；Agent 执行审计、补全、整理时可直接引用下表。

## 入口与总览

| 文件 | 说明 |
|------|------|
| 知识库总索引.md | 一页查全：框架、提示词、书与索引、工具与技能 |
| 知识库框架分析与使用深化方案.md | 四层结构、按场景/角色/目标的使用、内容与工具深化 |
| 知识库管理相关Skill汇总.md | 知识库类 Skill 网络汇总；本 skill 安装说明 |

## 书与索引（book/）

| 文件 | 说明 |
|------|------|
| book/资料索引.md | 书 ↔ 习惯层/性格层/人生规划层、四象限 |
| book/框架索引.md | 书名 ↔ *_框架.md / *_提取.txt 文件名 |
| book/参考文献.md | 作者、出版年、出版社、ISBN、Anna's Archive 链接 |
| book/参考文献结构说明.md | 字段定义、引用格式 |
| book/*_框架.md | 单书：基本信息、目录、核心概念、Human 3.0 对应 |
| book/*_提取.txt | 单书前约 50 页正文（由 scripts/book_pdf_to_framework.py 生成） |

## 提示词（prompts/）

| 文件 | 说明 |
|------|------|
| prompts/00-framework.md | 框架摘要，供 AI 快速加载 |
| prompts/01-habits.md ~ 04-integration.md | 习惯/性格/人生规划/整合层 |
| prompts/master-system-prompt.md | 可复制到 AI 系统提示的全文 |
| prompts/README.md | 层命名、总名称、使用约定 |

## 工具与脚本

| 项 | 说明 |
|----|------|
| scripts/book_pdf_to_framework.py | PDF → _框架.md + _提取.txt |
| human30_metatype_calc.py | 四象限层级 → 整体分数与建议 |
| .cursor/skills/pdf、pdf-parse | PDF 解析；与知识库 skill 分工（解析 vs 结构/维护） |

## 常用触发语（本项目）

- 「用 knowledge base builder 审计 book 下的框架和索引」
- 「按知识库规范补全某书的元数据/核心概念」
- 「整理书框架并更新框架索引」
- 「build knowledge base」「organize knowledge」「知识库」「整理书框架」「审计知识库」
