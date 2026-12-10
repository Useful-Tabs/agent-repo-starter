# Antigravity / Gemini overlay

Antigravity automatically loads `AGENTS.md` alongside this file. Only put Antigravity-specific
deltas here so rules stay single-sourced and well under the 24 KB per-file / 20,000-token rules
budget.

- Shared skills live in `.agents/skills/` (auto-discovered on demand).
- Lifecycle hooks live in `.agents/hooks.json` (camelCase protojson stdin/stdout).
- Keep existing `.claude/`, `.codex/`, and `.grok/` overlays intact when editing shared rules.
