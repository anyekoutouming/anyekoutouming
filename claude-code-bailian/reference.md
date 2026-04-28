# Claude Code 接入阿里云百炼（千问）配置手册

本文档基于实际配置过程整理，涵盖从零到可用的完整步骤、Coding Plan 与按量付费区别，以及常见报错的排查与解决。

---

## 一、配置前准备

### 1.1 确认账号与产品类型

| 类型 | 说明 | Base URL | API Key 来源 |
|------|------|----------|--------------|
| **按量付费** | 在百炼控制台「密钥管理」创建 API Key | `https://dashscope.aliyuncs.com/apps/anthropic` | 密钥管理 |
| **Coding Plan** | 订阅套餐（如 Coding Plan Lite），使用套餐专属 Key | `https://coding.dashscope.aliyuncs.com/apps/anthropic` | 订阅套餐 → 套餐专属 API Key |

**重要**：Coding Plan 的 Key 必须搭配 **Coding Plan 专属 Base URL**，不能使用按量付费的 Base URL，否则会报 **403 invalid api-key**。

### 1.2 需要准备的信息

- 百炼 API Key（`sk-sp-xxxx` 或按量付费 Key）
- 确认是「按量付费」还是「Coding Plan」，以选择对应 Base URL
- 默认模型（推荐 `qwen3.5-plus`）

---

## 二、配置步骤总览

| 步骤 | 内容 | 说明 |
|------|------|------|
| 1 | 用户级 Claude Code 配置 | `~/.claude/settings.json`（Base URL、API Key、模型） |
| 2 | 跳过登录提示 | Cursor/VS Code 设置 `claudeCode.disableLoginPrompt`；可选 `~/.claude.json` 的 onboarding |
| 3 | 扩展默认模型 | Cursor/VS Code 设置 `claudeCode.selectedModel` 为千问模型名 |
| 4 | （可选）用户环境变量 | 便于终端 `claude` 与扩展共用 |
| 5 | （可选）项目级覆盖 | 项目 `.claude/settings.json`、`.vscode/settings.json` |

---

## 三、详细配置

### 3.1 用户级 Claude Code 配置（必做）

**路径**（Windows）：`C:\Users\%USERNAME%\.claude\settings.json`

**按量付费示例**：

```json
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://dashscope.aliyuncs.com/apps/anthropic",
    "ANTHROPIC_API_KEY": "你的按量付费API_KEY",
    "ANTHROPIC_MODEL": "qwen3.5-plus"
  }
}
```

**Coding Plan 示例**（套餐专属 Key + 专属 Base URL）：

```json
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://coding.dashscope.aliyuncs.com/apps/anthropic",
    "ANTHROPIC_API_KEY": "你的套餐专属API_KEY",
    "ANTHROPIC_MODEL": "qwen3.5-plus"
  }
}
```

### 3.2 Cursor / VS Code 扩展设置（必做）

**路径**（Windows）：`%APPDATA%\Cursor\User\settings.json`（Cursor）或对应 VS Code 用户设置。

必须或强烈建议的项：

| 设置项 | 值 | 说明 |
|--------|-----|------|
| `claudeCode.disableLoginPrompt` | `true` | 使用第三方 API 时跳过登录界面 |
| `claudeCode.selectedModel` | `qwen3.5-plus`（或其它百炼支持的模型） | 扩展默认使用千问模型名，避免 400 model not supported |

示例片段：

```json
{
  "claudeCode.disableLoginPrompt": true,
  "claudeCode.selectedModel": "qwen3.5-plus"
}
```

**说明**：百炼不支持 Anthropic 的模型名（如 `claude-sonnet-4-6`），若 `selectedModel` 为 Claude 模型名，会报 **400 model xxx is not supported**。

### 3.3 跳过 CLI 首次登录（可选）

**路径**（Windows）：`C:\Users\%USERNAME%\.claude.json`

```json
{
  "hasCompletedOnboarding": true
}
```

用于终端运行 `claude` 时不再强制走 Anthropic 登录流程。

### 3.4 用户级环境变量（可选，便于 CLI 与扩展一致）

PowerShell（永久，用户级）：

```powershell
# Coding Plan 用户
[Environment]::SetEnvironmentVariable("ANTHROPIC_BASE_URL", "https://coding.dashscope.aliyuncs.com/apps/anthropic", [EnvironmentVariableTarget]::User)
[Environment]::SetEnvironmentVariable("ANTHROPIC_API_KEY", "你的API_KEY", [EnvironmentVariableTarget]::User)
[Environment]::SetEnvironmentVariable("ANTHROPIC_MODEL", "qwen3.5-plus", [EnvironmentVariableTarget]::User)
```

按量付费用户将上述 Base URL 改为：`https://dashscope.aliyuncs.com/apps/anthropic`。  
设置后需**新开终端**生效。

