# Impeccable

Vendored from [pbakaus/impeccable](https://github.com/pbakaus/impeccable) (`plugin/skills/impeccable`). Created by Paul Bakaus (@pbakaus). Licensed under Apache-2.0 (see `LICENSE` and `NOTICE.md`). Follow `SKILL.md` as published. This copy is the skill tree only, not the full monorepo.

Official install (recommended, because it sets up the design hook where your tool supports one):

```bash
npx impeccable install
```

The installer detects your coding tools, asks whether to install for this project or globally, and offers the design hook. Accept the hook. Reload your tool afterward. `npx impeccable update` refreshes an existing install. For scripts, pass `--providers=claude,codex,cursor` and `--scope=project|global`.

Three tools need an extra hook step, from the upstream README: in Codex, open `/hooks` and approve the project hook (again after an update that changes it). In Grok Build, run `/hooks-trust` or launch with `--trust`. In Hermes Agent, run `hermes plugins enable impeccable-design-hook` once.

Slop detector (no LLM, no API key):

```bash
npx impeccable detect src/
npx impeccable detect https://example.com
npx impeccable detect --json .
npx impeccable detect --list-rules
```

**Telemetry.** The official README says install and update ask once at a terminal, with yes as the default. With telemetry on, the skill fetches visual directions from the impeccable.style catalog and records anonymously which directions were shown and which one you picked. Turning telemetry off skips the catalog fetch and the daily update check. Your project name, files, code, and `PRODUCT.md` are never sent. Disable telemetry with `npx impeccable telemetry off`, `DO_NOT_TRACK=1`, or `"telemetry": false` in `.impeccable/config.json`. Details: [impeccable.style/privacy](https://impeccable.style/privacy).

Included from a design-skills tier list curated by Chain (@achxvi): https://x.com/achxvi/status/2129274613687320960

Related: [design-md](../design-md/SKILL.md), [gemini-frontend-design](../gemini-frontend-design/SKILL.md), [taste-skill](../taste-skill/SKILL.md), [emil-skills](../emil-skills/SKILL.md), [interface-design](../interface-design/SKILL.md), [ui-ux-pro-max](../ui-ux-pro-max/SKILL.md).

Also listed in 0xMarioNawfal's UI/UX repo list (@RoundtableSpace): [https://x.com/RoundtableSpace/status/2129240630446772710](https://x.com/RoundtableSpace/status/2129240630446772710)
