---
name: claude-code-cli
description: 通过 Claude Code CLI 执行编程任务。当需要：(1) 让 AI 读取/编辑代码库，(2) 运行命令并验证结果，(3) 创建 commits/PRs，(4) 自动化开发任务（写测试、修复 lint 错误、更新依赖），(5) 使用 MCP 连接外部工具时使用。触发词："claude code"、"用 Claude 写代码"、"运行 claude"、"/cc"。
---

# Claude Code CLI Skill

通过 Claude Code CLI 在终端中执行 AI 编程任务。

## 快速开始

```bash
# 在项目中启动 Claude Code
cd your-project
claude

# 或直接执行命令
claude "write tests for the auth module"
claude "fix the lint errors in src/"
claude "commit my changes with a descriptive message"
```

## 何时使用此 Skill

当用户需要以下操作时触发：
- AI 辅助编程（读取代码库、编辑文件、运行命令）
- 自动化开发任务（写测试、修复 bug、更新依赖）
- Git 操作（commits、branches、pull requests）
- 使用 MCP 连接外部工具（Jira、Slack、Google Drive 等）
- 运行多步骤开发工作流

## 安装检查

首先检查 Claude Code 是否已安装：

```bash
which claude
claude --version
```

如果未安装，引导用户安装：

**macOS/Linux:**
```bash
curl -fsSL https://claude.ai/install.sh | bash
```

**Windows PowerShell:**
```powershell
irm https://claude.ai/install.ps1 | iex
```

## 基本用法

### 1. 交互式会话

```bash
cd project-directory
claude
```

启动交互式会话，Claude 会：
- 读取整个代码库
- 理解项目结构
- 执行多步骤任务
- 运行命令验证结果

### 2. 直接执行模式

```bash
# 单行命令
claude -p "add error handling to the database connection"

# 管道输入
git diff main | claude -p "review for security issues"

# 监控日志
tail -f app.log | claude -p "alert me if you see anomalies"
```

### 3. 常用工作流

| 任务 | 命令示例 |
|------|----------|
| 写测试 | `claude "write tests for src/auth"` |
| 修复 bug | `claude "fix the null pointer error in UserService.java"` |
| 创建 commit | `claude "commit my changes"` |
| 代码审查 | `git diff | claude -p "review this PR"` |
| 更新依赖 | `claude "update all dependencies and fix breaking changes"` |

## 配置选项

### CLAUDE.md（项目记忆）

在项目根目录创建 `CLAUDE.md` 文件，设置：
- 编码规范
- 架构决策
- 首选库
- 审查清单

示例：
```markdown
# Project Guidelines

## Tech Stack
- React 18 with TypeScript
- Tailwind CSS for styling
- Vitest for testing

## Code Style
- Functional components with hooks
- Strict null checks
- ESLint: Airbnb config
```

### MCP 服务器配置

编辑 `~/.claude/settings.json` 添加 MCP 服务器：

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "~/projects"]
    },
    "github": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "<your-token>"
      }
    }
  }
}
```

## 高级功能

### 子代理（多 Agent 协作）

```bash
# 启动主 agent 协调多个子 agent
claude "build a full-stack feature with frontend and backend"
```

### Hooks（自动执行命令）

在 `~/.claude/settings.json` 配置：

```json
{
  "hooks": {
    "after_edit": "prettier --write {{file}}",
    "before_commit": "npm run lint && npm run test"
  }
}
```

### 远程会话

```bash
# 将会话转移到其他设备
/desktop    # 转移到桌面应用
/teleport   # 转移到 web 会话
```

## 故障排除

### 常见问题

1. **认证失败**: 运行 `claude login` 重新登录
2. **命令未找到**: 确认已正确安装，检查 PATH
3. **权限错误**: 确保项目目录有读写权限
4. **API 限制**: 检查订阅状态和配额

### 获取帮助

```bash
claude --help
claude /help
```

## 参考文档

- [完整 CLI 参考](https://code.claude.com/docs/cli-reference)
- [MCP 服务器](https://code.claude.com/docs/mcp)
- [Skills 和 Commands](https://code.claude.com/docs/skills)
- [Hooks 配置](https://code.claude.com/docs/hooks)

## 安全注意事项

- 审查所有文件修改后再接受
- 谨慎授予 destructive 操作权限
- 不要在敏感目录运行未审查的命令
- 使用 `/approve` 模式进行关键操作