### 3.5 项目级配置（可选）

- **`.claude/settings.json`**：与 3.1 结构相同，用于覆盖本项目使用的 Base URL / Key / 模型。
- **`.vscode/settings.json`**：可为终端注入环境变量，例如：

```json
{
  "terminal.integrated.env.windows": {
    "ANTHROPIC_BASE_URL": "https://coding.dashscope.aliyuncs.com/apps/anthropic",
    "ANTHROPIC_API_KEY": "你的API_KEY",
    "ANTHROPIC_MODEL": "qwen3.5-plus"
  }
}
```

若项目曾配置过本地代理（如 `http://localhost:8080`），需改为百炼的 Base URL，否则会出现 **ConnectionRefused**。

---

## 四、故障排查（按报错类型）

### 4.1 API Error: Unable to connect to API (ConnectionRefused)

**原因**：实际请求发到了本机地址（如 `http://localhost:8080`），而本地代理未启动或未使用代理。

**处理**：

1. 检查项目内是否覆盖了 Base URL：  
   查看 **`.claude/settings.json`**、**`.vscode/settings.json`** 中的 `ANTHROPIC_BASE_URL`。
2. 若为百炼直连，应设为：  
   - 按量付费：`https://dashscope.aliyuncs.com/apps/anthropic`  
   - Coding Plan：`https://coding.dashscope.aliyuncs.com/apps/anthropic`  
3. 删除或修改为上述地址后，重载 Cursor/VS Code 或新开终端再试。

### 4.2 API Error: 403 invalid api-key

**原因**：Base URL 与 API Key 类型不匹配。常见为使用 **Coding Plan 专属 Key** 却配了**按量付费**的 Base URL。

**处理**：

1. 在百炼控制台确认 Key 来源：  
   - 来自「订阅套餐」→ 使用 **Coding Plan 专属 Base URL**：`https://coding.dashscope.aliyuncs.com/apps/anthropic`  
   - 来自「密钥管理」按量付费 → 使用：`https://dashscope.aliyuncs.com/apps/anthropic`  
2. 在 `~/.claude/settings.json` 及项目内相关配置中统一修改 `ANTHROPIC_BASE_URL`。  
3. 确认 Key 未过期、未禁用，且复制时无多余空格或换行。

### 4.3 API Error: 400 — model xxx is not supported

**原因**：请求中使用的模型名为 Anthropic 模型（如 `claude-sonnet-4-6`），百炼只支持千问系列模型名。

**处理**：

1. 在 Cursor/VS Code **用户设置**中设置：  
   `claudeCode.selectedModel` = `qwen3.5-plus`（或 `qwen3-coder-next` 等百炼支持的模型）。  
2. 或在对话内用 `/model qwen3.5-plus` 切换。  
3. 确保 `~/.claude/settings.json` 的 `ANTHROPIC_MODEL` 也为百炼支持的模型名。

### 4.4 仍出现登录界面

**处理**：

1. 在 Cursor/VS Code 设置中搜索「Claude Code login」，勾选 **Disable Login Prompt**（`claudeCode.disableLoginPrompt`: `true`）。  
2. 重载窗口：`Ctrl+Shift+P` → “Developer: Reload Window”。

---

## 五、配置检查清单

使用前可逐项确认：

- [ ] **Base URL** 与 Key 类型一致（Coding Plan → 专属 URL，按量付费 → 按量 URL）
- [ ] **API Key** 正确、未过期、未禁用，且无多余空格
- [ ] **`~/.claude/settings.json`** 中 `env.ANTHROPIC_MODEL` 为百炼支持的模型名
- [ ] **Cursor/VS Code** 中 `claudeCode.disableLoginPrompt` = `true`，`claudeCode.selectedModel` = 千问模型名（如 `qwen3.5-plus`）
- [ ] 项目内无 `ANTHROPIC_BASE_URL` 指向 `localhost` 的覆盖
- [ ] 修改配置后已**新开终端**或**重载窗口**

---

## 六、百炼支持的模型名示例

| 系列 | 模型名示例 |
|------|------------|
| 千问 Plus | qwen3.5-plus、qwen3.5-plus-2026-02-15、qwen-plus、qwen-plus-latest |
| 千问 Max | qwen3-max、qwen3-max-2026-01-23、qwen3-max-preview |
| 千问 Flash | qwen3.5-flash、qwen-flash |
| 千问 Coder | qwen3-coder-next、qwen3-coder-plus、qwen3-coder-flash |

更多以[阿里云百炼模型列表](https://help.aliyun.com/zh/model-studio/claude-code)为准。

---

## 七、参考

- [Claude Code - 阿里云百炼帮助中心](https://help.aliyun.com/zh/model-studio/claude-code)
- [Claude Code in VS Code - Use third-party providers](https://code.claude.com/docs/en/vs-code#use-third-party-providers)
