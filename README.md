# Dev Squad — Plug-and-Play Engineering Subagents for Claude Code

A stack-agnostic engineering team packaged as a **Claude Code Plugin**. Spawn and coordinate five specialized subagents across any codebase (Node.js, Python, Go, Rust, Java, etc.) with a single command.

## Included Subagents

| Agent | Role | Access & Capabilities |
| :--- | :--- | :--- |
| **`system-designer`** | Principal Architect | Read-only codebase discovery, API contracts, file-by-file specs |
| **`software-engineer`** | Senior Developer | Stack auto-detection, modular implementation, build/lint checks |
| **`unit-tester`** | Test Automation | Framework discovery, isolated unit tests, test runner execution |
| **`code-reviewer`** | Staff Reviewer | Read-only security, logic, performance, and idiom audit |
| **`qa-engineer`** | Black-Box QA | Runtime smoke checks, API testing, and **Playwright browser automation** |

---

## Prerequisites

- [Claude Code CLI](https://code.claude.com) installed
- **Node.js 20+** (required for `npx @playwright/mcp@latest` browser automation)

---

## Quick Start (30 Seconds)

### 1. Install the Plugin
Run these two commands inside Claude Code:

```text
/plugin marketplace add <your-github-username>/my-agent-team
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
4. Run **`code-reviewer`** and **`qa-engineer`** (with Playwright) in parallel.
5. Loop back to fix any blocking defects before marking the task complete.

---

## Local Development & Customization

- **Test local plugin edits without pushing:**
  ```bash
  claude --plugin-dir ./plugins/dev-squad
  ```
- **Validate plugin manifests and frontmatter:**
  ```bash
  claude plugin validate .
  ```
- **Visible browser debugging:** Remove `"--headless"` from `plugins/dev-squad/.mcp.json` to watch Playwright interact with your app in real time.
- **Project-specific overrides:** Add a `./CLAUDE.md` in any target repo to specify custom build/test commands or coding conventions.
