# agent-repo-starter

Lay out one repository for several coding agents (Claude Code, Codex, Grok Build and others)
without their instructions drifting apart.

When each agent gets its own full instruction file, the files disagree within weeks: a rule is
fixed in one and not the others. This layout keeps one shared entry point and makes every
agent-specific file a thin overlay on it.

## What is in it

| File | Role |
| --- | --- |
| `AGENTS.md` | The one shared entry point. Every rule that applies to all agents lives here |
| `CLAUDE.md` | Claude Code overlay. It imports `AGENTS.md` and adds only what is Claude-specific |
| `GEMINI.md` | Antigravity / Gemini overlay. Thin Antigravity-specific deltas only (auto-loads alongside `AGENTS.md`) |
| `.codex/AGENTS.override.md` | Codex overlay |
| `.grok/rules/project.md` | Grok Build overlay |
| `.agents/skills/` | Shared procedures, one `SKILL.md` each. Never copied into one agent's own folder |
| `.agents/hooks.json` | Antigravity lifecycle hooks (e.g. secret-file and force-push guards) |
| `docs/engineering/RULEBOOK.md` | Seven numbered rules |
| `docs/engineering/RULEBOOK_MAPPING.md` | Where each rule is enforced, and which are guidance only |
| `docs/adr/` | Decision records, starting with "record decisions" |

## Start a repository from it

1. On GitHub, click **Use this template**, or:

   ```sh
   gh repo create my-project --template Useful-Tabs/agent-repo-starter --private --clone
   ```

2. In `AGENTS.md`, replace the commands under **Commands** with your project's own.
3. Delete the overlays for agents you do not use.
4. As you add enforcement (a CI job, a test, a protected file), record it in
   `RULEBOOK_MAPPING.md`. A rule with nothing in the "Enforced by" column is a wish.

To add the layout to an existing repository, copy the files in and merge any instructions you
already have into `AGENTS.md`, keeping the overlays thin.

## The ideas behind it

- **One source of truth.** A rule is written once, in `AGENTS.md`. Overlays add, never repeat.
- **Rules are enforced in code where possible.** The mapping file shows which are and which are not.
- **Fail closed.** Output an agent cannot verify is a failure, not a pass.
- **Decisions are recorded.** The next session can read why, instead of re-arguing it.

## Status

`0.0.1-alpha`. Usable as is; the file names and the rulebook may still change before 0.1.0.
See `CHANGELOG.md`.

This repository is exported from an upstream monorepo. See `CONTRIBUTING.md` for how pull
requests are handled, and `SECURITY.md` to report a vulnerability.
