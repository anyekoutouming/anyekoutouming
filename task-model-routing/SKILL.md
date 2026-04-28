---
name: task-model-routing
description: 为 AI 工具实现按任务类型选模型、回退链和路由日志。适用于用户提到 按任务类型选模型、模型路由、多模型调度、fallback、provider 选择、成本与质量平衡、按任务自动切换模型 时。优先检查现有配置文件和调用点，再以最小改动接入路由器。
---

# 任务模型路由

## 目标

把“写死模型调用”改造成“按任务类型选择最合适模型”，并保留以下能力：
- 任务类型到模型链的映射
- 主模型失败后的回退链
- 路由偏好：预算、长上下文、JSON 稳定性
- 路由日志：命中模型、耗时、回退、错误

## 触发条件

以下场景优先使用本 Skill：
- 用户要求“依据任务类型调用最合适的模型”
- 用户要求“按任务自动切换模型”
- 用户要求“多模型路由”“模型调度”“fallback”
- 项目里已经有 OpenAI、Anthropic、Gemini、OpenRouter 等多模型接入
- 代码里存在写死的 model='...'

## 先做什么

1. 先找配置层：例如 ini、yaml、json、env、settings 文件。
2. 再找调用层：搜索 model=、provider、chat.completions、messages.create、responses.create。
3. 不要先写复杂分类器。
4. 先用显式 task_type + 配置驱动路由表落地。

## 推荐实现

### 1. 配置层

优先增加两个配置段：
- `ROUTING`: 全局偏好
- `TASK_ROUTING`: 任务类型到模型链映射

推荐字段：
- `budget_level = low|balanced|high`
- `enable_fallback = true|false`
- `prefer_long_context = true|false`

任务模型链格式：

```ini
[TASK_ROUTING]
default = openai:gpt-4o-mini,anthropic:claude-3-5-haiku-latest
analysis = openai:gpt-4.1,anthropic:claude-3-7-sonnet-latest
summary = anthropic:claude-3-7-sonnet-latest,openai:gpt-4.1
```

### 2. 路由器层

创建独立 `ModelRouter`，只做选模，不直接写业务逻辑。

输入至少包含：
- `task_type`
- `text_length`
- `needs_json`
- `preferred_provider`

输出至少包含：
- `provider`
- `model`
- `fallback_chain`
- `max_tokens`
- `temperature`

### 3. 调用层

把原来的写死调用统一改成：
1. `select_model(...)`
2. `call_with_fallback(...)`
3. 记录路由日志

不要在每个业务函数里重复拼装 provider 判断。

### 4. 结果层

把以下信息写入分析结果：
- 选中的 provider/model
- 是否触发 fallback
- 每次尝试的错误
- 总耗时
- 汇总统计

## 子任务类型建议

默认先从这些 task_type 开始：
- `default`
- `analysis`
- `summary`
- `recommendation`
- `topic_extraction`
- `improvement`

论文或长文场景可细化为：
- `abstract_analysis`
- `literature_analysis`
- `methodology_analysis`
- `conclusion_analysis`
- `structure_improvement`
- `expression_improvement`

## 决策原则

优先级顺序：
1. 可用性：只在当前可用 provider 中选
2. 任务匹配：分析、改写、提取、结构化输出分别映射
3. JSON 稳定性：`needs_json=true` 时优先结构化输出稳定模型
4. 长上下文：长文本任务优先长上下文模型
5. 成本偏好：低预算优先便宜模型，高预算优先高质量模型

## 回退规则

- 主模型失败时切换到 `fallback_chain`
- 未配置可用 provider 时快速返回，不要无意义等待 SDK 超时
- 认证失败、配额不足、网络错误都要写进 attempts

## 验证顺序

1. Problems 检查目标文件
2. `py_compile` 或对应语言的语法校验
3. 轻量 smoke test：只初始化路由器与客户端，不必跑完整业务
4. 若失败是依赖缺失，先补基础依赖再继续

## 当前论文工作区的优先接入点

若当前工作区存在以下文件，优先在这些位置接入：
- `api_config.ini`
- `api_config_manager.py`
- `API增强版论文分析工具.py`

在这个工作区里，推荐：
- 配置段放在 `api_config.ini`
- 配置读取与默认值补全放在 `api_config_manager.py`
- 路由器、回退调用、日志汇总放在 `API增强版论文分析工具.py`

## 输出要求

完成后至少说明：
- 新增了哪些 task_type
- 路由配置放在哪
- 哪些硬编码模型已被替换
- 是否加入 fallback 和 routing logs
- 是否完成语法校验和 smoke test

## 参考

需要示例配置与代码骨架时，读取 [reference.md](reference.md)。