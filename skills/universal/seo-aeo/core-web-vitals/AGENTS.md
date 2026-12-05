# Core Web Vitals

Use when improving LCP, INP, CLS, or page speed on a live site.

## Rules

1. Trace first with Chrome DevTools MCP; never invent metrics
2. Set `emulate` in one call (viewport, network, CPU) and reuse it on the re-test
3. Diagnose with `performance_analyze_insight` using only insight names from the trace
4. Make one small, evidence-backed fix, then re-trace before claiming a pass
5. `lighthouse_audit` excludes performance; use `performance_start_trace` for Core Web Vitals
6. Lab traces are not field (CrUX / PageSpeed Insights) p75 scores
7. Never commit, push, or deploy unless the user explicitly asks

## Anti-Patterns

- Fake or remembered numbers
- Claiming a pass without a re-run under the same emulate settings
- Treating Lighthouse SEO or accessibility scores as LCP, INP, or CLS
- Measuring INP without a click or key press in the trace
- Rewriting the page instead of fixing the diagnosed bottleneck
