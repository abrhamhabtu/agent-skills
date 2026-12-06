---
name: emil-skills
description: Index for Emil Kowalski's design and animation skill pack. Use when choosing or sequencing animation, UI review, layout-shift, gesture, prototype, or taste-capture work from this pack.
triggers:
  - emil skills
  - emilkowalski
  - review animations
  - animation craft
  - UI review
agent: universal
---

# Emil's Skills

Pack of design-engineering skills by Emil Kowalski (@emilkowalski), vendored from [emilkowalski/skills](https://github.com/emilkowalski/skills) under the MIT license. Use the individual skill folders under `skills/` for the actual procedures. This file is an index only.

Official install from the upstream README:

```bash
npx skills@latest add emilkowalski/skills
```

Claude Code plugin (namespaced, for example `/emil:animate`):

```
/plugin marketplace add emilkowalski/skills
/plugin install emil@emilkowalski
```

Skill pages: [aiforui.dev/skills](https://aiforui.dev/skills)

## When to Use

- You are adding or reviewing motion, gestures, or UI polish
- You need a router into this pack instead of guessing which file to open
- You want session corrections written back into a DESIGN.md

## Skills in this pack

Read the `SKILL.md` in the matching folder under `skills/`:

- **ask-emil**: router that points you at the right skill or sequence in this pack
- **emil-design-eng**: main design-engineering philosophy for UI polish and motion decisions
- **animate**: build a web animation from scratch, in the order the decisions matter
- **animate-expo**: the same bar for React Native and Expo
- **review-animations**: strict review of existing motion
- **improve-animations**: audit motion in a codebase and produce execution plans
- **find-animation-opportunities**: propose motion only where it helps, and reject the rest
- **remove-animations**: take out motion the interface does not need
- **choreograph**: coordinate several elements that move together
- **animation-performance**: fix animations that drop frames
- **animation-vocabulary**: turn a vague motion request into the right term
- **apple-design**: Apple interface and motion principles, translated for the web
- **gestures**: drag, swipe, and sheet interactions that track the finger
- **pick-ui-library**: pick a trusted library instead of hand-rolling a common primitive
- **prototype**: build several versions of a UI piece behind a switcher
- **mobile-native**: small web fixes that make a page feel native on a phone
- **break-ui**: try to break a UI with worst-case data
- **fix-layout-shift**: find and fix layout shifts at mobile and desktop widths
- **learn-taste**: turn this session's design corrections into rules in DESIGN.md
- **ask-sonner**: guide to Sonner, Emil's toast library
- **write-swift**: modern Swift writing guidance included in the upstream pack

## Related skills

- [design-md](../design-md/SKILL.md) when `learn-taste` writes rules into a DESIGN.md
- [impeccable](../impeccable/SKILL.md) for critique, audit, and polish commands
- [taste-skill](../taste-skill/SKILL.md) for marketing-site art direction with a browser check
- [interface-design](../interface-design/SKILL.md) for product UI systems with memory
- [gemini-frontend-design](../gemini-frontend-design/SKILL.md)
- [modern-web-guidance](../../frontend/modern-web-guidance/SKILL.md) and [a11y-debugging](../../frontend/a11y-debugging/SKILL.md)

## Credit

Created by Emil Kowalski (@emilkowalski). Included from a design-skills tier list curated by Chain (@achxvi): https://x.com/achxvi/status/2129274613687320960
