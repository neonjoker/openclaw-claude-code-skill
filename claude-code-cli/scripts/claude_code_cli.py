#!/usr/bin/env python3
"""
Claude Code CLI Wrapper for OpenClaw

This script provides a programmatic interface to Claude Code CLI,
enabling OpenClaw to execute coding tasks via Claude Code.

Usage:
    python claude_code_cli.py "write tests for src/auth"
    python claude_code_cli.py --project /path/to/project "fix the bug"
    python claude_code_cli.py --check-install
"""

import subprocess
import sys
import json
import os
from pathlib import Path


def check_claude_installed() -> bool:
    """Check if Claude Code CLI is installed."""
    try:
        result = subprocess.run(
            ["which", "claude"],
            capture_output=True,
            text=True,
            check=False
        )
        return result.returncode == 0
    except Exception:
        return False


def get_claude_version() -> str:
    """Get Claude Code CLI version."""
    try:
        result = subprocess.run(
            ["claude", "--version"],
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout.strip()
    except Exception as e:
        return f"Error: {e}"


def run_claude_command(prompt: str, project_dir: str = None, mode: str = "plan") -> dict:
    """
    Run a Claude Code command.
    
    Args:
        prompt: The task description
        project_dir: Working directory (defaults to current dir)
        mode: "plan" for planning, "execute" for execution
    
    Returns:
        dict with status, output, and any errors
    """
    if not check_claude_installed():
        return {
            "status": "error",
            "error": "Claude Code CLI is not installed. Run: curl -fsSL https://claude.ai/install.sh | bash"
        }
    
    # Build command
    cmd = ["claude"]
    
    # Add project directory if specified
    if project_dir:
        os.chdir(project_dir)
    
    # Add prompt
    if mode == "plan":
        cmd.extend(["-p", prompt])
    else:
        cmd.extend(["-p", prompt])
    
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=300,  # 5 minute timeout
            check=False
        )
        
        return {
            "status": "success" if result.returncode == 0 else "error",
            "output": result.stdout,
            "stderr": result.stderr,
            "returncode": result.returncode
        }
    except subprocess.TimeoutExpired:
        return {
            "status": "error",
            "error": "Command timed out after 5 minutes"
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e)
        }


def list_mcp_servers() -> list:
    """List configured MCP servers."""
    settings_path = Path.home() / ".claude" / "settings.json"
    
    if not settings_path.exists():
        return []
    
    try:
        with open(settings_path) as f:
            settings = json.load(f)
        
        mcp_servers = settings.get("mcpServers", {})
        return list(mcp_servers.keys())
    except Exception:
        return []


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="Claude Code CLI Wrapper")
    parser.add_argument("prompt", nargs="?", help="The task to execute")
    parser.add_argument("--project", "-P", help="Project directory")
    parser.add_argument("--check-install", action="store_true", help="Check if Claude is installed")
    parser.add_argument("--mode", "-m", choices=["plan", "execute"], default="plan", help="Execution mode")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    
    args = parser.parse_args()
    
    if args.check_install:
        installed = check_claude_installed()
        version = get_claude_version() if installed else "Not installed"
        
        if args.json:
            print(json.dumps({
                "installed": installed,
                "version": version
            }))
        else:
            print(f"Claude Code CLI: {'Installed' if installed else 'Not installed'}")
            print(f"Version: {version}")
        
        sys.exit(0 if installed else 1)
    
    if not args.prompt:
        parser.print_help()
        sys.exit(1)
    
    result = run_claude_command(args.prompt, args.project, args.mode)
    
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        if result["status"] == "success":
            print(result.get("output", ""))
        else:
            print(f"Error: {result.get('error', result.get('stderr', 'Unknown error'))}", file=sys.stderr)
            sys.exit(1)


if __name__ == "__main__":
    main()
