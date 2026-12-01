# Rulebook

Each rule has a number so it can be mapped to where it is enforced (`RULEBOOK_MAPPING.md`).

1. **Evidence decides.** A change is done when a test or check shows it, not when an agent says so.
2. **Fail closed.** Output that cannot be read is a failure, never a pass.
3. **Small changes.** One concern per change, with its own test.
4. **One source of truth.** Each list, limit and stage is defined once and read from there.
5. **No silent widening.** Checks, permissions and limits change only in their own reviewed change.
6. **No secrets in Git.** Keys live in the environment or an encrypted store.
7. **Record decisions.** A choice someone would ask "why?" about gets a record in `docs/adr/`.
