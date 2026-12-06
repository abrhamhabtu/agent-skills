---
name: universal-ui-skills
description: Pointer to Ibelick's UI Skills registry for design-engineer skills. Use when you want to browse or fetch skills from ui-skills.com rather than a single vendored skill.
triggers:
  - ui-skills
  - ibelick
  - ui skills registry
agent: universal
---

# UI Skills (registry guide)

This is an original wrapper, not a copy of the upstream repo. [ibelick/ui-skills](https://github.com/ibelick/ui-skills) is an MIT-licensed website and registry (the ui-skills.com app, CLI, and MCP), not a traditional skill folder. This repo does not vendor the site, fonts, or app source.

Created by Julien Thibeaut (@Ibelick). Site: [ui-skills.com](https://www.ui-skills.com/). Ibelick's own skill files also live in [ibelick/skills](https://github.com/ibelick/skills) (MIT).

## When to Use

- You want a registry of design-engineer skills, or a specific skill from that registry such as `baseline-ui`
- You want to connect an agent to the registry over MCP

## CLI

From the upstream README:

```bash
npx ui-skills start
npx ui-skills categories
npx ui-skills list --category motion
npx ui-skills get baseline-ui
```

## MCP

Connect agents to the registry at:

```
https://www.ui-skills.com/mcp
```

Tools, from the same README: `list_skills`, `get_skill`.

## Playbook

Distilled UI lessons: [ui-skills.com/playbook](https://www.ui-skills.com/playbook)

## Related skills

- [emil-skills](../emil-skills/SKILL.md)
- [impeccable](../impeccable/SKILL.md)
- [taste-skill](../taste-skill/SKILL.md)
- [interface-design](../interface-design/SKILL.md)
- [gemini-frontend-design](../gemini-frontend-design/SKILL.md)
- [a11y-debugging](../../frontend/a11y-debugging/SKILL.md)
- [extract-taste](../extract-taste/SKILL.md), [create-design-md](../create-design-md/SKILL.md), and [ui-skills-root](../ui-skills-root/SKILL.md) from the ibelick/skills pack
- [design-md](../design-md/SKILL.md) and [extract-design-md](../extract-design-md/SKILL.md)

## Credit

Created by Julien Thibeaut (@Ibelick). Included from a design-skills tier list curated by Chain (@achxvi): https://x.com/achxvi/status/2129274613687320960. Abe also sent [extract-taste](https://x.com/Ibelick/status/2128766346716500384) and the [ibelick/skills pack](https://x.com/Ibelick/status/2128777911800889840).
