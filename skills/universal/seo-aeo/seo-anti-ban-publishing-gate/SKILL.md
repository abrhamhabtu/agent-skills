---
name: universal-seo-anti-ban-publishing-gate
description: "CRITICAL GATE. Run before launching any website, publishing AI-assisted blog posts, or scaling programmatic SEO pages. Blocks publishing bursts on new domains, fabricated facts, AI slop, near-duplicate or doorway pages, and scaling while pages stay unindexed. Includes a publishing velocity ramp, a 5-layer anti-penalty audit, a 0-100 scorecard, a recovery playbook, and a zero-dependency audit script."
triggers:
  - website launch
  - publish blog posts
  - AI content
  - AI SEO
  - programmatic SEO
  - scaled content abuse
  - publishing velocity
  - Google penalty
  - deindexed
  - content audit
  - SEO anti-ban
agent: universal
---

# CRITICAL: SEO Anti-Ban Publishing Gate

> **CRITICAL GATE. STOP AND RUN THIS SKILL BEFORE:**
> - launching a new website or turning indexing on,
> - publishing any AI-assisted or AI-drafted blog post, article, or landing page,
> - generating or scaling programmatic SEO (pSEO) pages, city pages, or service-area pages,
> - bulk-importing, scheduling, or auto-publishing content,
> - increasing how many pages per week a site publishes.
>
> If any **Hard-Stop Fail Trigger** below is true, do not publish. Fix it first, then re-run the gate.

## Why this exists

