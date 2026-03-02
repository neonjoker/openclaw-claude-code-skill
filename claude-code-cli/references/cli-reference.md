# Claude Code CLI 参考

## 安装

### macOS / Linux / WSL
```bash
curl -fsSL https://claude.ai/install.sh | bash
```

### Windows PowerShell
```powershell
irm https://claude.ai/install.ps1 | iex
```

### Windows CMD
```batch
curl -fsSL https://claude.ai/install.cmd -o install.cmd && install.cmd && del install.cmd
```

### Homebrew (macOS)
```bash
brew install --cask claude-code
```

### WinGet (Windows)
```powershell
winget install Anthropic.ClaudeCode
```

## 基本命令

### 启动交互式会话
```bash
cd your-project
claude
```

### 直接执行
```bash
claude -p "write tests for the auth module"
```

### 管道输入
```bash
git diff main | claude -p "review for security issues"
tail -f app.log | claude -p "alert me if you see anomalies"
```

## CLI 参数

| 参数 | 描述 |
|------|------|
| `-p, --prompt` | 直接执行提示并退出 |
| `--continue` | 继续之前的会话 |
| `--resume` | 恢复被中断的会话 |
| `--output-format` | 输出格式 (text/json) |
| `--verbose` | 详细输出 |
| `--debug` | 调试模式 |
| `--help` | 显示帮助 |

## 内置命令（Slash Commands）

在交互式会话中可用：

| 命令 | 描述 |
|------|------|
| `/help` | 显示帮助 |
| `/clear` | 清除当前会话 |
| `/status` | 显示当前任务状态 |
| `/approve` | 批准所有操作 |
| `/diff` | 显示待应用的更改 |
| `/commit` | 创建 git commit |
| `/gh` | GitHub 集成命令 |
| `/teleport` | 转移会话到 web |
| `/desktop` | 转移会话到桌面应用 |

## 配置文件

### 位置
- macOS/Linux: `~/.claude/settings.json`
- Windows: `%APPDATA%\Claude\settings.json`

### 示例配置
```json
{
  "theme": "dark",
  "editor": "vscode",
  "autoApprove": [],
  "hooks": {
    "after_edit": "prettier --write {{file}}",
    "before_commit": "npm run lint"
  },
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "~/projects"]
    }
  }
}
```

## MCP 服务器

### 官方服务器

| 服务器 | 命令 |
|--------|------|
| 文件系统 | `npx -y @modelcontextprotocol/server-filesystem <path>` |
| GitHub | `npx -y @modelcontextprotocol/server-github` |
| GitLab | `npx -y @modelcontextprotocol/server-gitlab` |
| Jira | `npx -y @modelcontextprotocol/server-jira` |
| Slack | `npx -y @modelcontextprotocol/server-slack` |
| Google Drive | `npx -y @modelcontextprotocol/server-google-drive` |

### 配置示例
```json
{
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "your-token"
      }
    }
  }
}
```

## 环境变量

| 变量 | 描述 |
|------|------|
| `ANTHROPIC_API_KEY` | API 密钥（如不使用 OAuth） |
| `CLAUDE_CODE_HOME` | 自定义配置目录 |
| `CLAUDE_CODE_MODEL` | 默认模型 |
| `CLAUDE_CODE_MAX_ITERATIONS` | 最大迭代次数 |

## 常见用例

### 1. 代码审查
```bash
git diff origin/main | claude -p "review for bugs and security issues"
```

### 2. 写测试
```bash
claude -p "write comprehensive tests for src/services/auth.ts"
```

### 3. 修复 Bug
```bash
claude -p "fix the null pointer exception in UserService.java, here's the stack trace: ..."
```

### 4. 重构代码
```bash
claude -p "refactor this module to use dependency injection"
```

### 5. 创建 Commits
```bash
claude -p "stage all changes and create a commit with a descriptive message"
```

### 6. 更新依赖
```bash
claude -p "update all npm dependencies and fix any breaking changes"
```

## 最佳实践

1. **明确具体的提示** - 描述期望的结果，而非步骤
2. **小步迭代** - 将大任务分解为小步骤
3. **审查更改** - 在应用前检查 diff
4. **使用 CLAUDE.md** - 设置项目特定的指南
5. **配置 Hooks** - 自动运行格式化/lint

## 故障排除

### 认证问题
```bash
claude logout
claude login
```

### 清除缓存
```bash
rm -rf ~/.claude/cache
```

### 重置配置
```bash
mv ~/.claude/settings.json ~/.claude/settings.json.bak
```

### 检查日志
```bash
tail -f ~/.claude/logs/claude.log
```

## 资源

- [官方文档](https://code.claude.com/docs)
- [CLI 参考](https://code.claude.com/docs/cli-reference)
- [MCP 服务器](https://code.claude.com/docs/mcp)
- [Skills](https://code.claude.com/docs/skills)
