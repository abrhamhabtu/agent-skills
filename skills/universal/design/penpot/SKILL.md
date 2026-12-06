---
name: universal-penpot
description: Pointer to Penpot, the open-source design platform, and its official MCP server. Use when you need a Figma-like design tool or to connect an agent to Penpot, rather than vendoring the application.
triggers:
  - penpot
  - penpot MCP
agent: universal
---

# Penpot (platform guide)

This is an original wrapper, not a copy of the upstream application. [penpot/penpot](https://github.com/penpot/penpot) is a full design and prototype platform licensed under MPL-2.0. It is hundreds of megabytes of application code, not an agent skill, so it is not vendored here.

Created by Penpot. Product: [penpot.app](https://penpot.app). Hosted app: [design.penpot.app](https://design.penpot.app).

## When to Use

- You want an open-source design tool for UI, design systems, tokens, and prototypes
- You want an agent to work with Penpot files through the official MCP server

## Use Penpot

From the upstream README, you can use the hosted app or self-host:

- Hosted: [design.penpot.app](https://design.penpot.app)
- Self-host (Docker, Kubernetes, and other options): [penpot.app/self-host](https://penpot.app/self-host)

## Official MCP

Penpot ships an official MCP server in the repo's `mcp/` directory. For design-only work, the upstream MCP README points at the centrally hosted remote MCP and the [help center MCP instructions](https://help.penpot.app/mcp/).

To run a local MCP that matches the latest Penpot release (for example the hosted app), the same README says:

```shell
npx -y @penpot/mcp@latest
```

You still need to load the Penpot MCP plugin in Penpot and connect your MCP client. Follow the official [mcp/README.md](https://github.com/penpot/penpot/blob/develop/mcp/README.md) and the help center rather than inventing further steps from this wrapper.

## Related skills

- [design-md](../design-md/SKILL.md)
- [interface-design](../interface-design/SKILL.md)
- [m3e-canvas](../m3e-canvas/SKILL.md)
- [ui-ux-pro-max](../ui-ux-pro-max/SKILL.md)

## Credit

Created by Penpot. Included from a UI/UX repo list shared by 0xMarioNawfal (@RoundtableSpace): [https://x.com/RoundtableSpace/status/2129240630446772710](https://x.com/RoundtableSpace/status/2129240630446772710)
