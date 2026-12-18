# CRITICAL: SEO Anti-Ban Publishing Gate

Hard pre-publish gate for website launches, AI-assisted blog posts, and programmatic SEO pages. Inspired by Ryan Darani's ([@ryandoesaiseo](https://www.instagram.com/ryandoesaiseo/)) reel about letting an AI run SEO and losing all Google traffic.

Source reel: [https://www.instagram.com/reel/DhD03hGBFei/](https://www.instagram.com/reel/DhD03hGBFei/)

Backup of the reel: [BACKUP.md](BACKUP.md). Research notes: [references/google-spam-policy-and-research.md](references/google-spam-policy-and-research.md). Full procedure: [SKILL.md](SKILL.md).

Use before launching a site, publishing AI-assisted content, generating city or pSEO pages, or raising publishing volume.

## Rules

1. Run the gate before any publish, launch, or scaling step; stop on any hard-stop trigger
2. Verify every fact and citation against a real source; never trust an AI's claim that it researched
3. Follow the velocity ramp for the domain age; no more than 10 posts on day one of a new domain
4. Scale only when the indexation ratio supports it (freeze under 60%)
5. No slop, no near-duplicate or city-swap doorway pages, no fake authors or reviews
6. Publishing and turning indexing on need explicit owner approval

## Audit script

```bash
python3 scripts/audit_content_gate.py --dir <content-dir> --domain-age new
```

Exit 1 means FAIL: do not publish.

## Anti-Patterns

- Bulk publishing a backlog on launch day
- Letting AI set strategy, verify itself, and publish unattended
- Treating early impressions as proof the approach is safe
