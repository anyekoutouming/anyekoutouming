# Dify 变量检查参考

## 引用形式速查

| 引用形式 | 是否需在 conversation_variables 声明 |
|----------|--------------------------------------|
| `{{#conversation.变量名#}}` | ✅ 必须声明 |
| `{{#sys.query#}}` / `{{#sys.*#}}` | ❌ 系统内置，不需声明 |
| `{{#<nodeId>.<key>#}}`（节点输出） | ❌ 由节点提供，不需声明 |

## 常见漏声明场景

1. **由 assigner 写入的会话变量**：若某节点 `variable_selector: [conversation, XXX]` 写入 XXX，且别处用 `{{#conversation.XXX#}}` 引用，则 XXX 必须在 conversation_variables 中声明。
2. **大小写不一致**：如声明为 `textbookcontents` 却引用 `TextBook_Data`，视为不同变量；命名须完全一致。
3. **多 YAML 合并/复制节点**：从其他 workflow 拷来的 prompt 里可能含本 workflow 未声明的 conversation 变量，需一并补全声明。

## 声明块位置

- 路径：`workflow.conversation_variables`（即 YAML 根下 `workflow:` → `conversation_variables:`）。
- 插入新变量：在最后一个变量的 `value_type: ...` 之后、`environment_variables:` 之前追加新 `- description: ...` 块。

## 检查脚本用法

```bash
python .cursor/skills/dify-workflow-variable-check/scripts/check_variables.py "260304 教学设计批注/【AI备课平台-勿动】初数学-130教学设计批注.yml"
```

- 退出码 0：无未声明引用。
- 退出码 2：存在未声明却被引用的变量，需在 conversation_variables 中补全。
