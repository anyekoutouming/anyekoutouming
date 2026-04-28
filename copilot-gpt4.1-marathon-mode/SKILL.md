---
name: copilot-gpt4.1-marathon-mode
description: 针对 GPT-4.1 任务的长跑执行模式。用于长任务分批推进、自动存档、跨会话恢复与高质量持续执行场景。
version: 2026-03-11
summary: 针对GPT-4.1模型的马拉松模式Skill，支持长任务分批执行、自动存档、能力优化。
tags:
  - gpt4.1
  - 马拉松
  - 长任务
  - 自动存档
  - 优化
---

# copilot-gpt4.1-marathon-mode Skill

## 目标
- 针对GPT-4.1模型，支持长任务分阶段批量执行，自动生成JSON存档，防止中途崩溃。
- 集成能力优化与表达质量提升，适配复杂任务。

## 执行策略
1. **分批执行与批次compact**：将长任务拆分为多个批次，逐步推进，每批次后自动存档，并在token临近溢出时自动compact。
2. **自动存档与恢复**：每批次生成`copilot-gpt4.1-marathon-checkpoint.json`，记录执行状态与上下文，支持跨会话恢复。存档采用如下JSON schema：
```json
{
  "step": 3,
  "total_steps": 10,
  "progress": "30%",
  "context": "...",
  "outputs": ["..."],
  "last_compact": "2026-03-11T10:00:00Z"
}
```
3. **能力优化与表达风格**：自动调用“copilot-gpt4.1-optimization”Skill，提升表达质量与上下文利用，并支持表达风格模板（学术、去AI化、项目特化等）。
4. **项目特化权重与上下文压缩**：可根据项目类型（如论文、代码、文献）自动调整分批策略、权重分配与上下文压缩算法。
5. **风险提示与边界说明**：自动提示模型能力边界与风险，辅助用户合理规划任务。

## 使用方法
- 在需要长时间、分阶段执行的GPT-4.1任务时，自动触发本Skill。
- 支持与copilot-auto-routing-mode Skill协同，自动检测模型并分流。
- 可与表达风格、上下文压缩、项目特化权重等子Skill组合。

## 典型场景
- 长文本生成、复杂论文写作、批量文献处理、跨会话任务。

## 扩展建议
- 可进一步集成自定义分批策略、批次compact算法、项目特化权重、表达风格模板、上下文压缩算法。

---

# YAML Frontmatter
# name: copilot-gpt4.1-marathon-mode
# version: 2026-03-11
# summary: 针对GPT-4.1模型的马拉松模式Skill，支持长任务分批执行、自动存档、能力优化。
# tags: gpt4.1, 马拉松, 长任务, 自动存档, 优化
