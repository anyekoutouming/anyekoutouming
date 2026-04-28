---
name: thesis-skill-routing-map
description: 提供“论文任务->Skill”快速路由地图。用于一句话判定主技能、辅助技能与串联顺序，减少误触发与重复改写。
user-invocable: true
metadata:
  lifecycle-status: active
  last-reviewed: 2026-04-13
  authority-docs:
    - docs/workflow-governance/skill-trigger-matrix.md
    - docs/workflow-governance/writing-intent-card-protocol.md
---

# 论文任务路由地图

## 何时触发

- 用户说：这个任务该调哪个 skill。
- 用户说：给我一个快速路由建议。
- 用户说：多 skill 怎么串联。

## 路由总原则

1. 先做写作意图卡，再做技能选择。
2. 术语硬约束优先于一切风格任务。
3. 先证据、后论证、再表达收口。

## 快速路由表

### 写作与补写

- 场景：章节补写、论证补强
- 主技能：thesis-argument-supplement
- 辅助技能：thesis-rag-paraphrase-materialization -> thesis-human-scholar-voice

### 写作方法检查

- 场景：五维度检查、AI味诊断、可审查性
- 主技能：thesis-writing-method
- 辅助技能：thesis-writing-methodology

### 表达润色与去模板化

- 场景：降 AI 味、学者语气、短词收口
- 主技能：thesis-human-scholar-voice
- 辅助技能：thesis-ljg-style-kernel 或 thesis-writing-methodology

### 第6章策略写作

- 场景：策略段补写、方法语体校准、图文互引
- 主技能：thesis-chapter6-strategy-writing
- 辅助技能：thesis-decision-language-calibration -> thesis-ch6-figure-text-linking

### 引用与引注治理

- 场景：补引、重编号、交叉引用
- 主技能：thesis-citation-governance
- 辅助技能：thesis-citation-crossref-hardening

### DOCX 写回与格式收口

- 场景：写回 docx、终排、审计
- 主技能：thesis-docx-format-pipeline
- 辅助技能：thesis-format-comprehensive-audit -> thesis-pdf-visual-inspection

### PMO 与任务推进

- 场景：任务列表执行、看板刷新、归档治理
- 主技能：thesis-pmo-governance
- 辅助技能：thesis-task-execute

### 前置资源检索

- 场景：执行前要先读哪些资料
- 主技能：thesis-resource-retrieval-playbook
- 辅助技能：thesis-collab-routing-gate

### Runbook 闭环执行

- 场景：按手册跑检索评分、并库门禁、回滚
- 主技能：thesis-runbook-executor
- 辅助技能：thesis-resource-retrieval-playbook

## 三种常用串联模板

### 模板 A：补写型

thesis-resource-retrieval-playbook -> thesis-rag-paraphrase-materialization -> thesis-argument-supplement -> thesis-human-scholar-voice

### 模板 B：第6章策略型

thesis-resource-retrieval-playbook -> thesis-chapter6-strategy-writing -> thesis-ch6-figure-text-linking -> thesis-decision-language-calibration

### 模板 C：交付收口型

thesis-writing-method -> thesis-citation-governance -> thesis-docx-format-pipeline -> thesis-format-comprehensive-audit

## 输出格式

1. 任务判定
2. 主技能
3. 辅助技能
4. 串联顺序
5. 验收门槛
