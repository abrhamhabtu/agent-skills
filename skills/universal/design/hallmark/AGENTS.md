# Hallmark

Vendored from [Nutlope/hallmark](https://github.com/Nutlope/hallmark) (`skills/hallmark`). Created by Hassan El Mghari (@Nutlope). Licensed under MIT (see `LICENSE`). Follow `SKILL.md` as published. The upstream marketing site, eval fixtures outside this skill folder, and repo-level docs were not copied.

Official install from the upstream README:

```
npx skills add nutlope/hallmark -g
```

`-g` installs for every project; leave it off to install into the current one. Needs Node 18 or later. Browser checks (`sloplint --render`, screenshots) also need `npm i -g puppeteer-core` and Chrome; without them the static checks still run. One harness only: add `--agent claude-code` (or `codex`, `opencode`, `cursor`, `github-copilot`).

Claude Code plugin:

```
/plugin marketplace add nutlope/hallmark
/plugin install hallmark@hallmark
```

Invoked as `/hallmark:hallmark`.

Source post: [https://x.com/RoundtableSpace/status/2129240630446772710](https://x.com/RoundtableSpace/status/2129240630446772710)

Related: [impeccable](../impeccable/SKILL.md), [taste-skill](../taste-skill/SKILL.md), [unslop](../unslop/SKILL.md), [ui-ux-pro-max](../ui-ux-pro-max/SKILL.md), [gemini-frontend-design](../gemini-frontend-design/SKILL.md).
