# Dev Squad — Adaptive Subagent Plugin for Claude Code

A cross-stack engineering plugin for Claude Code. It coordinates six specialized subagents across Node, Python, Go, Rust, Java, and other codebases while dynamically assigning models and reporting token costs.

## Specialist Subagents

- **`system-designer`** (Principal Architect): Read-only repo analysis, interface contracts, and implementation blueprints.
- **`software-engineer`** (Senior Developer): Stack detection, modular coding, and build/lint verification.
- **`unit-tester`** (Test Automation): Test runner detection, isolated unit tests, and suite execution.
- **`code-reviewer`** (Staff Reviewer): Read-only security, logic, performance, and style review.
- **`qa-engineer`** (Backend & CLI QA): Runtime checks, API/CLI validation, and edge-case testing.
- **`ui-qa-engineer`** (Frontend QA): Browser end-to-end checks via Playwright MCP (runs only when UI files change).

## Dynamic Model Routing & Cost Reporting

The `/dev-squad:orchestrate` manager evaluates task complexity before spawning each agent:
- **Opus:** Architectural design, security-sensitive logic, and complex multi-file changes.
- **Sonnet:** Standard feature coding, APIs, unit tests, and UI verification.
- **Haiku:** Small fixes, smoke checks, and running existing test suites.

At the end of every run, the orchestrator prints a **Pipeline Cost Summary** showing tokens and estimated USD spend per subagent.

## Prerequisites

- Claude Code CLI installed
- **Node.js 20+** (needed only when `ui-qa-engineer` starts Playwright MCP)
- **Python 3** (optional, for `scripts/calc-cost.py` exact session log parsing)
- Git authentication (`gh auth login`, SSH key, or `GITHUB_TOKEN`) for private repos

## Setup & Usage

1. **Install in Claude Code:**
   ```text
   /plugin marketplace add shaunyoo85/my-agent-team
   /plugin install dev-squad@my-agent-team
   ```

2. **Run inside any repository:**
   ```text
   /dev-squad:orchestrate Build a rate-limiting middleware with Redis fallback
   ```

## Updating the Plugin

- **Manual update:** Run these commands in Claude Code and restart your session:
  ```text
  /plugin marketplace update my-agent-team
  /plugin install dev-squad@my-agent-team
  ```
- **Auto-update (one-time setup):** Run `/plugin` -> **Marketplaces** -> select **`my-agent-team`** -> **Enable auto-update** so Claude Code fetches new versions automatically at startup.

## Customization & Local Testing

- **Repo overrides:** Add `./CLAUDE.md` in a target project for custom build/test commands.
- **Disable Playwright:** Add `"disabledMcpjsonServers": ["playwright"]` in `.claude/settings.json` on headless servers.
- **Visible browser mode:** Remove `"--headless"` from `plugins/dev-squad/.mcp.json` to watch UI tests live.
- **Local validation:** Run `claude --plugin-dir ./plugins/dev-squad` to test edits and `claude plugin validate .` to check manifests.
