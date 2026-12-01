# Where each rule is enforced

A rule that only lives in prose is a wish. Fill this table in as enforcement is added.

| Rule | Enforced by | Guidance only? |
| --- | --- | --- |
| 1 Evidence decides | CI test job | |
| 2 Fail closed | tests for each parser's bad-input path | |
| 3 Small changes | review | yes |
| 4 One source of truth | | |
| 5 No silent widening | CODEOWNERS on the config files | |
| 6 No secrets in Git | secret scanning in CI | |
| 7 Record decisions | review | yes |
