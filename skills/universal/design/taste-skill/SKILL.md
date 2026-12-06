---
name: universal-taste-skill
description: Pointer to Taste Skill by Leon Lin. Use when you need art direction plus a real-browser check for professional company or marketing sites, and you should install the official skill rather than a partial copy.
triggers:
  - taste skill
  - tasteskill
  - design-taste-frontend
  - art direction browser check
agent: universal
---

# Taste Skill (install guide)

This is an original wrapper, not a copy of the upstream skill. Taste Skill is MIT-licensed, but the official package is large (about 37 MB, mostly bundled photographs and fallback renders). Those assets are required for the offline photo kit and the checker or finish gate, so this repo does not vendor a broken subset. Install the official skill when you need it.

Created by Leon Lin (@Leonxlnx). Source: [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill). Site: [tasteskill.dev](https://tasteskill.dev). The installed skill name is `design-taste-frontend`.

## When to Use

- Building or reviewing a company, product, shop, or marketing site that should not look generic or templated
- You want art direction plus a browser check and finish gate, as described by the official skill

## Install

From the upstream README:

```bash
npx skills add https://github.com/Leonxlnx/taste-skill --skill "design-taste-frontend"
```

That uses the [`npx skills`](https://github.com/vercel-labs/agent-skills) CLI.

The official README also says:

- The skill runs its scripts with Node 22+ and an installed Chrome, Edge, or Chromium (set `CHROME_PATH` if it is in a non-standard place)
- Optional: ffmpeg on the PATH, for WebP output and the phone crop of a hero photograph
- It installs nothing and needs no API keys
- Bundled Wikimedia Commons photographs work offline; fetching additional photographs or icons uses the network

Claude Code plugin (namespaced under `taste-skill:`):

```
/plugin marketplace add Leonxlnx/taste-skill
/plugin install taste-skill@taste-skill
```

`/plugin update` upgrades it later.

Codex plugin, from the same README:

```bash
codex plugin marketplace add Leonxlnx/taste-skill
codex plugin add taste-skill@taste-skill
```

After install, follow the official `SKILL.md`. Do not invent steps from this wrapper.

## Related skills

- [impeccable](../impeccable/SKILL.md) for polish, critique, and audit commands
- [design-md](../design-md/SKILL.md) and [gemini-frontend-design](../gemini-frontend-design/SKILL.md)
- [emil-skills](../emil-skills/SKILL.md) and [interface-design](../interface-design/SKILL.md)
- [ui-skills](../ui-skills/SKILL.md) for Ibelick's design-engineer registry

## Credit

Created by Leon Lin (@Leonxlnx). Included from a design-skills tier list curated by Chain (@achxvi): https://x.com/achxvi/status/2129274613687320960
