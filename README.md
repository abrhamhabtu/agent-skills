# Agent Skills

Personal, syncable AI agent skills library. Works with Claude Code, Cursor, Hermes, OpenCode, and any AI agent that reads markdown instructions.

## What This Is

A curated collection of reusable skills (procedural knowledge) for AI coding agents. Each skill is a markdown file with:
- Trigger conditions (when to use)
- Step-by-step instructions
- Code examples
- Pitfalls to avoid

## Quick Start

```bash
# Clone on any machine
git clone https://github.com/openclaw/agent-skills.git ~/agent-skills

# Install skills for your agent
~/agent-skills/scripts/install.sh hermes    # For Hermes
~/agent-skills/scripts/install.sh claude    # For Claude Code
~/agent-skills/scripts/install.sh cursor    # For Cursor
~/agent-skills/scripts/install.sh opencode  # For OpenCode

# Or install all
~/agent-skills/scripts/install.sh all
```

## Repo Structure

```
agent-skills/
├── skills/
│   ├── universal/          # Works with ANY agent
│   │   ├── frontend/
│   │   │   ├── frontend-design/
│   │   │   ├── modern-web-guidance/
│   │   │   ├── a11y-debugging/
│   │   │   ├── fixing-accessibility/
│   │   │   └── ...
│   │   ├── design/
│   │   │   ├── design-md/
│   │   │   ├── gemini-frontend-design/
│   │   │   ├── extract-design-md/
│   │   │   ├── enhance-prompt/
│   │   │   ├── ai-image-video-prompting/
│   │   │   ├── impeccable/
│   │   │   ├── taste-skill/
│   │   │   ├── ui-ux-pro-max/
│   │   │   ├── emil-skills/
│   │   │   ├── stitch-skills/
│   │   │   ├── ui-skills/
│   │   │   ├── interface-design/
│   │   │   ├── scrolltide-ai-studio/
│   │   │   ├── hallmark/
│   │   │   ├── unslop/
│   │   │   ├── awesome-design-md/
│   │   │   ├── huashu-design/
│   │   │   ├── penpot/
│   │   │   ├── tweakcn/
│   │   │   ├── m3e-canvas/
│   │   │   ├── extract-taste/
│   │   │   ├── baseline-ui/
│   │   │   ├── improve-ui/
│   │   │   ├── create-design-md/
│   │   │   ├── create-canvas/
│   │   │   ├── component-canvas/
│   │   │   ├── device-frames/
│   │   │   ├── filming-software/
│   │   │   ├── photographing-software/
│   │   │   ├── session-reels/
│   │   │   ├── ui-skills-root/
│   │   │   ├── fixing-motion-performance/
│   │   │   └── ...
│   │   ├── backend/
│   │   │   ├── api-design/
│   │   │   ├── supabase-patterns/
│   │   │   └── ...
│   │   ├── devops/
│   │   │   ├── docker-workflows/
│   │   │   ├── cloudflare-workers/
│   │   │   └── ...
│   │   ├── ai-agents/
│   │   │   ├── agent-orchestration/
│   │   │   ├── voice-agent-integration/
│   │   │   ├── agent-text-to-code-audit/
│   │   │   ├── mvp-finish-orchestrator/
│   │   │   ├── mattpocock-wayfinder/
│   │   │   └── ...
│   │   ├── productivity/
│   │   │   ├── git-workflows/
│   │   │   ├── obsidian-workflows/
│   │   │   └── ...
│   │   ├── seo-aeo/
│   │   │   ├── seo-skills/
│   │   │   ├── core-web-vitals/
│   │   │   ├── marketing-reel-to-plan/
│   │   │   ├── local-seo-launch-playbook/
│   │   │   ├── borrowed-authority-seo/
│   │   │   ├── aeo-site-implementation/
│   │   │   ├── fixing-metadata/
│   │   │   └── seo-anti-ban-publishing-gate/
│   │   ├── security/
│   │   │   ├── security-hardening/
│   │   │   └── pqc-audit/
│   │   └── trading/
│   │       └── awesome-claude-trading/
│   │
│   ├── claude-code/        # Claude Code specific
│   │   └── frontend/
│   │       └── claude-frontend-design/
│   ├── cursor/             # Cursor specific
│   │   └── frontend/
│   │       └── cursor-frontend-design/
│   ├── hermes/             # Hermes specific
│   │   └── ai-agents/
│   │       └── hermes-voice-bridge/
│   └── opencode/           # OpenCode specific
│       └── frontend/
│           └── opencode-frontend-design/
│
├── AGENTS.md               # Universal agent entrypoint
├── CLAUDE.md               # Claude Code entrypoint (symlink)
├── .cursorrules            # Cursor entrypoint
├── skills.sh.json          # Registry config
├── scripts/
│   ├── install.sh          # Per-agent installer
│   └── sync.sh             # Cross-machine sync
└── README.md               # This file
```

