# My Claude Agent Skills

个人 AI Agent 技能库。支持 Claude Code、GitHub Copilot、Cursor 等主流 Agent 平台。

当前远程仓库： https://github.com/anyekoutouming/anyekoutouming

当前仓库状态：
- 61 个全局 skills 已纳入版本管理
- 24 个 skills 从论文工作区提升到全局库
- 60 个 Claude Code 全局加载目录已通过 Junction 接入

## 目录结构

```
~/.agents/skills/            ← 本仓库（全局技能库）
~/.claude/skills/            ← Claude Code 原生路径（通过 Junction 指向本库）
<workspace>/.agents/skills/  ← 项目专用技能（不在本库）
```

## 安装

```powershell
# 克隆到全局目录
git clone https://github.com/anyekoutouming/anyekoutouming.git "$HOME\.agents\skills"

# 用管理脚本建立 Junction（Claude Code 全局加载）
python manage_skills.py --apply
```

## 技能分类

### A 类：AI 执行模式

| 技能 | 描述 |
|------|------|
| [copilot-yolo-mode](copilot-yolo-mode/) | 高速执行模式，少确认直接做完 |
| [copilot-near-marathon-mode](copilot-near-marathon-mode/) | 阶段化连续执行，分批交付 |
| [copilot-auto-routing-mode](copilot-auto-routing-mode/) | 按风险自动在 YOLO / 马拉松模式分流 |
| [overnight-marathon](overnight-marathon/) | 夜间无人值守 6-8 小时持续执行 |
| [task-model-routing](task-model-routing/) | 按任务复杂度自动路由 FAST/BALANCED/DEEP |
| [copilot-gpt4.1-marathon-mode](copilot-gpt4.1-marathon-mode/) | GPT-4.1 长跑模式 |
| [copilot-gpt4.1-optimization](copilot-gpt4.1-optimization/) | GPT-4.1 执行效率与表达质量优化 |
| [qwen-performance-boost](qwen-performance-boost/) | Qwen 成本优势最大化 |

### B 类：文档与内容生成

| 技能 | 描述 |
|------|------|
| [pptx](pptx/) | 演示文稿创建 |
| [academic-pptx-dengxian](academic-pptx-dengxian/) | 白底等线学术 PPT |
| [jobs-presentation-style](jobs-presentation-style/) | 乔布斯风格极简暗色 PPT |
| [daily-report](daily-report/) | 工作日报写作 |
| [zachbeta-daily-summary-base](zachbeta-daily-summary-base/) | 会话日总结模板 |
| [stephendolan-daily-claude-code-recap](stephendolan-daily-claude-code-recap/) | Claude Code 今日工作复盘 |

### C 类：学术研究与写作

| 技能 | 描述 |
|------|------|
| [davila7-literature-review](davila7-literature-review/) | 系统性文献综述（多数据库） |
| [davila7-scientific-slides](davila7-scientific-slides/) | 学术汇报 PPT 构建 |
| [davila7-session-handoff](davila7-session-handoff/) | 会话交接文档（上下文保存） |
| [fabioc-aloha-academic-research-skill](fabioc-aloha-academic-research-skill/) | 学位论文/综述写作模式 |

### D 类：工作流与项目管理

| 技能 | 描述 |
|------|------|
| [workspace-retro](workspace-retro/) | 工作区复盘与经验沉淀 |
| [workspace-bootstrap](workspace-bootstrap/) | 新工作区快速初始化 |
| [project-file-management](project-file-management/) | 项目管理 + 文件归档 |
| [anthropics-task-management](anthropics-task-management/) | TASKS.md 任务跟踪 |
| [knowledge-base-builder](knowledge-base-builder/) | AI 可读知识库构建 |
| [taylorhuston-improve-processes](taylorhuston-improve-processes/) | 反思当前会话改进 agents/workflows |
| [chachamaru127-handoff](chachamaru127-handoff/) | Agent 任务完成/交接报告 |
| [parcadei-create-handoff](parcadei-create-handoff/) | 创建会话交接文档 |
| [parcadei-resume-handoff](parcadei-resume-handoff/) | 从交接文档恢复工作 |
| [thesis-pmo-governance](thesis-pmo-governance/) | 论文 PMO 与任务治理 |
| [thesis-file-management-workflow](thesis-file-management-workflow/) | 论文文件治理与归档流程 |
| [thesis-agent-learning](thesis-agent-learning/) | 基于本地资料的 Agent 学习与知识回写 |

### E 类：工具与平台集成

| 技能 | 描述 |
|------|------|
| [smithery-ai-cli](smithery-ai-cli/) | Smithery CLI 发现/安装 MCP 工具 |
| [claude-code-bailian](claude-code-bailian/) | 接入阿里云百炼（千问）配置 |
| [python-env-unblocker](python-env-unblocker/) | VS Code Python 环境问题修复 |
| [update-cursor-settings](update-cursor-settings/) | 修改 Cursor/VSCode 设置 |
| [create-skill](create-skill/) | 创建新 Agent Skill 向导 |
| [create-rule](create-rule/) | 创建 Cursor/Copilot 规则 |
| [create-subagent](create-subagent/) | 创建可复用子 Agent |
| [migrate-to-skills](migrate-to-skills/) | 将散落提示/规则迁移成 Skills |
| [dify-dsl-generator](dify-dsl-generator/) | Dify DSL/YAML 生成 |
| [dify-workflow-builder](dify-workflow-builder/) | Dify 工作流 DSL 生成 |
| [dify-workflow-skills](dify-workflow-skills/) | Dify 工作流构建与调试 |
| [dify-workflow-variable-check](dify-workflow-variable-check/) | Dify 变量声明与引用一致性检查 |

