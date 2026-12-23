# Dev Squad — Plug-and-Play Engineering Subagents for Claude Code

A stack-agnostic engineering team packaged as a **Claude Code Plugin**. Spawn and coordinate six specialized subagents across any codebase (Node.js, Python, Go, Rust, Java, etc.) with a single command.

## Included Subagents

| Agent | Role | Access & Capabilities |
| :--- | :--- | :--- |
| **`system-designer`** | Principal Architect | Read-only codebase discovery, API contracts, file-by-file specs |
| **`software-engineer`** | Senior Developer | Stack auto-detection, modular implementation, build/lint checks |
| **`unit-tester`** | Test Automation | Framework discovery, isolated unit tests, test runner execution |
| **`code-reviewer`** | Staff Reviewer | Read-only security, logic, performance, and idiom audit |
| **`qa-engineer`** | Backend & System QA | Runtime smoke checks, API/CLI testing, and adversarial edge cases |
| **`ui-qa-engineer`** | Frontend & Browser QA | End-to-end browser testing via **Playwright MCP** (auto-triggered on web UI changes) |

---

## Prerequisites

- [Claude Code CLI](https://claude.com) installed
- **Node.js 20+** (required only when `ui-qa-engineer` launches `@playwright/mcp@latest`)
- Git authentication configured (`gh auth login`, SSH key, or `GITHUB_TOKEN`) if this repository is **private**

---

## Quick Start

### 1. Install the Plugin
Run these two commands inside Claude Code:

```text
/plugin marketplace add shaunyoo85/my-agent-team
/plugin install dev-squad@my-agent-team
```

### 2. Run Your Engineering Team in Any Project
Open Claude Code inside any repository and run `/dev-squad:orchestrate`:

```text
/dev-squad:orchestrate Build a rate-limiting middleware with Redis fallback
```

The orchestrator will automatically:
1. Dispatch **`system-designer`** to map your stack and draft a technical spec.
2. Hand off implementation to **`software-engineer`**.
3. Run **`unit-tester`** until all unit tests pass.
4. Run **`code-reviewer`** and **`qa-engineer`** in parallel (plus **`ui-qa-engineer`** with Playwright whenever frontend UI files are touched).
5. Loop back to fix any blocking defects before marking the task complete.

---

## Customization & Overrides

- **Project-specific rules:** Add a `./CLAUDE.md` in any target repo to define custom build/test commands or coding conventions.
- **Hard-disable Playwright on headless servers:** Add `"disabledMcpjsonServers": ["playwright"]` to `~/.claude/settings.json` or a project's `.claude/settings.json`.
- **Visible browser debugging:** Remove `"--headless"` from `plugins/dev-squad/.mcp.json` to watch Playwright interact with your UI in real time.

---

## Local Development & CI

- **Test local plugin changes before pushing:**
  ```bash
  claude --plugin-dir ./plugins/dev-squad
  ```
- **Validate plugin manifests and subagent frontmatter:**
  ```bash
  claude plugin validate .
  ```
  *(Automated validation also runs on every push and pull request via `.github/workflows/validate-plugin.yml`.)*
- **Pull updates after pushing changes:**
  ```text
  /plugin marketplace update my-agent-team
  ```
