---
name: universal-huashu-design
description: Pointer to Huashu Design by Hua Shu (花叔). Use when you need the official HTML-native design skill for prototypes, store screenshots, slides, animation, or infographics, and should install it from upstream rather than a partial copy.
triggers:
  - huashu
  - huashu-design
  - 花叔
agent: universal
---

# Huashu Design (install guide)

This is an original wrapper, not a copy of the upstream skill. [alchaincyf/huashu-design](https://github.com/alchaincyf/huashu-design) is MIT-licensed, but the repo is large (about 47 MB of style specimens and other assets under `assets/`). The official README says the skill depends on `references/`, `assets/`, `scripts/`, and `demos/` (430+ files). A copy of `SKILL.md` alone would be incomplete, so install the official skill when you need it.

Created by 花叔 (Hua Shu, @alchaincyf). Site: [huasheng.ai/skills/huashu-design](https://www.huasheng.ai/skills/huashu-design/). The skill name is `huashu-design`.

## When to Use

- Web or app prototypes, App Store screenshots, slides, motion, infographics, or expert design critique in an HTML-native workflow
- You want the official style library and scripts, not a stripped copy

## Install

From the upstream English README:

```bash
npx skills add alchaincyf/huashu-design
```

The same README says to verify after install: this skill is more than a single SKILL.md. Check the install path (for example `~/.claude/skills/huashu-design/`). If you only see SKILL.md and none of the subdirectories, the `skills` CLI may be too old (the README says 1.5.15 and earlier had a bug that synced only the single file, fixed in 1.5.19). Upgrade and reinstall:

```bash
npm i -g skills@latest
npx skills@latest add alchaincyf/huashu-design
```

If it is still wrong after upgrading, the documented fallback is a git clone into a skills directory:

```bash
git clone https://github.com/alchaincyf/huashu-design.git ~/.claude/skills/huashu-design
```

The README also documents a DeepSeek Harness plugin: `dsh plugin --profile desktop add github:alchaincyf/huashu-design`.

After install, follow the official `SKILL.md`. Do not invent steps from this wrapper.

## Related skills

- [hallmark](../hallmark/SKILL.md), [impeccable](../impeccable/SKILL.md), [taste-skill](../taste-skill/SKILL.md)
- [design-md](../design-md/SKILL.md)
- [ai-image-video-prompting](../ai-image-video-prompting/SKILL.md)

## Credit

Created by 花叔 (Hua Shu, @alchaincyf). Included from a UI/UX repo list shared by 0xMarioNawfal (@RoundtableSpace): [https://x.com/RoundtableSpace/status/2129240630446772710](https://x.com/RoundtableSpace/status/2129240630446772710)