## Skill Format

Each skill lives in its own folder:

```
skill-name/
├── SKILL.md        # Full procedural knowledge
├── AGENTS.md       # Quick reference
└── metadata.json   # Indexing data
```

### SKILL.md Structure

```markdown
---
name: skill-name
description: What this skill does
triggers:
  - keyword1
  - keyword2
agent: universal  # or claude-code, cursor, hermes, opencode
---

# Skill Title

## When to Use

Conditions that trigger this skill.

## Steps

1. **Step one**
   - Sub-step
   - Sub-step

2. **Step two**
   ```code
   // Example
   ```

## Pitfalls

- Don't do X
- Don't do Y
```

## Current Skills

### Universal (Works with Any Agent)

| Skill | Category | Description |
|-------|----------|-------------|
| **api-design** | backend | REST/GraphQL API best practices |
| **supabase-patterns** | backend | Auth, RLS, edge functions |
| **docker-workflows** | devops | Containerization patterns |
| **cloudflare-workers** | devops | Edge compute, Durable Objects |
| **agent-orchestration** | ai-agents | Multi-agent workflows |
| **voice-agent-integration** | ai-agents | ElevenLabs, Twilio, WebRTC |
| **git-workflows** | productivity | Branching, commits, PRs |
| **obsidian-workflows** | productivity | Knowledge management |
| **security-hardening** | security | Auth, secrets, validation |
| **pqc-audit** | security | Inventory crypto, flag weak algorithms, and plan a post-quantum migration |
| **core-web-vitals** | seo-aeo | Trace a live site, fix LCP / INP / CLS, and re-test until lab metrics pass |
| **marketing-reel-to-plan** | seo-aeo | Turn a marketing or SEO reel into gated notes and a playbook update |
| **local-seo-launch-playbook** | seo-aeo | Phased local SEO and AEO checklist before, on, and after launch |
| **borrowed-authority-seo** | seo-aeo | Draft off-site borrowed-authority content for the owner to post |
| **aeo-site-implementation** | seo-aeo | On-site SEO and AEO (titles, schema, llms.txt) shipped as a pull request |
| **fixing-metadata** | seo-aeo | Audit and fix page titles, social previews, and share cards (Ibelick, vendored) |
| **CRITICAL: SEO Anti-Ban Publishing Gate** | seo-aeo | Pre-publish gate against Google spam penalties: velocity ramp, fact checks, AI slop and duplicate checks, recovery playbook. Inspired by [Ryan Darani's reel](https://www.instagram.com/reel/DhD03hGBFei/) |
| **UI/UX skills** | design / frontend | Listed in the [UI/UX Skills](#uiux-skills) section below, each in its own folder |
| **agent-text-to-code-audit** | ai-agents | Replace agent-facing prose with types, lints, and tests, then eval |
| **awesome-claude-trading** | trading | Educational quant trading course and toolkit by Venus (@RitOnchain). Source: [X post](https://x.com/ritonchain/status/2130323409792094548) |
| **mvp-finish-orchestrator** | ai-agents | Orchestrator prompt to drive an MVP to a production-ready finish, by Alex Hansen (@hvnsen). Source: [X post](https://x.com/hvnsen/status/2129759441969086741) |
| **mattpocock-wayfinder** | ai-agents | Plan a large effort as decision tickets (vendored from Matt Pocock, MIT). Named in [Alex Hansen's post](https://x.com/hvnsen/status/2129759441969086741) |
| **mattpocock-grill-with-docs** | ai-agents | Stress-test a plan against project docs (already in the repo, Matt Pocock). Also named in [Alex Hansen's post](https://x.com/hvnsen/status/2129759441969086741) |

### Agent-Specific

| Skill | Agent | Description |
|-------|-------|-------------|
| **claude-frontend-design** | Claude Code | Claude-specific design rules |
| **cursor-frontend-design** | Cursor | Cursor-specific design rules |
| **hermes-voice-bridge** | Hermes | ElevenLabs → Hermes bridge |
| **opencode-frontend-design** | OpenCode | OpenCode-specific design rules |

## UI/UX Skills

Design and frontend skills in this repo, each in its own folder. They were not merged into one skill. Existing folders were left in place so older links keep working. Several came from lists Abe sent, including [10 UI/UX GitHub repos](https://x.com/RoundtableSpace/status/2129240630446772710) by 0xMarioNawfal (@RoundtableSpace) and a [design skills tier list](https://x.com/achxvi/status/2129274613687320960) curated by Chain (@achxvi). Julien Thibeaut (@Ibelick) also shared [extract-taste](https://x.com/Ibelick/status/2128766346716500384) and the [ibelick/skills pack](https://x.com/Ibelick/status/2128777911800889840).

### Full design skills

- **[hallmark](skills/universal/design/hallmark/SKILL.md)** by Hassan El Mghari (@Nutlope). Anti-AI-slop skill for new sites and pages (vendored, MIT). Source: [X post](https://x.com/RoundtableSpace/status/2129240630446772710). Official install: `npx skills add nutlope/hallmark -g`.
- **[taste-skill](skills/universal/design/taste-skill/SKILL.md)** by Leon Lin (@Leonxlnx). Art direction plus a browser check (wrapper; upstream MIT, photo kit is large). Sources: [Roundtable list](https://x.com/RoundtableSpace/status/2129240630446772710), [Chain list](https://x.com/achxvi/status/2129274613687320960). Official install: `npx skills add https://github.com/Leonxlnx/taste-skill --skill "design-taste-frontend"`.
- **[extract-taste](skills/universal/design/extract-taste/SKILL.md)** by Julien Thibeaut (@Ibelick). Recreates a visual reference's design language on a canvas: typography, components, layouts, motion (vendored, MIT). Sources: [extract-taste post](https://x.com/Ibelick/status/2128766346716500384), [ibelick/skills post](https://x.com/Ibelick/status/2128777911800889840). Pack install: `npx skills add ibelick/skills`.
- **[ui-ux-pro-max](skills/universal/design/ui-ux-pro-max/SKILL.md)** by nextlevelbuilder. Searchable UI/UX design rules for web, mobile, and desktop (already in the repo, MIT). Sources: [Roundtable list](https://x.com/RoundtableSpace/status/2129240630446772710), [Chain list](https://x.com/achxvi/status/2129274613687320960).
- **[huashu-design](skills/universal/design/huashu-design/SKILL.md)** by 花叔 (Hua Shu, @alchaincyf). HTML-native prototypes, slides, motion, and critique (wrapper; upstream MIT, style assets are large). Source: [X post](https://x.com/RoundtableSpace/status/2129240630446772710). Official install: `npx skills add alchaincyf/huashu-design`.
- **[gemini-frontend-design](skills/universal/design/gemini-frontend-design/SKILL.md)**. Polished, point-of-view web UI (vendored from Google Gemini demolab, Apache-2.0). Source: [Synapse366 post](https://x.com/Synapse366/status/2128794614400159747).
- **[interface-design](skills/universal/design/interface-design/SKILL.md)** by Damola Akinleye (@Dammyjay93). Product UI with a saved system file (vendored, MIT). Source: [Chain list](https://x.com/achxvi/status/2129274613687320960).
- **[emil-skills](skills/universal/design/emil-skills/SKILL.md)** by Emil Kowalski (@emilkowalski). Animation and UI review pack (vendored, MIT). Source: [Chain list](https://x.com/achxvi/status/2129274613687320960). Official install: `npx skills@latest add emilkowalski/skills`.
- **[scrolltide-ai-studio](skills/universal/design/scrolltide-ai-studio/SKILL.md)** by Scrolltide / Aman Singh (@amananimates). Scroll-driven sites (wrapper). Source: [X post](https://x.com/amananimates/status/2129276823523754302).
- **[frontend-design](skills/universal/frontend/frontend-design/SKILL.md)**. First-party production-grade frontend guidelines for any agent.
- **[frontend-ui-engineering](skills/universal/frontend/frontend-ui-engineering/SKILL.md)**. First-party production-quality UI engineering skill.
- **[Anthropic frontend-design](skills/universal/ai-agents/anthropics-skills/skills/frontend-design/SKILL.md)** by Anthropic. Official skill for skipping the templated look (already in the Anthropic pack; skill folder LICENSE.txt is Apache-2.0). Source: [Chain list](https://x.com/achxvi/status/2129274613687320960).

### Review and audit

- **[impeccable](skills/universal/design/impeccable/SKILL.md)** by Paul Bakaus (@pbakaus). Polish, critique, and audit commands (vendored, Apache-2.0). Sources: [Roundtable list](https://x.com/RoundtableSpace/status/2129240630446772710), [Chain list](https://x.com/achxvi/status/2129274613687320960). Official install: `npx impeccable install`.
- **[unslop](skills/universal/design/unslop/SKILL.md)** by Damir Sokolovsky (@heydamir). Turns vibecoded, AI-looking UI into a designed interface (vendored, CC BY 4.0). Source: [X post](https://x.com/RoundtableSpace/status/2129240630446772710). Official install: `claude plugin install unslop --marketplace heydamir/unslop`.
- **[a11y-debugging](skills/universal/frontend/a11y-debugging/SKILL.md)**. Audit accessibility with Chrome DevTools MCP (vendored). Source: [Synapse366 post](https://x.com/Synapse366/status/2128794614400159747).
- **[baseline-ui](skills/universal/design/baseline-ui/SKILL.md)** by Julien Thibeaut (@Ibelick). Fast cleanup of spacing, hierarchy, typography, and layout (vendored, MIT). Sources: [extract-taste post](https://x.com/Ibelick/status/2128766346716500384), [ibelick/skills post](https://x.com/Ibelick/status/2128777911800889840).
- **[improve-ui](skills/universal/design/improve-ui/SKILL.md)** by Julien Thibeaut (@Ibelick). Audit a product surface and write plans for verified UI issues (vendored, MIT). Sources: [extract-taste post](https://x.com/Ibelick/status/2128766346716500384), [ibelick/skills post](https://x.com/Ibelick/status/2128777911800889840).
- **[fixing-accessibility](skills/universal/frontend/fixing-accessibility/SKILL.md)** by Julien Thibeaut (@Ibelick). Audit and fix accessibility issues in interfaces (vendored, MIT). Sources: [extract-taste post](https://x.com/Ibelick/status/2128766346716500384), [ibelick/skills post](https://x.com/Ibelick/status/2128777911800889840).
- **[fixing-motion-performance](skills/universal/design/fixing-motion-performance/SKILL.md)** by Julien Thibeaut (@Ibelick). Diagnose and fix animation jank (vendored, MIT). Sources: [extract-taste post](https://x.com/Ibelick/status/2128766346716500384), [ibelick/skills post](https://x.com/Ibelick/status/2128777911800889840).
- **[fixing-metadata](skills/universal/seo-aeo/fixing-metadata/SKILL.md)** by Julien Thibeaut (@Ibelick). Fix page metadata, search previews, and social share cards (vendored, MIT; lives under seo-aeo). Sources: [extract-taste post](https://x.com/Ibelick/status/2128766346716500384), [ibelick/skills post](https://x.com/Ibelick/status/2128777911800889840).

### DESIGN.md and design systems

- **[design-md](skills/universal/design/design-md/SKILL.md)**. Write and lint a DESIGN.md visual-identity file. Source: [Synapse366 post](https://x.com/Synapse366/status/2128794614400159747).
- **[extract-design-md](skills/universal/design/extract-design-md/SKILL.md)**. Extract a DESIGN.md from source or a live URL (Stitch, Apache-2.0). Source: [Synapse366 post](https://x.com/Synapse366/status/2128794614400159747).
- **[create-design-md](skills/universal/design/create-design-md/SKILL.md)** by Julien Thibeaut (@Ibelick). Document an existing product's design tokens in DESIGN.md (vendored, MIT). Sources: [extract-taste post](https://x.com/Ibelick/status/2128766346716500384), [ibelick/skills post](https://x.com/Ibelick/status/2128777911800889840).
- **[enhance-prompt](skills/universal/design/enhance-prompt/SKILL.md)**. Turn a vague UI idea into a structured Stitch-oriented prompt (Apache-2.0). Source: [Synapse366 post](https://x.com/Synapse366/status/2128794614400159747).
- **[awesome-design-md](skills/universal/design/awesome-design-md/SKILL.md)** by VoltAgent. Collection of brand DESIGN.md files (wrapper; upstream MIT). Source: [X post](https://x.com/RoundtableSpace/status/2129240630446772710). Copy one DESIGN.md from the [collection](https://github.com/VoltAgent/awesome-design-md) into a project.
- **[stitch-skills](skills/universal/design/stitch-skills/SKILL.md)** from Google Labs / Stitch (@stitchbygoogle). Pack guide for the Stitch MCP skills. Source: [Chain list](https://x.com/achxvi/status/2129274613687320960). Official install: `npx skills add google-labs-code/stitch-skills --skill '*'`.

### Inspiration, collections, and tools

- **[ui-skills](skills/universal/design/ui-skills/SKILL.md)** by Julien Thibeaut (@Ibelick). Registry of design-engineer skills (wrapper). Sources: [Chain list](https://x.com/achxvi/status/2129274613687320960), [extract-taste post](https://x.com/Ibelick/status/2128766346716500384), [ibelick/skills post](https://x.com/Ibelick/status/2128777911800889840). CLI: `npx ui-skills start`.
- **[ui-skills-root](skills/universal/design/ui-skills-root/SKILL.md)** by Julien Thibeaut (@Ibelick). Pick the smallest useful set of UI Skills for a task (vendored, MIT). Sources: [extract-taste post](https://x.com/Ibelick/status/2128766346716500384), [ibelick/skills post](https://x.com/Ibelick/status/2128777911800889840).
- **[create-canvas](skills/universal/design/create-canvas/SKILL.md)** by Julien Thibeaut (@Ibelick). Build a freeform canvas to explore and compare ideas (vendored, MIT). Sources: [extract-taste post](https://x.com/Ibelick/status/2128766346716500384), [ibelick/skills post](https://x.com/Ibelick/status/2128777911800889840).
- **[component-canvas](skills/universal/design/component-canvas/SKILL.md)** by Julien Thibeaut (@Ibelick). Explore live UI components and variants on a pan-and-zoom canvas (vendored, MIT). Sources: [extract-taste post](https://x.com/Ibelick/status/2128766346716500384), [ibelick/skills post](https://x.com/Ibelick/status/2128777911800889840).
- **[device-frames](skills/universal/design/device-frames/SKILL.md)** by Julien Thibeaut (@Ibelick). Frame screenshots, videos, and live mockups in device hardware (vendored, MIT). Sources: [extract-taste post](https://x.com/Ibelick/status/2128766346716500384), [ibelick/skills post](https://x.com/Ibelick/status/2128777911800889840).
- **[filming-software](skills/universal/design/filming-software/SKILL.md)** by Julien Thibeaut (@Ibelick). Make product films of software with camera moves and frame-by-frame rendering (vendored, MIT). Sources: [extract-taste post](https://x.com/Ibelick/status/2128766346716500384), [ibelick/skills post](https://x.com/Ibelick/status/2128777911800889840).
- **[photographing-software](skills/universal/design/photographing-software/SKILL.md)** by Julien Thibeaut (@Ibelick). Make photographic images of software on realistic device screens (vendored, MIT). Sources: [extract-taste post](https://x.com/Ibelick/status/2128766346716500384), [ibelick/skills post](https://x.com/Ibelick/status/2128777911800889840).
- **[session-reels](skills/universal/design/session-reels/SKILL.md)** by Julien Thibeaut (@Ibelick). Turn past coding-agent sessions into a swipeable feed of short reels (vendored, MIT). Sources: [extract-taste post](https://x.com/Ibelick/status/2128766346716500384), [ibelick/skills post](https://x.com/Ibelick/status/2128777911800889840).
- **[tweakcn](skills/universal/design/tweakcn/SKILL.md)** by Sahaj Jain (@jnsahaj). Visual theme editor for Tailwind and shadcn/ui (wrapper; upstream Apache-2.0). Source: [X post](https://x.com/RoundtableSpace/status/2129240630446772710). Use [tweakcn.com](https://tweakcn.com).
- **[m3e-canvas](skills/universal/design/m3e-canvas/SKILL.md)** by inori (@lnkiai). Browser sketchpad for Material 3 Expressive screens, with prompt export and MCP (wrapper; upstream MIT). Source: [X post](https://x.com/RoundtableSpace/status/2129240630446772710). App: [lnkiai.github.io/m3e-canvas](https://lnkiai.github.io/m3e-canvas/). MCP: `npx -y m3e-canvas@latest setup`.
- **[penpot](skills/universal/design/penpot/SKILL.md)** by Penpot. Open-source design platform (wrapper; upstream MPL-2.0). Source: [X post](https://x.com/RoundtableSpace/status/2129240630446772710). Hosted app: [design.penpot.app](https://design.penpot.app). MCP: [help.penpot.app/mcp](https://help.penpot.app/mcp/).
- **[ai-image-video-prompting](skills/universal/design/ai-image-video-prompting/SKILL.md)**. Directed prompts for Nano Banana / Gemini image models and Veo. Source: [Synapse366 post](https://x.com/Synapse366/status/2128794614400159747).
- **[modern-web-guidance](skills/universal/frontend/modern-web-guidance/SKILL.md)**. Retrieve Chrome modern web best practices before writing UI code. Source: [Synapse366 post](https://x.com/Synapse366/status/2128794614400159747).

### Agent-specific frontend design

- **[claude-frontend-design](skills/claude-code/frontend/claude-frontend-design/SKILL.md)** for Claude Code.
- **[cursor-frontend-design](skills/cursor/frontend/cursor-frontend-design/SKILL.md)** for Cursor.
- **[opencode-frontend-design](skills/opencode/frontend/opencode-frontend-design/SKILL.md)** for OpenCode.

### Design skills tier list (curated by Chain)

These eight skills were listed by Chain (@achxvi) in [this post](https://x.com/achxvi/status/2129274613687320960) as skills that help agents avoid shipping the same AI-looking page. One-line blurbs below match the attached tier-list graphic. Impeccable, UI UX Pro Max, and Taste Skill also appear in 0xMarioNawfal's [UI/UX repo list](https://x.com/RoundtableSpace/status/2129240630446772710).

**S tier**

1. **Impeccable** by Paul Bakaus (@pbakaus), "polish, critique and audit commands." Vendored (Apache-2.0) at [impeccable](skills/universal/design/impeccable/SKILL.md). Official installer: `npx impeccable install`.
2. **Taste Skill** by Leon Lin (@Leonxlnx), "art direction plus a browser check." Wrapper (upstream is MIT, but the photo kit is large) at [taste-skill](skills/universal/design/taste-skill/SKILL.md). Official install: `npx skills add https://github.com/Leonxlnx/taste-skill --skill "design-taste-frontend"`.

**A tier**

3. **UI UX Pro Max**, "design rules for any platform." Already in the repo (MIT) at [ui-ux-pro-max](skills/universal/design/ui-ux-pro-max/SKILL.md).
4. **frontend-design** by Anthropic (@AnthropicAI), "official, skips the templated look." Already vendored with Anthropic's skills pack (skill folder LICENSE.txt is Apache-2.0) at [frontend-design](skills/universal/ai-agents/anthropics-skills/skills/frontend-design/SKILL.md).
5. **Emil's Skills** by Emil Kowalski (@emilkowalski), "animation and UI reviews." Vendored pack (MIT) at [emil-skills](skills/universal/design/emil-skills/SKILL.md). Official install: `npx skills@latest add emilkowalski/skills`.

**B tier**

6. **Stitch Skills** from Google Labs / Stitch (@stitchbygoogle), "skills for the Stitch MCP server." [extract-design-md](skills/universal/design/extract-design-md/SKILL.md) and [enhance-prompt](skills/universal/design/enhance-prompt/SKILL.md) were already vendored (Apache-2.0). Pack wrapper for the rest: [stitch-skills](skills/universal/design/stitch-skills/SKILL.md). Official install: `npx skills add google-labs-code/stitch-skills --skill '*'`.
7. **UI Skills** by Julien Thibeaut (@Ibelick), "a registry of design engineer skills." Wrapper (the upstream repo is a registry site) at [ui-skills](skills/universal/design/ui-skills/SKILL.md). CLI: `npx ui-skills start`.
8. **Interface Design** by Damola Akinleye (@Dammyjay93), "consistent UI with memory." Vendored (MIT) at [interface-design](skills/universal/design/interface-design/SKILL.md). Official install: `npx skills add https://github.com/dammyjay93/interface-design --skill interface-design`.


## SEO and AEO Skills

SEO, AEO, and site performance skills, each in its own folder under `skills/universal/seo-aeo/`.

### Critical gate: run before launch or publishing

- **[CRITICAL: SEO Anti-Ban Publishing Gate](skills/universal/seo-aeo/seo-anti-ban-publishing-gate/SKILL.md)**. Hard gate to run before launching a website, publishing AI-assisted blog posts, or scaling programmatic SEO pages. Covers hard-stop triggers, a publishing velocity ramp by domain age, a 5-layer audit (facts and citations, velocity and indexation, AI slop and information gain, programmatic SEO and launch architecture, Search Console tripwires and recovery), a 0-100 scorecard, and a zero-dependency audit script. Inspired by Ryan Darani (@ryandoesaiseo). Source: [Instagram reel](https://www.instagram.com/reel/DhD03hGBFei/). Backup: [BACKUP.md](skills/universal/seo-aeo/seo-anti-ban-publishing-gate/BACKUP.md).

### Launch, on-site, and performance

- [local-seo-launch-playbook](skills/universal/seo-aeo/local-seo-launch-playbook/SKILL.md): phased local SEO and AEO checklist before, on, and after launch.
- [aeo-site-implementation](skills/universal/seo-aeo/aeo-site-implementation/SKILL.md): on-site SEO and AEO shipped as a pull request.
- [core-web-vitals](skills/universal/seo-aeo/core-web-vitals/SKILL.md): LCP, INP, and CLS fixes.
- [borrowed-authority-seo](skills/universal/seo-aeo/borrowed-authority-seo/SKILL.md): off-site borrowed-authority content drafts.
- [marketing-reel-to-plan](skills/universal/seo-aeo/marketing-reel-to-plan/SKILL.md): turn a marketing or SEO reel into playbook notes.
- [fixing-metadata](skills/universal/seo-aeo/fixing-metadata/SKILL.md): page titles, social previews, and share cards (Ibelick, vendored).
- [seo-skills](skills/universal/seo-aeo/seo-skills/SKILL.md): SEO and copywriting skill pack.

## Trading Skills

Trading and quant skills, each in its own folder under `skills/universal/trading/`. Educational only. Not financial advice. Paper-trade first.

### Courses and research toolkits

- **[awesome-claude-trading](skills/universal/trading/awesome-claude-trading/SKILL.md)** by Venus (@RitOnchain). Free course and toolkit for systematic and quantitative trading with Claude: learning map, strategy library, runnable backtests, Claude commands, and paper-trading guardrails. Vendored backup (code MIT, written content CC BY 4.0) pinned at commit `faf7e8bfe4d1cec093550bc19213cd0adef1e038`. Source: [X post](https://x.com/ritonchain/status/2130323409792094548).

## Sync Strategy (3 Computers)

### Setup on Each Machine

```bash
# 1. Clone repo
git clone https://github.com/openclaw/agent-skills.git ~/agent-skills

# 2. Install for your agents
~/agent-skills/scripts/install.sh all

# 3. Set up auto-sync (optional)
crontab -e
# Add: 0 * * * * ~/agent-skills/scripts/sync.sh auto
```

### Update Flow

```bash
# Edit skills on any machine
cd ~/agent-skills
vim skills/universal/backend/new-skill/SKILL.md

# Commit and push
git add .
git commit -m "Add new-skill skill"
git push

# On other machines, pull updates
cd ~/agent-skills
git pull
~/agent-skills/scripts/install.sh all
```

### Machine-Specific Overrides

Put local-only skills in:
- `~/.local/skills/` (universal)
- `~/.claude/skills/` (Claude Code)
- `~/.cursor/skills/` (Cursor)
- `~/.hermes/local-skills/` (Hermes)

These won't be synced but will be loaded by the agent.

## Adding a New Skill

1. Create folder: `skills/<agent>/<category>/<skill-name>/`
2. Write `SKILL.md` with YAML frontmatter
3. Add `AGENTS.md` for quick reference
4. Add `metadata.json`
5. Test locally
6. Commit and push

## ElevenLabs Voice Integration

Based on the [ElevenLabs X post](https://x.com/elevenlabsdevs/status/2062561944385519801), this repo includes skills for:

- **voice-agent-integration** (universal): General voice agent patterns
- **hermes-voice-bridge** (hermes-specific): Bridge ElevenLabs to Hermes

See those skills for implementation details.

## License

MIT
