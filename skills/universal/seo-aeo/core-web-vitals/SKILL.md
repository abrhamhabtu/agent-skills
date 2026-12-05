---
name: universal-core-web-vitals
description: Trace a live site in Chrome, diagnose Core Web Vitals (LCP, INP, CLS), apply small code fixes, and re-test until lab metrics pass or work is blocked. Use when optimizing LCP, INP, CLS, page speed, or Chrome DevTools performance traces. Pairs Chrome DevTools for agents with Modern Web Guidance.
triggers:
  - core web vitals
  - LCP
  - INP
  - CLS
  - page speed
  - largest contentful paint
  - interaction to next paint
  - cumulative layout shift
  - chrome devtools mcp
  - performance trace
  - lighthouse performance
agent: universal
---

# Core Web Vitals

Trace a live page in Chrome, record a baseline, diagnose real bottlenecks from the trace, make small targeted fixes, and re-test until the lab run meets the "good" thresholds or the remaining work is blocked. This is the build-and-verify loop described in the [Chrome DevTools for agents](https://developer.chrome.com/docs/devtools/agents) docs and in Google's [Modern Web Guidance](https://developer.chrome.com/docs/modern-web-guidance).

This skill sits next to the SEO pack in this repo. Use it for load speed, responsiveness, and layout stability. Use the SEO pack for titles, metadata, crawlability, and AEO.

Related skills: [local-seo-launch-playbook](../local-seo-launch-playbook/SKILL.md) for launch-phase SEO and AEO, [aeo-site-implementation](../aeo-site-implementation/SKILL.md) for on-site titles, schema, and llms.txt, and [marketing-reel-to-plan](../marketing-reel-to-plan/SKILL.md) when a saved reel is about page speed. Also [modern-web-guidance](../../frontend/modern-web-guidance/SKILL.md) for current web-platform guidance, and [a11y-debugging](../../frontend/a11y-debugging/SKILL.md) for accessibility audits.

## When to Use

- The user wants Core Web Vitals, LCP, INP, CLS, or page speed improved
- The user wants a live-site performance trace, not a guess from reading the source
- A change might have slowed a page and needs a before-and-after measurement

If the Chrome DevTools MCP server is not available in this session, say so. Do not invent metrics. You may still inspect the code and draft a plan, but label every number you did not measure.

## Rules

1. **No fake metrics.** Every LCP, INP, and CLS figure in the report must come from a trace, a Lighthouse performance-unrelated audit you clearly label, or a field-data source you actually opened (PageSpeed Insights or CrUX). If you did not measure it, write "not measured."
2. **Never claim a pass without a re-run.** A code change is not a pass. Re-trace with the same emulation settings as the baseline, then compare.
3. **Never commit, push, or deploy** unless the user explicitly asks for that action on this work.
4. **Keep fixes small and targeted.** One bottleneck at a time (the LCP image, then a long task, then a layout shift). Do not rewrite the page.
5. **Do not treat a lab pass as a field pass.** Field Core Web Vitals are the 75th percentile of real users, split by mobile and desktop. A single throttled Chrome trace is lab data.

## Thresholds

Source: [Defining the Core Web Vitals thresholds](https://web.dev/articles/defining-core-web-vitals-thresholds), plus the metric guides for [LCP](https://web.dev/articles/lcp), [INP](https://web.dev/articles/inp), and [CLS](https://web.dev/articles/cls). Classification uses the 75th percentile of page views, separately for mobile and desktop.

| Metric | Good | Needs improvement | Poor |
|--------|------|-------------------|------|
| LCP (Largest Contentful Paint) | 2.5 s or less | up to 4 s | greater than 4 s |
| INP (Interaction to Next Paint) | 200 ms or less | up to 500 ms | greater than 500 ms |
| CLS (Cumulative Layout Shift) | 0.1 or less | up to 0.25 | greater than 0.25 |

A lab run "passes" in this skill when each measured metric is in the Good column under the recorded emulate settings. Say "lab pass (mobile, Slow 4G, CPU rate N)" rather than "the site passes Core Web Vitals."

## Tools

### Chrome DevTools for agents

Official package: [`chrome-devtools-mcp`](https://github.com/ChromeDevTools/chrome-devtools-mcp). Docs: [Get started](https://developer.chrome.com/docs/devtools/agents/get-started) and the [tool reference](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/docs/tool-reference.md).

Requires Node.js LTS, current stable Chrome, and npm. Add this MCP config, or the equivalent for your client (see the repo's [client configurations](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/docs/client-configurations.md)):

```json
{
  "mcpServers": {
    "chrome-devtools": {
      "command": "npx",
      "args": ["-y", "chrome-devtools-mcp@latest"]
    }
  }
}
```

Performance tools may send trace URLs to the Chrome User Experience Report (CrUX) API to show field data next to the lab trace. To disable that, start the server with `--no-performance-crux`.

Use only these tools for this workflow, with the parameters below. Do not invent tool names or flags.

**Pages**

- `list_pages` to get `pageId`
- `new_page` with `url` to open the site
- `navigate_page` with `pageId` and `url` (type `url`). If you will start a trace with `reload` or `autoStop` set to true, navigate first.
- `select_page` if more than one tab is open

**Emulation (set once per device profile, then keep it for the re-test)**

`emulate` replaces all emulation settings except `extraHttpHeaders` on each call, so pass every setting you need in one call:

- `pageId` (required)
- `viewport`: `'<width>x<height>x<devicePixelRatio>[,mobile][,touch][,landscape]'`. Include `mobile` and `touch` for a mobile profile.
- `networkConditions`: one of `Offline`, `Slow 3G`, `Fast 3G`, `Slow 4G`, `Fast 4G`. Omit to disable throttling.
- `cpuThrottlingRate`: a slowdown factor. Official range is 1 to 20. Omit or set to 1 to disable throttling. Use the same number on every re-test.
- Optional: `userAgent` if you need a mobile or desktop UA string

`resize_page` only sets width and height. Prefer `emulate` with `viewport` when you also need mobile, touch, network, or CPU settings.

**Traces**

- `performance_start_trace` (`pageId` required). Optional: `reload`, `autoStop`, `ignoreCache` (only applies when `reload` is true; use it for a cold load), `filePath` (for example `trace.json.gz` or `trace.json`).
- `performance_stop_trace` (`pageId` required, optional `filePath`) when you did not use `autoStop`, or when you need to interact first (INP).
- `performance_analyze_insight` with `pageId`, `insightSetId` (only an id from the trace's "Available insight sets" list), and `insightName` (only a name listed for that set). The tool reference uses `DocumentLatency` and `LCPBreakdown` as examples. The official [debug-optimize-lcp skill](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/skills/debug-optimize-lcp/SKILL.md) also uses `LCPDiscovery` and `RenderBlocking` when those names appear in the trace. Chrome documents the underlying insights, including LCP breakdown, LCP request discovery, INP breakdown, and layout shift culprits, at [Performance Insights](https://developer.chrome.com/docs/performance/insights).

**Interactions and inspection**

- `take_snapshot` and `click` or `press_key` to produce a realistic INP event during a trace
- `list_network_requests` and `get_network_request` to inspect the LCP resource or other critical requests
- `take_screenshot` to record the LCP element or a layout shift, not as a substitute for metrics

**Lighthouse**

`lighthouse_audit` (`pageId` required; optional `device` of `desktop` or `mobile`, `mode` of `navigation` or `snapshot`, `outputDirPath`) reports accessibility, SEO, best practices, and agentic browsing. **It excludes performance.** For Core Web Vitals and load performance, use `performance_start_trace`. You may still run `lighthouse_audit` for SEO or accessibility context, but do not present those scores as LCP, INP, or CLS.

### Modern Web Guidance

[Modern Web Guidance](https://developer.chrome.com/docs/modern-web-guidance) is a set of Chrome-authored agent skills and guides (HTML, CSS, JavaScript, Core Web Vitals, accessibility, and more), plus Baseline compatibility data. Source: [GoogleChrome/modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance). Recommended install:

```bash
npx modern-web-guidance@latest install
```

Other documented installs include `npx skills add GoogleChrome/modern-web-guidance` and, for Antigravity CLI, `agy plugin install https://github.com/GoogleChrome/modern-web-guidance`.

Use it when choosing a modern fix (for example breaking up long tasks, prioritizing the LCP image, or avoiding layout shift). It does not replace a live trace. DevTools measures; Modern Web Guidance helps you pick a current platform approach.

## Field vs lab

See [Lab data versus field data](https://web.dev/articles/lab-and-field-data-differences).

- **Lab:** Your throttled Chrome traces. Controlled, reproducible, good for diagnosing and verifying a fix. One run is not a 75th-percentile score.
- **Field:** Real-user data, usually from the [Chrome User Experience Report (CrUX)](https://developer.chrome.com/docs/crux) and [PageSpeed Insights](https://developers.google.com/speed/docs/insights/v5/about) (also at [pagespeed.web.dev](https://pagespeed.web.dev)). Field Core Web Vitals use the 75th percentile over a recent 28-day window, split by mobile and desktop.

Prioritize work from field data when it exists (a URL or origin that is slow for real users). Use lab traces to find the element, subpart, or script that caused it, and to confirm a fix before you ship. If field data is missing (new URL, low traffic), say so and work from lab traces only.

If the DevTools trace output already includes CrUX field metrics, copy them into the report and label them as field data. If it says there is no CrUX data, write "n/a."

## Steps

### 1. Confirm the URL and profiles

- Agree the live URL (production, preview, or local). Local is fine for iteration; re-check the deployed URL before calling the work done if the user has one.
- Run at least two lab profiles unless the user asks for one: a mobile viewport (with `mobile` and `touch`) plus throttling, and a desktop viewport. Record the exact `emulate` arguments.
- Note any auth, cookie, or geo requirements. Do not paste secrets into the report.

### 2. Collect field context

Open PageSpeed Insights or read CrUX field metrics if the MCP trace already fetched them. Record p75 LCP, INP, and CLS for mobile and desktop when available. This is context for prioritization, not the baseline you will diff against after a local fix (field data lags).

### 3. Record a lab baseline

For each profile:

1. `new_page` or `navigate_page` to the URL.
2. Call `emulate` with the full profile in one call.
3. For load metrics (LCP and load-time CLS): `performance_start_trace` with `reload: true`, `autoStop: true`, and `ignoreCache: true` for a cold load. Save `filePath` if you want the raw trace kept.
4. For INP: start a trace without relying on an immediate auto-stop, use `take_snapshot` then `click` or `press_key` on a primary control (menu, search, add-to-cart, tab), then `performance_stop_trace`. If INP is missing because nothing was clicked, say that and measure again; do not invent an INP.
5. Copy LCP, INP, and CLS, plus the LCP element if the trace names it, into the report template. Keep the `insightSetId` values.

If a metric is absent from the trace, write "not measured" and explain why.

### 4. Diagnose with insights

Call `performance_analyze_insight` for the insights that are listed and relevant:

- **LCP:** Start with `LCPBreakdown` when present (subparts such as TTFB, load delay, load duration, and render delay). Follow with `LCPDiscovery`, `DocumentLatency`, or `RenderBlocking` when the trace lists them. Note the LCP element (image, text, or video) and which subpart dominates.
- **INP:** Use the INP insight name the trace actually lists (Chrome documents this as INP breakdown). Look for long tasks on the main thread, input delay, processing duration, and presentation delay around the interaction you performed.
- **CLS:** Use the layout-shift insight name the trace lists (Chrome documents this as layout shift culprits). Note unsized images, late fonts, injected banners, or ads that moved content.

Use `list_network_requests` when the LCP resource or a render-blocking file needs a URL, status, or size. Prefer evidence from the trace over guesses from the repo.

### 5. Make a small code fix

Change only what the diagnosis supports. Check the stack before editing.

**Images and LCP**

- Give the LCP image explicit dimensions or an aspect ratio, and a priority fetch. In Next.js, use `next/image` with `priority` (or `fetchPriority="high"`) on the LCP image, a correct `sizes` value, and no lazy loading on that image.
- Serve an appropriately sized modern image. Avoid huge source files that the browser has to scale down.

**Fonts**

- In Next.js, prefer `next/font` so the font is self-hosted and space is reserved. Elsewhere, use a sensible `font-display` strategy and preload only the critical face. Avoid a late font swap that shifts headings (CLS) or delays the LCP text.

**Scripts and INP**

- In Next.js, load non-critical scripts with `next/script` and a strategy such as `afterInteractive` or `lazyOnload`. Do not put heavy work in the LCP path.
- Break up long tasks (yield to the event loop, defer non-urgent work) rather than deleting features. Third-party tags often belong behind interaction or idle.

**Layout shift**

- Reserve space for images, embeds, ads, and cookie banners (width and height, aspect-ratio, or a min-height skeleton).
- Avoid inserting content above existing content after first paint. Animate with transform or opacity, not properties that reflow the page, unless you have a reason.

If Modern Web Guidance is installed, use it to choose a current platform pattern. Still re-trace after the change.

### 6. Re-test

Rebuild or refresh the preview if needed. Repeat step 3 with the **same** `emulate` settings and the same INP interaction. Compare to the baseline in the report. If a metric is still not Good, diagnose again and take another small pass.

Stop when all measured lab metrics are Good on the requested profiles, or when the rest is blocked (CDN or origin TTFB you cannot change, a third-party script the user will not remove, missing field data only, and so on). Write the blocker and a mitigation.

### 7. Hand back the report

Fill in the template below. Propose a commit or PR only if the user asked. Do not deploy.

## Report template

```markdown
# Core Web Vitals report

- **URL:**
- **Date:**
- **Lab tool:** Chrome DevTools MCP (`chrome-devtools-mcp`), traces saved at:
- **Field source:** PageSpeed Insights / CrUX / not available
- **Profiles:** (paste the exact `emulate` arguments for mobile and desktop)

## Field data (p75, if available)

| Device | LCP | INP | CLS | Notes |
|--------|-----|-----|-----|-------|
| Mobile | | | | |
| Desktop | | | | |

## Lab baseline

| Profile | LCP | INP | CLS | LCP element | Result |
|---------|-----|-----|-----|-------------|--------|
| Mobile | | | | | Good / Needs improvement / Poor / not measured |
| Desktop | | | | | |

INP interaction used:

## Diagnosis

- **LCP:** insight names used, dominant subpart, resource URLs
- **INP:** long tasks or handlers, insight names used
- **CLS:** shifting elements and cause

## Changes made

- File and a one-line description of each change

## Lab after (same emulate settings)

| Profile | LCP | INP | CLS | Result | Delta vs baseline |
|---------|-----|-----|-----|--------|-------------------|
| Mobile | | | | | |
| Desktop | | | | | |

## Outcome

- Lab pass on: (profiles, or none)
- Still failing or not measured:
- Blockers and suggested follow-up:
- Field data not yet expected to change (28-day window), unless you say otherwise
```

## Pitfalls

- Calling `lighthouse_audit` and treating the result as a performance or Core Web Vitals score
- Forgetting that each `emulate` call clears previous emulation (except `extraHttpHeaders`)
- Starting a trace with `reload` or `autoStop` before `navigate_page` has opened the right URL
- Claiming INP without an interaction in the trace
- Comparing a cold-load baseline (`ignoreCache: true`) to a warm re-test, or changing CPU or network settings between runs
- Claiming a site-wide Core Web Vitals pass from one lab URL and one run
- Lazy-loading the LCP image or adding a heavy script "for performance"
- Committing, pushing, or deploying without an explicit ask
