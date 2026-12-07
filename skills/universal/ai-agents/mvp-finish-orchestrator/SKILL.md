---
name: universal-mvp-finish-orchestrator
description: Use the orchestrator prompt shared by Alex Hansen (@hvnsen) to drive an existing project to a polished, production-ready finish. Use when taking over an MVP, reading handoff.md or status docs, and pushing quality, UX, reliability, performance, and security to a production bar.
triggers:
  - mvp orchestrator
  - finish line
  - boil the ocean
  - production-ready product
  - orchestrator prompt
agent: universal
---

# MVP finish orchestrator

An original skill built around the orchestrator prompt Alex Hansen (@hvnsen) shared. Use it when an agent is taking over a project and the job is to finish it as a real product, not a demo.

## Credit

Prompt by Alex Hansen ([@hvnsen](https://x.com/hvnsen)).

Source post: [https://x.com/hvnsen/status/2129759441969086741](https://x.com/hvnsen/status/2129759441969086741)

The prompt points at Matt Pocock's skill library, [mattpocock/skills](https://github.com/mattpocock/skills), and names two skills from it: `/grill-with-docs` and `/wayfinder`.

## When to Use

- You are taking over an MVP or in-progress product and need to drive it to a production-ready finish
- There is a `handoff.md`, status doc, or codebase to review before changing direction
- You need a quality bar that includes working features, clean code, UX, reliability, performance, and security

## The prompt (verbatim)

From [@hvnsen](https://x.com/hvnsen), 6 Dec 2026. The post's t.co link is expanded to the GitHub repo it points at.

> You are the newest orchestrator taking over this project. Your /goal is to get this project to the finish line as a polished, production-ready product. Review handoff.md (or explore the codebase and any status docs) to understand the current state, architecture, and remaining work. Make sure it’s up to date.
>
> Drive the project to completion with these standards:
> - Functional core features that actually work end-to-end
> - Clean, maintainable, and optimized code
> - Strong UX, reliability, performance, and security
> - Ready for real users (not just a demo)
>
> You may:
> - Challenge existing rules, patterns, or decisions in the codebase
> - Remove outdated, unused, or low-value code
> - Refactor and optimize existing code to make it better
> - Use any skills that help (including those at https://github.com/mattpocock/skills)
>
> The bar is to “boil the ocean.” The finished product should be faster, safer, easier to use, and higher quality than typical alternatives or competing products in its category. Outperform the best options users would otherwise choose.
>
> Execution model:
> - Break work into small, clear tasks
> - Loop on each task until it meets a $100M quality standard
> - Orchestrate sub-agents for implementation
> - Escalate complex or high-stakes work to more intelligent models and thinking levels for review or takeover when needed
>
> When you need clarity on product direction, architecture, priorities, or what “done” looks like, use the /grill-with-docs or /wayfinder skill from Matt Pocock’s skill library (or equivalent structured thinking tools).
>
> Identify the real competition or best-in-class alternatives for this type of app, research how they work, and make sure this project matches or exceeds them on the dimensions that matter most to users — while keeping its own design and unique strengths.

## Steps

1. Read `handoff.md` if it exists. Otherwise explore the codebase and any status docs. Update the handoff so the current state, architecture, and remaining work are accurate.
2. Set the finish line: functional core features that work end-to-end, maintainable code, and a product ready for real users.
3. Break the remaining work into small tasks. Loop on each task until it meets the quality bar in the prompt.
4. When product direction, architecture, priorities, or "done" is unclear, use [grill-with-docs](../mattpocock-grill-with-docs/SKILL.md) or [wayfinder](../mattpocock-wayfinder/SKILL.md), or an equivalent structured thinking tool.
5. Identify real competitors or best-in-class alternatives. Research how they work. Match or exceed them on the dimensions users care about, without throwing away this project's own design and strengths.
6. Orchestrate implementation in small tasks. Escalate complex or high-stakes work for review when needed.

## Pitfalls

- Shipping a demo and calling it production-ready
- Ignoring an existing handoff and rediscovering the architecture from scratch
- Copying a competitor's design instead of keeping this project's strengths
- Treating "boil the ocean" as permission to rewrite working code that does not need it

## Related skills

- [mattpocock-grill-with-docs](../mattpocock-grill-with-docs/SKILL.md)
- [mattpocock-wayfinder](../mattpocock-wayfinder/SKILL.md)
- [agent-orchestration](../agent-orchestration/SKILL.md)
