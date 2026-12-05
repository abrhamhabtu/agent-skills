---
name: universal-aeo-site-implementation
description: Implement on-site SEO and AI search readiness in a website repo: page titles, schema, llms.txt, sitemap, robots, an indexing switch, and FAQ structure. Use when a coding agent will ship this work in a pull request.
triggers:
  - AEO
  - llms.txt
  - JSON-LD
  - on-site SEO
  - FAQPage schema
  - indexing switch
  - sitemap robots
agent: universal
---

# AEO and SEO site implementation

On-site work a coding agent can ship in a pull request. Never merge, deploy, or change DNS without the owner's approval.

## Related skills

- [local-seo-launch-playbook](../local-seo-launch-playbook/SKILL.md) for the launch phases this work sits in
- [core-web-vitals](../core-web-vitals/SKILL.md) when auditing or improving homepage and landing-page load speed
- [borrowed-authority-seo](../borrowed-authority-seo/SKILL.md) for off-site pieces that should link to these pages
- [marketing-reel-to-plan](../marketing-reel-to-plan/SKILL.md) when the on-site work was prompted by a saved reel

## Optional audit tools

These tools are optional. Review any third-party repo before installing, run audits read-only first, and get the owner's OK before paid API keys. They can be used from Claude Code or from any coding agent that can run a CLI or an MCP server.

- GEO Optimizer (github.com/Auriti-Labs/geo-optimizer-skill): scores AI readability 0 to 100 and suggests fixes.
- Claude SEO (github.com/AgriciDaniel/claude-seo): `/seo audit <site>` crawls every page and ranks fixes.
- OpenSEO (github.com/every-app/open-seo): keyword volumes and rank tracking, pay per search.
- Search Console MCP (github.com/AminForou/mcp-gsc): after launch, reads real queries and positions to find page-two keywords.

## 1. Audit first

- List every route, its title, meta description, H1, canonical, and schema. Note placeholder or false content (fake phone, address, reviews, ratings, counts). Run the audit tools above if installed.
- Record findings in the PR description.

## 2. Titles and meta

- Every page title: `<Service> in <City> | <Brand>` (city + service + brand), under about 60 characters.
- One H1 per page that matches the target query; meta description under about 155 characters with the answer.
- Alt text on every image; fix broken links; check homepage load speed (use core-web-vitals for a live trace).

## 3. Answer-first content

- Each landing page opens with a one or two sentence direct answer to its query.
- Add an FAQ block of real questions (from search data, Reddit, customer calls) with short answers.

## 4. Structured data (JSON-LD)

- Organization or business type with only true fields. Omit address, phone, ratings, and reviews until real.
- FAQPage for FAQ blocks, Article for articles, BreadcrumbList for nested pages.
- Validate output in a test or snapshot.

## 5. Machine-readable files

- `/llms.txt`: plain summary of the business, services, area, and key URLs.
- `sitemap.xml` with all public routes; `robots.txt` that references it and allows AI crawlers (GPTBot, OAI-SearchBot, PerplexityBot, Google-Extended) unless the owner says otherwise.
- An env-driven indexing switch (for example `ALLOW_INDEXING`) that sets noindex until launch.

## 6. Internal linking

- Link related landing pages and articles; no near-duplicate city pages (doorway risk).

## 7. Deliver

- Work on a feature branch, run lint, typecheck, and build, open a PR with a checklist of changes and anything blocked on real business info. Stop there.

## Launch-day items (owner does or approves)

Turn indexing on, submit the sitemap in Google Search Console and Bing Webmaster Tools, verify the domain, set up Google Business Profile and ChatGPT Business Hub only with real contact details. After launch, use the Search Console MCP for weekly page-two reviews if that connector is available; otherwise use the Search Console UI. These steps are optional in the coding PR and must not be done without approval.
