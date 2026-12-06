---
name: universal-awesome-design-md
description: Pointer to VoltAgent's Awesome DESIGN.md collection of brand design systems. Use when you want to drop a public DESIGN.md into a project so an agent can generate matching UI, rather than copying the whole collection.
triggers:
  - awesome design md
  - awesome-design-md
  - brand DESIGN.md
agent: universal
---

# Awesome DESIGN.md (collection guide)

This is an original wrapper, not a copy of the upstream collection. [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) is an MIT-licensed curated set of DESIGN.md files analyzed from public brand sites. This repo does not vendor the collection.

Created by VoltAgent. Official site pointer in the upstream README: [getdesign.md](https://getdesign.md/design-md-pro).

## When to Use

- You want a ready-made DESIGN.md that captures a public brand's visible design language
- You are pairing a dropped-in DESIGN.md with the first-party [design-md](../design-md/SKILL.md) linter

## How to use it

From the upstream README:

1. Copy a site's `DESIGN.md` from the collection into your project root
2. Tell your AI agent to use it

The collection follows the Stitch DESIGN.md format with extended sections. Each site folder typically includes `DESIGN.md`, `preview.html`, and `preview-dark.html`. Browse the folders in the [upstream repo](https://github.com/VoltAgent/awesome-design-md).

Do not treat these files as a license to copy a brand's identity onto an unrelated product. The upstream LICENSE says the documents are extracted from publicly visible CSS and that VoltAgent does not claim ownership of any site's visual identity.

## Related skills

- [design-md](../design-md/SKILL.md) to lint and apply a DESIGN.md
- [extract-design-md](../extract-design-md/SKILL.md) to build one from a live site or repo you own
- [enhance-prompt](../enhance-prompt/SKILL.md)
- [stitch-skills](../stitch-skills/SKILL.md)

## Credit

The collection is from VoltAgent. Included from a UI/UX repo list shared by 0xMarioNawfal (@RoundtableSpace): [https://x.com/RoundtableSpace/status/2129240630446772710](https://x.com/RoundtableSpace/status/2129240630446772710)
