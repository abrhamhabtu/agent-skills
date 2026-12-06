---
name: universal-stitch-skills
description: Pointer to the Google Stitch skills pack. Use when you need the rest of the Stitch MCP skills, or to find the extract-design-md and enhance-prompt copies already in this repo.
triggers:
  - stitch skills
  - stitch MCP
  - google stitch
  - stitch-build
  - stitch-design
agent: universal
---

# Stitch Skills (pack guide)

This is an original wrapper for the [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) pack (Apache-2.0), from Google Labs / Stitch (@stitchbygoogle). The pack is 16 skills in three plugins: `stitch-design`, `stitch-build`, and `stitch-utilities`. Most of them expect the Stitch MCP server at `https://stitch.googleapis.com/mcp` and a Stitch API key.

Two skills from this pack are already vendored in this repo:

- [extract-design-md](../extract-design-md/SKILL.md)
- [enhance-prompt](../enhance-prompt/SKILL.md)

Do not confuse those with [design-md](../design-md/SKILL.md). That first-party skill covers the DESIGN.md format and linter. It is not a copy of `stitch-utilities/design-md`, and it must not be overwritten.

## When to Use

- You are working with Google Stitch and need the official pack, not only the two skills already here
- You want a reminder of how to install the pack and configure the Stitch MCP server

## Install

From the upstream README, install all 16 skills (auto-detects installed agents):

```bash
npx skills add google-labs-code/stitch-skills --skill '*'
```

For a specific agent, globally:

```bash
npx skills add google-labs-code/stitch-skills --skill '*' -a <agent> -g
```

Plugin bundles (`stitch-design`, `stitch-build`, `stitch-utilities`) via:

```bash
npx plugins add google-labs-code/stitch-skills
```

The same README also describes asking your agent to install the pack, and native plugin commands for some tools. Read it before you pick a method.

## Stitch MCP

These skills require the Stitch MCP server. Create a Stitch API key at [stitch.withgoogle.com](https://stitch.withgoogle.com) (Settings, API Keys), or see the [Stitch MCP setup instructions](https://stitch.withgoogle.com/docs/mcp/setup/). Store keys in user config or environment variables. Never commit keys to git.

Example Cursor config (from the upstream README), using an environment variable:

```json
{
  "mcpServers": {
    "stitch": {
      "url": "https://stitch.googleapis.com/mcp",
      "headers": {
        "X-Goog-Api-Key": "${env:STITCH_API_KEY}"
      }
    }
  }
}
```

Place that in `~/.cursor/mcp.json` (global) or `.cursor/mcp.json` (project). Other agents have their own config paths in the upstream README.

## Official skills in the pack

Already in this repo:

- extract-design-md
- enhance-prompt

Not vendored here (install from upstream). `stitch-design`: code-to-design, extract-static-html, generate-design, manage-design-system, upload-to-stitch. `stitch-build`: react-components, react-native, react-vite-dashboard, remotion, shadcn-ui. `stitch-utilities`: design-md, site-md, stitch-loop, taste-design, plus the two already vendored.

## Related skills

- [design-md](../design-md/SKILL.md)
- [extract-design-md](../extract-design-md/SKILL.md)
- [enhance-prompt](../enhance-prompt/SKILL.md)
- [gemini-frontend-design](../gemini-frontend-design/SKILL.md)
- [taste-skill](../taste-skill/SKILL.md)

## Credit

The pack is from Google Labs / Stitch (@stitchbygoogle). Included from a design-skills tier list curated by Chain (@achxvi): https://x.com/achxvi/status/2129274613687320960
