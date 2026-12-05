# Agent text to code audit

Use when auditing AGENTS.md, skills, or cursor rules and replacing prose with types, lints, and tests.

## Credit

Workflow from lauren ([@poteto](https://x.com/poteto)): [parent post](https://x.com/poteto/status/2128593148456898836) and [eval prompt](https://x.com/poteto/status/2128595523787431957).

## Rules

1. Inventory claims: restate (delete), enforceable (encode then delete), or judgment (keep only if concise)
2. Land the lint, type, or test before removing the sentence
3. Pre-register a prune rule, then run a blinded A/B/C ablation (3 replicates) before keeping a large text set
4. Do not invent eval scores; do not commit deletions unless the user asked

## Anti-Patterns

- More documentation to "fix" a failure that should have been a test
- Unblinded grading or a prune rule chosen after the scores
