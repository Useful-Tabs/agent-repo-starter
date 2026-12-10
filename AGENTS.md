# Engineering instructions

The shared entry point for every coding agent working here (**Claude Code, Antigravity/Gemini,
OpenAI Codex, xAI Grok Build, and GitHub Copilot**). All five providers are equal first-class
peers with identical permissions and capabilities — no provider is another provider's boss.
Agent-specific files only add what applies to that agent alone.

Before work, read this file, `README.md` and `docs/engineering/RULEBOOK.md`, and check `git status`.
Shared procedures are in `.agents/skills/`.

## Non-negotiables
- Code, tests and CI decide what ships. An agent's verdict never does on its own.
- Search the existing code and docs before adding a module, dependency or abstraction.
- Smallest testable change, with a test for the failure path.
- No secrets, local state or build output in Git.
- Never weaken a check, widen a permission or raise a limit as a side effect of another change.
- Unknown or malformed output fails closed. Nothing is marked done without evidence.

## Commands
- Tests: `npm test` (replace with this project's command)

## Before handing back
Summary; files changed; tests run with results; tests not run and why; risk; open questions.