Inspired by a reel from Ryan Darani ([@ryandoesaiseo](https://www.instagram.com/ryandoesaiseo/)): [Instagram reel](https://www.instagram.com/reel/DhD03hGBFei/). He let an AI assistant build his site, decide the SEO strategy, and write all the content. Early clicks and impressions made it look like it worked. Then, in his words, the site went "back to zero" overnight. His three reasons:

1. The AI said it had researched the articles, but it made information up.
2. It published 100 pages in the first 24 hours after the site went live.
3. The content was obvious AI slop ("In today's fast-paced world," "let's dive in.", "It's a game changer.").

Full backup of the reel: [BACKUP.md](BACKUP.md). Verified Google sources: [references/google-spam-policy-and-research.md](references/google-spam-policy-and-research.md).

**Core rule:** AI can draft, research, and structure. AI must not be the only reviewer of its own research, and it must never publish at volume without passing this gate and getting the owner's approval.

## What Google actually says (short version)

- AI content is not banned by itself. Using automation, including AI, to generate content mainly to manipulate rankings is spam. See [Google's AI content guidance](https://developers.google.com/search/docs/fundamentals/using-gen-ai-content).
- **Scaled content abuse**: many pages generated mainly to manipulate rankings, "no matter how it's created," including "generative AI tools... to generate many pages without adding value." See [Spam policies](https://developers.google.com/search/docs/essentials/spam-policies).
- Google says generative models "don't retrieve facts" and that it is "critical to manually factcheck and review all AI-generated content for accuracy" before publishing.
- Google has said publishing frequency alone does not make something spam ([reported here](https://www.seroundtable.com/google-publishing-frequency-spam-34744.html)). So the velocity limits below are **operating heuristics**, not Google rules. Their job is to force review, fact checks, and indexation checks between batches.

## Hard-Stop Fail Triggers

Any one of these is an automatic STOP. Do not publish, launch, or scale.

| # | Trigger | Why |
|---|---------|-----|
| H1 | More than 10 blog or article pages scheduled or published on Day 0 or Day 1 of a brand-new domain | Matches the reel's failure (100 pages in 24 hours); scaled burst with no review trail |
| H2 | Any statistic, quote, study, price, law, or citation that has not been checked against a real, reachable source | The reel's first failure: fabricated research |
| H3 | The AI claims it "researched" something but no source list or evidence is attached | Self-reported research is not verification |
| H4 | A page has 3 or more strong AI slop phrases, or slop density is 6 or more per 1,000 words | Obvious low-effort AI voice |
| H5 | Any two pages are 40% or more similar by 5-gram word shingles | Template or city/keyword swap pages, doorway pattern |
| H6 | 4 or more pages share an identical H2 skeleton | Structural uniformity of mass-produced content |
| H7 | A page has fewer than 150 substantive words and is meant to rank | Thin content |
| H8 | Search Console indexation ratio is under 60% while the plan is to publish more | Google is not indexing what already exists; adding more makes it worse |
| H9 | Search Console shows a manual action, or clicks and impressions fell to near zero site-wide | Stop publishing and diagnose first (Layer 5) |
| H10 | Fake author names, AI-generated author headshots, invented credentials, reviews, or business details | Google calls fabricated creator profiles a form of deception |
| H11 | Publishing, launching, or switching indexing on without the owner's explicit approval | Public and irreversible in effect |

## Publishing Velocity Ramp Schedule

"Indexation ratio" = indexed pages divided by pages submitted in the sitemap (or known indexable pages), from the Search Console Page indexing report. Thresholds are heuristics.

### Brand-new domain

| Stage | Max new articles or posts | Other pages | Gate to move on |
|-------|---------------------------|-------------|-----------------|
| Day 0 (launch) | 0 to 3 seed articles, only if fully reviewed | Core pages first: home, services, about, contact, reviews or proof, privacy, terms | Indexing on only after owner approval; verify Search Console and submit sitemap |
| Days 2 to 7 | 1 per day at most, 3 to 5 in the week | Fill gaps in service and trust pages | Core pages indexed; no manual action |
| Weeks 2 to 4 | 2 to 3 per week, max 2 per day | Add supporting pages as needed | At least 60% of submitted pages indexed, or clear technical reason why not |
| Months 2 to 3 | 3 to 5 per week, max 3 per day | Programmatic pages only in small test batches (see Layer 4) | At least 70% indexed; impressions trend stable or rising; no slop or duplicate flags |
| Month 4 and later | Up to 5 to 10 per week if every batch passes | Scale pSEO only after the test batch is indexed and gets impressions | Keep indexation ratio at or above 70%; review Search Console weekly |

### Growing domain (roughly 3 to 12 months, indexed, some organic traffic)

| Stage | Max new pages | Gate |
|-------|---------------|------|
| Normal cadence | 3 to 5 per week, max 5 per day | Indexation ratio at or above 70% |
| Scaling | Up to 10 to 15 per week | Last batch indexed, no quality warnings, owner approval |

### Aged or established domain (1 year or more, steady organic traffic)

| Stage | Max new pages | Gate |
|-------|---------------|------|
| Normal cadence | Up to 10 per day, 40 per week | Same quality gates on every page |
| Large programmatic launches | Release in batches, for example 10% to 20% of the set at a time | Each batch indexed and earning impressions before the next; prune pages that stay unindexed |

### Sitemap drip

- Add new URLs to the sitemap as they are published, not hundreds at once.
- Keep `lastmod` accurate. Google uses it only if it is consistently and verifiably accurate, and changing a date without a real change is a freshness trick Google warns against.
- Stagger publish dates to match real review dates. Never backdate or future-spread dates to fake a human cadence while the content is unreviewed.

## 5-Layer Anti-Penalty Audit System

### Layer 1: Fact, Research and Citation Verification Gate

Goal: zero fabricated data.

1. Extract every checkable claim from each draft: numbers, percentages, prices, dates, laws, quotes, study results, product specs, business facts.
2. For each claim, open a real source and confirm it says what the draft says. Record the source URL next to the claim in a claim log.
3. Prefer primary sources: official sites, government data, standards bodies, the business's own records, original measurements.
4. If a source cannot be found, remove the claim or rewrite it without the number. Never keep a claim because it "sounds right."
5. Require first-hand value on every article: a real job, photo, measurement, customer question, local detail, process, or opinion from someone who does the work. Ask the owner for it if missing.
6. Check metadata too: titles, meta descriptions, structured data, and alt text must be accurate.
7. Save the claim log with the draft so a reviewer can audit it.

Fail if: any claim is unverified, the AI's research cannot be traced to sources, or the page has no first-hand or original input.

### Layer 2: Publishing Velocity and Crawl / Indexation Gate

1. Determine domain age: new, growing, or established.
2. Count pages per publish date (frontmatter `date`, `publishedAt`, `pubDate`, or file dates) and compare with the ramp table.
3. Run the audit script (see below) to flag bursts.
4. After launch, check Search Console weekly:
   - Page indexing: indexed count vs "Crawled - currently not indexed" and "Discovered - currently not indexed."
   - Compute the indexation ratio.
5. Scale only when the previous batch is mostly indexed. If many pages are "Crawled - currently not indexed" with no technical cause, treat it as a quality signal: Google's John Mueller has said that when systems are "seriously worried about the quality of a website" they reduce how many pages they index ([reported here](https://www.seroundtable.com/google-crawled-not-indexed-quality-ai-content-41701.html)).
6. If the ratio is under 60%, freeze new publishing, improve or consolidate existing pages, and re-check.

### Layer 3: Anti-AI-Slop and Information Gain Gate

**Cliché banlist (rewrite any hit):**
"In today's fast-paced world", "in today's digital age", "let's dive in", "dive into", "deep dive", "it's a game changer", "delve", "tapestry", "unlock the secrets", "navigate the complexities", "it's important to note", "it's worth noting", "in conclusion", "as an AI language model", "revolutionize", "embark on", "a testament to", "nestled", "look no further", "it's not just X, it's Y", "elevate your", "seamless", "robust", "cutting-edge", "leverage", "comprehensive guide", "when it comes to", "furthermore", "moreover", "whether you're a".

**Structural diversity rules:**
- Do not use the same intro pattern, H2 sequence, or conclusion on every article.
- Vary length to fit the question. Do not pad to a word count; Google says it has no preferred word count.
- Avoid a formulaic FAQ block on every page unless it answers real questions.

**Information gain test (answer in one sentence per page):**
- What does this page add that the current top results do not? If the answer is "nothing", do not publish it.

**Human voice and E-E-A-T proof:**
- Real author byline linked to a real author or about page. No invented personas or AI headshots.
- Real photos, screenshots, or video from the business where relevant.
- Organization and author structured data that matches real facts.
- Say how content was made if AI helped and readers would care.
- Apply Google's Who, How, Why questions from [Creating helpful content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content).

**Read-aloud test:** read one random paragraph. If it is obvious a person who does this work did not write it, rewrite it.

### Layer 4: Programmatic SEO and Site Launch Architecture Gate

**Launch-day page budget (new domain):**
1. Core money and service pages.
2. Trust pages: about, contact, reviews or proof, privacy, terms.
3. 0 to 3 seed articles of high value.
4. No bulk blog import, no mass city pages on day one.

**Programmatic pages are allowed only when each page has unique value:**
- unique data per page (inventory, pricing, specs, availability, local facts),
- real local proof for location pages (address or service evidence, team, jobs, photos, reviews),
- a clear browsable hierarchy with hub pages and internal links,
- each page useful on its own.

**Doorway pattern (do not build):**
- pages that differ only by a swapped city or keyword,
- multiple domains or pages for regions that funnel users to one page,
- substantially similar pages built to catch query variations.

**Technical checks:**
- One canonical per page; no accidental duplicates from parameters, tags, or pagination.
- Thin or empty template pages set to noindex or not generated.
- Sitemap lists only canonical, indexable URLs.
- Test batch first: publish a small set (for example 10 to 20 programmatic pages), wait for indexing and impressions, then decide whether to scale.

### Layer 5: Post-Launch Search Console Tripwires and Recovery Playbook

**Tripwires (check weekly for the first 3 months, then biweekly):**

| Signal | Meaning | Action |
|--------|---------|--------|
| Impressions rise for days or weeks, then drop to near zero overnight | "Honeymoon then cliff" pattern from the reel | Stop publishing; check Manual actions and Security issues; compare date to Google updates |
| Manual actions report shows an issue | Human reviewer found a spam policy violation | Follow the listed fix, then reconsideration |
| Manual actions report is clean but traffic collapsed | Likely algorithmic (spam systems or core update) | Quality audit, prune and improve, wait for reprocessing |
| Growing "Crawled - currently not indexed" or "Discovered - currently not indexed" with no technical cause | Possible site-level quality concern | Freeze scaling; improve or consolidate weak pages |
| Indexation ratio under 60% | Too many pages not earning a place in the index | Freeze new pages |
| Many pages with impressions but average position very low and near-zero CTR | Weak relevance or quality | Review intent match and content value |

**Diagnosis steps:**
1. Search Console: Manual actions, Security issues, Page indexing, Performance (compare dates).
2. Check for technical causes: noindex, robots.txt blocks, canonical errors, server errors, recent migrations.
3. Check the [Search Status Dashboard ranking history](https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history) for updates around the drop date.
4. Decide: manual action, algorithmic demotion, technical issue, or normal fluctuation.

**Recovery steps:**
1. Stop all new publishing.
2. Inventory every page: keep and improve, consolidate, or remove (noindex, 404/410, or redirect to a genuinely relevant page).
3. Remove or rewrite fabricated claims; add sources and first-hand proof.
4. Rewrite or delete slop and near-duplicate pages. Merge city swap pages into fewer strong pages.
5. Add real author and business proof.
6. If there is a manual action: fix all affected pages, then Request Review. A good request explains the issue, the fixes, and the outcome, including examples of bad content removed and good content added. Reviews can take days or weeks.
7. If algorithmic: there is no reconsideration request. Improvement is reassessed as Google recrawls and its systems update, which can take time.
8. Resume publishing only on the slowest ramp tier, and only with owner approval.

No recovery is guaranteed. Do not promise rankings or timelines.

## Pre-Publish Audit Scorecard (0-100)

Score each batch before publishing. Start at 100 and subtract.

| Area | Points | Deduct |
|------|--------|--------|
| Facts and citations | 25 | -25 any fabricated or unverifiable claim left in; -5 per uncited numeric or study claim (max -15); -10 no claim log |
| Velocity and indexation | 20 | -20 exceeds hard-stop burst; -10 above ramp for the stage; -10 indexation ratio under 60%; -5 ratio 60% to 70% |
| Slop and originality | 20 | -10 per page with 3+ strong slop hits (max -20); -5 per page with any strong slop hit; -10 no information gain on any page |
| Duplication and templates | 15 | -15 any pair 40%+ similar; -5 any pair 25% to 40%; -5 identical H2 skeleton on 3+ pages |
| E-E-A-T and trust | 10 | -5 no real author or about proof; -10 fake author, reviews, or business facts |
| Launch architecture and technical | 10 | -5 core or trust pages missing at launch; -5 canonical, sitemap, or noindex problems; -5 doorway-style location pages |

**Bands:**
- **PASS: 85 to 100.** Publish within the ramp, after owner approval.
- **WARN: 70 to 84.** Fix warnings, re-score, publish only the pages that pass.
- **BLOCK: below 70, or any Hard-Stop Fail Trigger.** Do not publish.

## Run the automated audit script

Zero-dependency Python 3. From the repo root:

```bash
# Brand-new domain (default caps: 3 per day, 10 per week, burst FAIL above 10)
python3 skills/universal/seo-aeo/seo-anti-ban-publishing-gate/scripts/audit_content_gate.py \
  --dir path/to/content --domain-age new

# Growing or established domain
python3 skills/universal/seo-aeo/seo-anti-ban-publishing-gate/scripts/audit_content_gate.py \
  --dir path/to/content --domain-age established

# Custom daily cap and JSON output
python3 skills/universal/seo-aeo/seo-anti-ban-publishing-gate/scripts/audit_content_gate.py \
  --dir path/to/content --domain-age growing --max-per-day 4 --json
```

Options:
- `--dir` (required): folder of `.md`, `.mdx`, `.markdown`, `.html`, `.htm` files, scanned recursively.
- `--domain-age`: `new` (default), `growing`, `established`.
- `--max-per-day`: override the daily cap.
- `--min-words`: thin-content threshold (default 300; under half of it is FAIL).
- `--similarity`: 5-gram Jaccard FAIL threshold (default 0.40).
- `--json`: machine-readable report.

What it checks:
1. **Publishing velocity**: reads `date`, `publishedAt`, `pubDate` and similar frontmatter (or HTML published-time metadata), falls back to file modified time, and flags days or weeks over the caps and launch bursts.
2. **AI slop phrases**: strong and soft phrase lists, density per 1,000 words.
3. **Near-duplicates**: 5-gram word shingle Jaccard similarity between every pair.
4. **Thin content and heading diversity**: short pages and identical H2 skeletons.
5. **Uncited claims**: percentages, money amounts, multipliers, and "studies show" style claims without a link, footnote, URL, or source label nearby.

Output: PASS, WARN, or FAIL per gate with offending files. Exit code 0 for PASS or WARN, 1 for any FAIL, 2 for bad input. A script PASS does not replace the human checks in Layers 1 to 5 (source verification, Search Console data, author proof).

Tested on 2026-12-18 with a failing batch (12 files on one date, city-swap slop pages, thin posts) which returned FAIL on gates 1 to 4 and exit 1, and a clean batch of 4 distinct, cited articles which returned PASS on all gates and exit 0.

## Agent workflow checklist

1. Confirm scope with the owner: launch, new posts, or scaling.
2. Identify domain age and current Search Console status.
3. Run the script on the content folder.
4. Run Layers 1 to 4 manually.
5. Fill in the scorecard.
6. Report: PASS, WARN, or BLOCK, with the list of fixes.
7. Publish only within the ramp and only after explicit owner approval.
8. Schedule the Layer 5 monitoring checks.

## Pitfalls

- Trusting an AI's statement that it researched something. Check the sources.
- Treating early impressions as proof that a strategy is safe. The reel's site had early traction before the drop.
- Publishing a backlog all at once on launch day.
- Generating city pages from one template.
- Faking dates, authors, reviews, or freshness.
- Scaling while many pages sit in "Crawled - currently not indexed."
- Promising recovery or rankings.

## Related skills

- [local-seo-launch-playbook](../local-seo-launch-playbook/SKILL.md): phased local SEO launch checklist.
- [aeo-site-implementation](../aeo-site-implementation/SKILL.md): on-site titles, schema, sitemap, and indexing switch.
- [core-web-vitals](../core-web-vitals/SKILL.md): page speed checks.

## Credit and Source

- Source reel: [https://www.instagram.com/reel/DhD03hGBFei/](https://www.instagram.com/reel/DhD03hGBFei/)
- Creator: Ryan Darani ([@ryandoesaiseo](https://www.instagram.com/ryandoesaiseo/)), uploaded 2026-12-17, captured 2026-12-18.
- Backup of the reel caption, transcript, and on-screen data: [BACKUP.md](BACKUP.md).
- The skill, thresholds, scorecard, and script are original work built from the reel's lessons plus Google's published guidance. Thresholds are heuristics, not Google-published limits.
