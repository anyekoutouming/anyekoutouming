# 参考模板

## Python 路由器骨架

```python
class ModelRouter:
    def __init__(self, api_manager, config_manager):
        self.api_manager = api_manager
        self.config_manager = config_manager
        self.routing_preferences = config_manager.get_routing_preferences()

    def select_model(self, task_type, text_length=0, needs_json=False, preferred_provider=None):
        candidates = self.config_manager.get_task_model_chain(task_type)
        available = [c for c in candidates if self.api_manager.is_provider_available(c["provider"])]
        selected = available

        if not selected:
            return {
                "task_type": task_type,
                "provider": None,
                "model": None,
                "fallback_chain": [],
                "max_tokens": 800,
                "temperature": 0.1 if needs_json else 0.3,
                "needs_json": needs_json,
            }

        return {
            "task_type": task_type,
            "provider": selected[0]["provider"],
            "model": selected[0]["model"],
            "fallback_chain": selected[1:],
            "max_tokens": 1200,
            "temperature": 0.1 if needs_json else 0.3,
            "needs_json": needs_json,
        }
```

## 调用封装骨架

```python
def _run_routed_task(self, task_type, prompt, text_length=0, needs_json=False):
    route = self.model_router.select_model(
        task_type=task_type,
        text_length=text_length,
        needs_json=needs_json,
    )

    if not route.get("provider"):
        return {
            "task_type": task_type,
            "route": route,
            "content": "未找到可用模型，请先配置API密钥。",
            "error": "no_available_model",
        }

    result = self.api_manager.call_with_fallback(prompt, route)
    result["task_type"] = task_type
    result["route"] = route
    return result
```

## 论文场景推荐 task_type

```text
abstract_analysis
literature_analysis
methodology_analysis
conclusion_analysis
structure_improvement
expression_improvement
summary
recommendation
topic_extraction
```

## 验证命令

```powershell
c:/Users/27375/Documents/BaiduSyncdisk/理论/窗/.venv/Scripts/python.exe -m py_compile "api_config_manager.py" "API增强版论文分析工具.py"
```

## 常见问题

### 1. 可初始化但调用失败

表现：客户端对象不为 `None`，但真实请求报错。

通常原因：
- API key 无效
- base URL 不通
- 网络被拦截
- 配额不足

处理：
- 在 attempts 中保留错误
- 不把这类失败误判为“未配置”

### 2. 未配置 provider 仍然长时间等待

原因：路由器使用了“所有候选”而不是“当前可用候选”。

处理：
- 只从 `available_candidates` 中选
- 若为空则立即返回 `no_available_model`