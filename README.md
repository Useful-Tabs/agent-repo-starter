# agent-repo-starter

Lay out one repository for several coding agents without drift: one shared entry file, thin overlays, shared skills, a mapped rulebook.

## Use

A layout for a repository that several coding agents work in, without their instructions
drifting apart.

| File | Role |
| --- | --- |
| `AGENTS.md` | The one shared entry point. Every rule that applies to all agents lives here |
| `CLAUDE.md`, `.grok/rules/project.md`, `.codex/AGENTS.override.md` | Thin overlays: only what applies to that agent |
| `.agents/skills/` | Shared procedures, one `SKILL.md` each, never copied into an agent's own skill folder |
| `docs/engineering/RULEBOOK.md` | Numbered rules |
| `docs/engineering/RULEBOOK_MAPPING.md` | Where each rule is enforced, and which are guidance only |
| `docs/adr/` | Decision records |

Use it as a GitHub template, then replace the commands in `AGENTS.md` with your own.

## Develop

```sh
node --test
```

This repository is exported from an upstream monorepo. See `CONTRIBUTING.md` for how pull
requests are handled, and `SECURITY.md` to report a vulnerability.
