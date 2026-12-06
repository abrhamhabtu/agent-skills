---
name: universal-scrolltide-ai-studio
description: Install guide for Scrolltide AI Studio, a scroll-driven website skill (pinned scroll films, layered parallax, self-drawing paths). Use when you want the official skill from scrolltide/ai-studio-skill rather than a partial copy.
triggers:
  - AI Studio
  - scrolltide
  - scrolltide-ai-studio
  - scroll film
  - scrollytelling
  - scroll-driven website
agent: universal
---

# Scrolltide AI Studio (install guide)

This is an original wrapper, not a copy of the upstream skill. Abe thought it was called "AI Studio". The GitHub repo is [scrolltide/ai-studio-skill](https://github.com/scrolltide/ai-studio-skill), the Claude plugin is `ai-studio`, and the skill name is `scrolltide-ai-studio`. The display title is Scrolltide AI Studio.

The repo uses two licences. The skill instructions, house style, patterns, checks, scripts, and `library/INDEX.md` are MIT. The library builds (`library/*.md` other than `INDEX.md`) and the assets they download are copyright Scrolltide, all rights reserved: you may use them to make websites for yourself and your clients, but you may not redistribute them as templates, prompts, themes, kits, or as part of another library. Those terms are in the upstream [LICENSE](https://github.com/scrolltide/ai-studio-skill/blob/main/LICENSE) and at [scrolltide.co/terms](https://www.scrolltide.co/terms). This repo does not vendor the restricted library builds, and a copy without them would be incomplete, so install the official skill when you need it.

## When to Use

- Building a landing page, portfolio, storefront, or product page that should do something when the visitor scrolls (a pinned scroll film, layered parallax, a path that draws itself, a sideways reel)
- Writing a full-source prompt for Lovable, Bolt, v0, or Cursor from a Scrolltide build

## Install

From the upstream README.

Claude Code, as a plugin:

```
/plugin marketplace add scrolltide/ai-studio-skill
/plugin install ai-studio@scrolltide
```

If another Scrolltide skill is already installed, skip the first line: every Scrolltide skill shares one marketplace.

Claude Code, by hand: copy `skills/scrolltide-ai-studio` from the repo into `~/.claude/skills/` (every project) or `.claude/skills/` (one project).

Claude.ai and the desktop app: download [scrolltide-ai-studio.zip](https://github.com/scrolltide/ai-studio-skill/releases/latest/download/scrolltide-ai-studio.zip), then Customize, Skills, Upload a skill. Code execution needs to be on.

For the checkpoint screenshots, once per project:

```
npm i -D playwright && npx playwright install chromium
```

After install, follow the official `SKILL.md`. Do not invent steps from this wrapper.

## Related skills

- [impeccable](../impeccable/SKILL.md) for polish, critique, and audit
- [taste-skill](../taste-skill/SKILL.md) for marketing-site art direction with a browser check
- [emil-skills](../emil-skills/SKILL.md) for animation craft
- [gemini-frontend-design](../gemini-frontend-design/SKILL.md)
- [design-md](../design-md/SKILL.md)

## Credit

Created by Scrolltide. Open-sourced and shared by Aman Singh (@amananimates). Source post: [https://x.com/amananimates/status/2129276823523754302](https://x.com/amananimates/status/2129276823523754302). Repo: [scrolltide/ai-studio-skill](https://github.com/scrolltide/ai-studio-skill). Site: [scrolltide.co](https://www.scrolltide.co).
