# Claude Code CLI Skill for OpenClaw

通过 Claude Code CLI 在 OpenClaw 中执行 AI 编程任务。

## 📦 安装

```bash
git clone https://github.com/neonjoker/openclaw-claude-code-skill.git
cp -r openclaw-claude-code-skill/claude-code-cli ~/.openclaw/workspace/skills/
```

## 🚀 使用

触发词：`claude code`、`用 Claude 写代码`、`运行 claude`、`/cc`

## 📁 文件结构

```
claude-code-cli/
├── SKILL.md                      # Skill 说明和使用指南
├── scripts/
│   └── claude_code_cli.py        # Python CLI 包装脚本
└── references/
    └── cli-reference.md          # Claude Code CLI 完整参考
```

## 🔧 前置要求

```bash
# macOS/Linux
curl -fsSL https://claude.ai/install.sh | bash

# Windows PowerShell
irm https://claude.ai/install.ps1 | iex
```

## 📖 License

MIT
