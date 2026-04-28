---
name: copilot-thesis-collab-governor
description: 将 Copilot、ClaudeCode 与 Hermes/OpenClaw 的论文协作流程封装为可复用技能。用于任务分级、ClaudeCode 初提取、Copilot 审核深提取、交接工单、复盘优化与 PMO 回写。
---

# Copilot Thesis Collaboration Governor

适用于以下场景：
- Copilot 协作优化
- ClaudeCode 初提取 + Copilot 复核
- 交接单、工单、review gate
- 论文 PMO 联动
- 协同机制复盘与封装

## 默认协作链

### 1. 先分级
先读 [routing-matrix.md](routing-matrix.md)，判断 L0 / L1 / L2。

### 2. 提取类任务默认双阶段
- **第一阶段：ClaudeCode 初提取**
  - 整理已有页面、证据、字段与缺口
  - 输出可审查候选 artifacts
- **第二阶段：Copilot 审核深提取**
  - 对候选做 PASS / REVIEW / REJECT
  - 补边界、章节去向与交叉证据

### 3. 远端补搜为兜底
仅当本地候选不足时，再启用 Hermes / OpenClaw 远端补搜。

## 使用顺序
1. 读取 [routing-matrix.md](routing-matrix.md)
2. 填写 [handoff-template.md](handoff-template.md)
3. 执行后按 [review-gate-checklist.md](review-gate-checklist.md) 验收
4. 收尾时用 [retrospective-template.md](retrospective-template.md) 复盘

## 硬规则
- 无 artifact 不得标记完成
- 不跳过 Copilot review gate
- 不直接覆盖主稿与最终 DOCX
- 涉及路由或 PMO 变更时，必须同步回写 PMO
