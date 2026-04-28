# 跨目录 Skill 扫描报告（2026-04-29）

## 扫描范围
- C:\Users\27375\Documents\BaiduSyncdisk
- C:\Users\27375\Downloads

## 原始结果
- SKILL.md 路径总数：801
- 路径分布：
  - `.agents/skills/`：105
  - `.claude/skills/`：7
  - `.cursor/skills/`：48
  - 其他路径：641

> 说明：其他路径包含大量历史试验目录、模板仓库、备份副本、普通文档目录中的 SKILL.md，不建议直接纳入全局仓库。

## 过滤后候选（排除当前论文工作区）
- 候选路径数：53
- 候选去重名称数：46
- 当前全局仓库缺失候选名称数：40

## 缺失候选（按名称）
- backend-code-review
- blog-common
- component-refactoring
- content-writer
- copywriting
- dan-koe-writing
- davila7-ui-ux-pro-max
- dify-modify-and-check-flow
- dify-multi-file-alignment
- dify-workflow-alignment
- dify-workflow-copilot-optimization
- document-writing-skills
- ejs-twolens-index-copy
- evomap
- fill-yml-low-memory
- frontend-code-review
- frontend-testing
- large-file-low-memory-edit
- neversight-dify-creator
- note-meta-skill
- openclaw-dify-kb-search
- optics-sim-html
- orpc-contract-first
- parcadei-agentic-workflow
- pdf
- pdf-parse
- prototype-prompt-generator
- prototype-strategy
- research-to-publish
- ruvnet-workflow-automation
- structure-fill-workflow
- teaching-html-design-first
- technical-writing
- user-persona-subagent-ux
- violetio-conversation-management
- voice-extractor
- wireframe-prototyping
- writing-skills
- wwwzhouhui-dify-dsl-generator
- yldgio-canvas-design

## 建议迁移策略
1. 先迁移“工程高复用”批次（代码评审、前后端测试、Dify 对齐/变量检查、工作流自动化）
2. 再迁移“写作与产品”批次（writing/copywriting/prototype）
3. 每批次迁移前执行：
   - frontmatter 校验
   - 是否含内嵌 .git 校验
   - LICENSE 与来源记录
4. 每批次迁移后执行：
   - README 分类回写
   - manage_skills.py 分类台账回写
   - 分类审计命令检查通过
