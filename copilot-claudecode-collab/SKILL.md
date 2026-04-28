---
name: copilot-claudecode-collab
description: 在 Copilot 与 ClaudeCode/Qwen 之间执行低成本高稳定协同。用于任务分级、交接工单、验收复盘、周度优化。
argument-hint: [任务目标或当前问题]
---

# Copilot + ClaudeCode/Qwen 协同执行 Skill

当用户提到以下意图时使用本 Skill：

- 双代理协作
- 无缝交接
- 成本优先路由
- 协同机制设计
- 升级为用户级资源

## 执行顺序

1. 先读取 [路由判定表](routing-matrix.md)，将任务判定为 L0/L1/L2。
2. 使用 [交接工单模板](handoff-template.md) 生成本轮工单。
3. 按 [计划卡](plan-card.md) 推进当前阶段动作。
4. 交付前运行 [质量验收清单](qa-checklist.md)。
5. 按周使用 [周报看板模板](weekly-dashboard-template.md) 复盘 KPI 与调参。
6. 输出固定四段结果：任务级别、执行动作、验收结果、下一步。

## 强制规则

1. 默认成本优先：先由 Qwen 处理低风险与预处理任务。
2. 满足任一升级触发器时，必须升级到 Copilot 主导。
3. 未填写交接工单不得进行代理切换。
4. 无验证证据不得标记任务完成。

## 输出模板

- 任务级别：L0/L1/L2（含判定理由）
- 执行动作：本轮完成项与未完成项
- 验收结果：通过项 / 不通过项 / 风险
- 下一步：单一可执行动作 + 预计完成时间
