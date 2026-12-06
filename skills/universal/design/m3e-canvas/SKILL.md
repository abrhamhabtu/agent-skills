---
name: universal-m3e-canvas
description: Pointer to M3E Canvas, a browser sketchpad for Material 3 Expressive screens that exports coding-agent prompts and has an official MCP server.
triggers:
  - m3e canvas
  - m3e-canvas
  - material 3 expressive
agent: universal
---

# M3E Canvas (sketchpad guide)

This is an original wrapper, not a copy of the upstream app. [lnkiai/m3e-canvas](https://github.com/lnkiai/m3e-canvas) is an MIT-licensed browser sketchpad for Material 3 Expressive screens. It is a Next.js app (plus an MCP package), not a traditional skill folder, so it is not vendored here.

Created by inori (@lnkiai). Live app: [lnkiai.github.io/m3e-canvas](https://lnkiai.github.io/m3e-canvas/).

## When to Use

- Sketching phone or desktop app screens from Material 3 Expressive parts
- Handing a precise prompt, or an MCP link, to a coding agent to build the app

## Use the app

The official README says it runs entirely in the browser: no account, no server, nothing to install. Open [https://lnkiai.github.io/m3e-canvas/](https://lnkiai.github.io/m3e-canvas/).

Sketch parts onto screens, link them, preview the flow, then copy the prompt into your coding tool.

To run it locally:

```bash
npm install
npm run dev        # http://localhost:3000
npm run build      # static export to ./out
```

## Official MCP

From the upstream MCP README (`packages/mcp`). You need Node.js 20 or later:

```sh
npx -y m3e-canvas@latest setup
```

That finds Claude Code, Codex, Claude Desktop, Cursor, and VS Code, shows which settings would change, and registers the server with the ones you pick. Run it again to renew an older setting. To remove it:

```sh
npx -y m3e-canvas@latest remove
```

Both take tool names (`claude-code`, `codex`, `claude-desktop`, `cursor`, `vscode`) to leave the others alone, and `--yes` to be asked nothing.

Manual examples from the same README:

```sh
claude mcp add --scope user m3e-canvas -- npx -y m3e-canvas
codex mcp add m3e-canvas -- npx -y m3e-canvas
```

After setup, ask the agent to design screens in M3E Canvas. It should return a link you can open. To build the app, give the agent that link. Full tool list: [packages/mcp/README.md](https://github.com/lnkiai/m3e-canvas/blob/main/packages/mcp/README.md).

## Related skills

- [interface-design](../interface-design/SKILL.md)
- [penpot](../penpot/SKILL.md)
- [design-md](../design-md/SKILL.md)
- [gemini-frontend-design](../gemini-frontend-design/SKILL.md)

## Credit

Created by inori (@lnkiai). Included from a UI/UX repo list shared by 0xMarioNawfal (@RoundtableSpace): [https://x.com/RoundtableSpace/status/2129240630446772710](https://x.com/RoundtableSpace/status/2129240630446772710)