### F 类：搜索与资源发现

| 技能 | 描述 |
|------|------|
| [network-resource-reuse](network-resource-reuse/) | 网络检索与资源复用 |
| [similar-project-web-search](similar-project-web-search/) | 类似项目/开源仓库检索 |
| [architecture-design-site-search](architecture-design-site-search/) | 建筑设计网站检索 |

### G 类：教育内容与选题生成

| 技能 | 描述 |
|------|------|
| [k12-pm-agent](k12-pm-agent/) | K12 教育 HTML 素材与选题 PM Agent |
| [xiaobai-beginner-mode](xiaobai-beginner-mode/) | 结论优先、短句解释的小白模式 |

### H 类：论文专项与格式链

| 技能 | 描述 |
|------|------|
| [copilot-thesis-collab-governor](copilot-thesis-collab-governor/) | Copilot + ClaudeCode 论文协作治理 |
| [thesis-skill-routing-map](thesis-skill-routing-map/) | 论文任务 → Skill 路由地图 |
| [thesis-overnight-marathon](thesis-overnight-marathon/) | 论文专用夜间马拉松执行 |
| [hermes-openclaw-stability-guard](hermes-openclaw-stability-guard/) | Hermes/OpenClaw 远程自动化稳定化 |
| [reference-pdf-txt-conversion](reference-pdf-txt-conversion/) | 文献 PDF→TXT 与 OCR 转换链 |
| [thesis-deai-writing](thesis-deai-writing/) | 论文 docx 去 AI 痕迹与格式收口 |
| [thesis-docx-format-pipeline](thesis-docx-format-pipeline/) | 论文 docx 全链路格式管线 |
| [thesis-format-comprehensive-audit](thesis-format-comprehensive-audit/) | 论文格式综合审计 |
| [thesis-paraphrase-source](thesis-paraphrase-source/) | 论文转述与观点材料化 |
| [copilot-claudecode-collab](copilot-claudecode-collab/) | Copilot 与 ClaudeCode 低成本协作 |

### I 类：补充研究与内容资产

| 技能 | 描述 |
|------|------|
| [book-core-concept-extraction](book-core-concept-extraction/) | 从书籍 PDF 提取核心概念 |
| [research-supplement](research-supplement/) | 深度研究补充与资料梳理 |
| [scientific-slides](scientific-slides/) | 科研汇报 slides 通用构建 |
| [doc-recap-writing](doc-recap-writing/) | 结构化复盘与发布文档生成 |

## 管理工具

```powershell
# 查看状态
python manage_skills.py --status

# 预览操作
python manage_skills.py --dry-run

# 执行分类管理 + Junction 创建
python manage_skills.py --apply

# 分类与 README 覆盖审计
python manage_skills.py --audit
```

## Git 仓库的意义

这个仓库对后续工作的价值不只是“备份一份 skills”，更重要的是把原本分散在各工作区、各 Agent 路径中的技能资产，收敛成一个可追踪、可回滚、可扩展的单一事实来源。

1. 分类决策可追踪：哪些 skill 应该提升为全局，哪些只保留在项目内，可以通过提交历史持续回看，而不是靠记忆维护。
2. 变更风险可回滚：当某个 skill 的 frontmatter、脚本或目录结构改坏时，可以按提交回退到稳定版本。
3. 跨工作区同步更稳定：后续新项目只需 clone + apply，就能复用同一套全局 skills，而不需要手工拷贝。
4. 协作边界更清晰：像 k12-pm-agent 这类非论文技能，一旦进入分类台账，就能明确它属于“教育内容与选题生成”，不会继续混在论文专项工具里。
5. 后续自动化有抓手：无论是生成 catalog、做许可证审计、同步到 ~/.claude/skills，还是做 GitHub Actions 检查，都可以围绕这个仓库继续长出来。

说明：
- Windows 下默认使用 Junction 而不是普通 symlink，避免 WinError 1314 权限问题。
- 复制工作区 skill 到全局库时，会自动排除内嵌 .git，避免把外部 skill 误收成 submodule。
- 全局分类台账以 [manage_skills.py](manage_skills.py) 中的 GLOBAL_CATEGORIES 为准；README 负责面向人阅读的说明。
- 本 README 只列出当前仓库实际纳入 git 管理的 skills；未 vendoring 的外部能力不在此处列出。
- 审计口径包含两层：分类覆盖（GLOBAL_CATEGORIES）与 README 链接覆盖，需同时通过。

## 分级说明

| 级别 | 含义 | 位置 |
|------|------|------|
| **全局 A** | 跨工作区通用，已 Junction 到 `~/.claude/skills/` | 本仓库 |
| **项目 B** | 项目专用，仅在对应工作区有效 | `<workspace>/.agents/skills/` |
| **废弃 C** | 已停用，不提升不推广 | `<workspace>/.agents/skills/` |

## 许可

各技能版权归原作者所有，本仓库仅用于个人整理管理。

如需公开发布或二次分发，建议逐个核对各 skill 的来源、LICENSE 与再分发边界。
