---
name: universal-agent-text-to-code-audit
description: Audit agent-facing prose (AGENTS.md, skills, cursor rules, architecture docs) and replace what you can with types, lints, tests, and scripts, then prove with before-and-after evals what text is still worth keeping. Use when instructions feel bloated, evals regress after adding docs, or you want less unstructured text in a repo.
triggers:
  - agent-facing text
  - prune skills
  - instruction eval
  - AGENTS.md audit
  - text is a liability
  - ablation eval
agent: universal
---

# Agent text to code audit

Unstructured instructions can help, but they can also waste context or hurt model performance. Prefer making the rule obvious in code, types, lints, and tests. Keep only the prose that earns its place, and prove that with evals.

## Credit

This skill is adapted from lauren ([@poteto](https://x.com/poteto)).

- Parent post: [unstructured agent-facing text as a liability](https://x.com/poteto/status/2128593148456898836)
- Follow-up prompt: [audit and ablation eval prompt](https://x.com/poteto/status/2128595523787431957)

The workflow below follows her prompt (full text recovered from the post's `note_tweet` field on 5 Dec 2026). Quote it, then run it as a repeatable procedure rather than a one-off chat.

## When to Use

- The repo has grown a large AGENTS.md, many skills, or overlapping cursor rules
- You suspect duplicate advice that already exists as a type, lint, or test
- You are about to add more documentation for agents and want a bar for keeping it

Do not use this as a license to delete human docs that people actually read (READMEs, product briefs) unless those files are also in the agent prompt path and the user asked to include them.

## The prompt (verbatim)

From [@poteto](https://x.com/poteto), 3 Dec 2026:

> increasingly feel like most if not all of the unstructured text you have in your codebase is a liability
>
> if you're being disciplined about it you should run evals. you may be surprised to see that it can hurt model performance
>
> much better to make it obvious in code so no text is needed

And the follow-up prompt:

> Audit all unstructured agent-facing text in this repo (AGENTS.md, skills, cursor rules, architecture/spec markdown docs) and replace as much of it as possible with executable code, types, lints, and tests. Then prove empirically what text actually earns its context window.
>
> 1. Inventory: list every doc, rule, and skill file, its byte size, and classify each claim into:
>    - Restates code or types (delete)
>    - Mechanically enforceable (convert into a linter, compiler check, typed API, or test, then delete the prose)
>    - Irreducible judgment call (candidate to keep, only if concise)
>
> 2. Prune and enforce: move enforceable rules into CI/lints/tests first, delete the dead prose, and shrink root instructions to only what automated checks cannot catch.
>
> 3. Run a blinded ablation eval before keeping any remaining instructions/skills:
>    - Pick 1 to 2 representative real tasks from this repo with an objective rubric and stress tests.
>    - Pre-register a prune rule before running (for example: drop the larger text set unless its median beats the smaller set by at least 2 points).
>    - Run 3 fresh isolated replicates per condition on clean commits that differ ONLY in the text under test:
>      - A: full current instructions/skills
>      - B: domain-only instructions
>      - C: minimal root instructions only (0 skills/extra docs)
>    - Audit transcripts for leaks (verify which files were actually opened vs just sitting in the system prompt).
>    - Grade blinded diffs + built artifacts only (strip branch names, SHAs, and notes) using a separate judge model + automated probe tests.
>
> 4. Report the scorecard, which docs/skills were never opened, where extra text hurt or helped, and delete everything that fails the pre-registered prune rule. Turn any recurring failure modes into tests or lints, not new prose.

## Steps

### 1. Inventory

List agent-facing files: `AGENTS.md`, `CLAUDE.md`, `.cursorrules`, `.cursor/rules`, skill `SKILL.md` files, always-applied rules, and architecture or spec markdown that gets injected into the agent. Record path, byte size, and (if you can) whether it is auto-loaded or only opened on demand.

Walk claims, not just files. Classify each claim:

| Class | What to do |
|-------|------------|
| Restates code or types | Delete the prose |
| Mechanically enforceable | Encode it as a lint, compiler or type check, typed API, or test, then delete the prose |
| Irreducible judgment | Candidate to keep, and only if it is concise |

Examples of enforceable rules: import restrictions, naming prefixes, max file size, required test files, forbidden APIs, schema shapes. Examples of judgment: when to ask the user, how to talk about a product, taste that cannot be unit-tested.

### 2. Prune and enforce

Implement the checks first (CI job, lint rule, type, generated client, fixture test). Only after they pass, remove the duplicated sentences from root instructions and skills. Shrink the always-on prompt to what automation cannot catch.

Do not commit, push, or delete large doc sets without the user's OK. Propose a branch and a report.

### 3. Blinded ablation eval

Do this before you keep a large remainder of instructions or skills.

- Choose 1 or 2 real tasks from this repo, with an objective rubric and stress cases.
- Pre-register the prune rule in the report (for example: drop the larger text set unless its median beats the smaller set by at least 2 points). Do not change the rule after you see scores.
- On clean commits that differ only in the text under test, run 3 fresh isolated replicates of each condition:
  - **A:** full current instructions and skills
  - **B:** domain-only instructions
  - **C:** minimal root instructions only (no extra skills or docs)
- Audit transcripts for leaks: which files were actually opened versus which only sat in the system prompt.
- Grade blinded diffs and built artifacts only. Strip branch names, SHAs, and notes. Use a separate judge model plus automated probe tests, not the same model run that produced the work.

If you cannot run a full eval in this environment, say so, still ship the inventory and the code-backed prunes you could prove with tests, and leave the ablation as a follow-up. Do not invent scores.

### 4. Report and follow through

Publish a scorecard: condition, median (or agreed metric), which docs or skills were never opened, where extra text helped or hurt. Delete or unload everything that fails the pre-registered rule. Turn recurring failures into tests or lints, not a new paragraph.

## Report template

```markdown
# Agent-facing text audit

- **Repo:**
- **Date:**
- **Pre-registered prune rule:**

## Inventory

| Path | Bytes | Loaded how | Claim summary | Class | Action |
|------|-------|------------|---------------|-------|--------|
| | | always / on demand | | restate / enforceable / judgment | keep / convert / delete |

## Code and CI changes

- Lint, test, or type added:
- Prose removed after those checks passed:

## Ablation

| Condition | Replicates | Median score | Notes |
|-----------|------------|--------------|-------|
| A full text | 3 | | |
| B domain-only | 3 | | |
| C minimal root | 3 | | |

Files never opened:

Outcome against the prune rule:

Follow-up tests or lints from failure modes:
```

## Pitfalls

- Deleting judgment calls (when to ask, safety, tone) because they are not unit-tested
- Adding lints that do not actually encode the old rule, then deleting the prose anyway
- Changing the prune rule after seeing results
- Grading unblinded diffs that still show branch names or commit messages
- Inventing eval scores when the eval did not run
- Committing mass deletions without the user asking
