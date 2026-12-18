# Google spam policy and research notes

Verified research notes behind [CRITICAL: SEO Anti-Ban Publishing Gate](../SKILL.md). Every link below was fetched and checked on 2026-12-18. Quotes are short excerpts. Where a source is Google Search Central or Google Help, it is marked official. Where it is reporting of a Google statement, it is marked secondary.

## 1. Spam policies (official)

Source: [Spam Policies for Google Web Search](https://developers.google.com/search/docs/essentials/spam-policies)

- Scope: spam now explicitly includes attempts to "manipulate generative AI responses in Google Search" as well as rankings. Violations are detected by automated systems and, as needed, human review that can result in a manual action. Affected sites "may rank lower in results or not appear in results at all."
- **Scaled content abuse**: "when many pages are generated for the primary purpose of manipulating search rankings and not helping users." It targets "large amounts of unoriginal content that provides little to no value to users, no matter how it's created." Listed examples include "Using generative AI tools or other similar tools to generate many pages without adding value for users", scraping or automated transformations (synonymizing, translating), stitching content from different pages, creating multiple sites to hide the scaled nature, and pages that make little sense but contain search keywords.
- **Doorway abuse**: sites or pages created to rank for specific, similar queries that lead users to intermediate pages less useful than the final destination. Examples include "multiple domain names or pages targeted at specific regions or cities that funnel users to one page" and "substantially similar pages that are closer to search results than a clearly defined, browseable hierarchy."
- **Expired domain abuse**: an expired domain bought and repurposed mainly to manipulate rankings with content that gives little or no value.
- **Site reputation policy** (called site reputation abuse when announced): third-party content published on a host site mainly because of the host's established ranking signals.
- **Scraping**: republishing other sites' content without adding original value.

## 2. March 2024 core update and new spam policies (official)

Source: [What web creators should know about our March 2024 core update and new spam policies](https://developers.google.com/search/blog/2024/03/core-update-spam-policies) (posted March 5, 2024)

- Announced three new spam policies: expired domain abuse, scaled content abuse, and site reputation abuse, plus the March 2024 spam update.
- Scaled content abuse "builds on our previous spam policy about automatically-generated content" and applies "no matter whether content is produced through automation, human efforts, or some combination."
- The March 2024 core update changed how Google identifies helpfulness: "There's no longer one signal or system used to do this." Helpful content evaluation moved into core ranking systems.
- Sites hit by a spam manual action get a notice in Search Console and can request reconsideration.

## 3. Google ranking update history, 2024 to 2026 (official)

Source: [Google Search Status Dashboard, ranking history](https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history)

Listed incidents as of 2026-12-18:

| Year | Updates listed |
|------|----------------|
| 2024 | March 2024 spam update (5 Mar), March 2024 core update (5 Mar), June 2024 spam update (20 Jun), August 2024 core update (15 Aug), November 2024 core update (11 Nov), December 2024 core update (12 Dec), December 2024 spam update (19 Dec) |
| 2025 | March 2025 core update (13 Mar), June 2025 core update (30 Jun), August 2025 spam update (26 Aug), December 2025 core update (11 Dec) |
| 2026 | February 2026 Discover update (5 Feb), March 2026 spam update (24 Mar), March 2026 core update (27 Mar), May 2026 core update (21 May), June 2026 spam update (24 Jun), August 2026 spam update (18 Aug), September 2026 spam update (24 Sep), November 2026 core update (10 Nov), December 2026 core update (24 Nov), December 2026 spam update (8 Dec), January 2027 core update (listed 16 Dec 2026) |

Use: when traffic drops, compare the drop date against this list before assuming a penalty. Spam updates and core updates can both move traffic sharply.

## 4. AI-generated content guidance (official)

Sources:
- [Google Search's guidance about AI-generated content](https://developers.google.com/search/blog/2023/02/google-search-and-ai-content) (February 8, 2023)
- [Google Search's guidance on using generative AI content on your website](https://developers.google.com/search/docs/fundamentals/using-gen-ai-content) (last updated 2026-12-01)

Key points:
- AI content is not banned by itself. "Appropriate use of AI or automation is not against our guidelines." Using automation, including AI, "to generate content with the primary purpose of manipulating ranking" violates the spam policies.
- "Using generative AI tools or other similar tools to generate many pages without adding value for users may violate Google's spam policy on scaled content abuse."
- Hallucinations: "generative models don't retrieve facts, but predict a likely sequence of words." Google says it is "critical to manually factcheck and review all AI-generated content for accuracy" before publishing, including titles, meta descriptions, structured data, and image alt text.
- Google points creators to Quality Rater Guidelines sections 4.6.5 (scaled content abuse) and 4.6.6 (little to no effort, originality, added value).
- Disclosures: consider saying how content was created when readers would ask "How was this created?". Listing AI as the author is "probably not the best way" to do that. Use accurate author bylines where readers expect them.

## 5. Helpful content, E-E-A-T, Who / How / Why (official)

Source: [Creating helpful, reliable, people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content) (last updated 2026-10-05)

- Self-assessment questions include: "Does the content provide original information, reporting, research, or analysis?", "Does the content provide substantial value when compared to other pages in search results?", and "Is the content mass-produced by or outsourced to a large number of creators, or spread across a large network of sites...?"
- Search-engine-first warning signs include writing to a word count, entering a niche without expertise mainly for traffic, and changing dates to seem fresh.
- E-E-A-T: experience, expertise, authoritativeness, trustworthiness. "Of these aspects, trust is most important." E-E-A-T itself is not a specific ranking factor. Raters do not directly control rankings.
- Main content quality attributes used by raters: **Effort**, **Originality**, **Talent or skill**, **Accuracy**. On effort: "automatically generating pages from feeds or using generative AI to produce large amounts of text without manual oversight or curation represents little to no effort."
- **Who**: bylines that lead to real author information. "Fabricating creator profiles (such as by using AI-generated headshots, made-up names, or false credentials...) is a form of deception."
- **How**: explain how content was made, including how AI was used, when readers would expect it.
- **Why**: content should exist primarily to help people, not to attract search visits.

## 6. Search Quality Rater Guidelines (official)

Source: [Search Quality Evaluator Guidelines PDF](https://static.googleusercontent.com/media/guidelines.raterhub.com/en/en/searchqualityevaluatorguidelines.pdf) (edition dated December 10, 2026)

- Section 4.6.5 Scaled Content Abuse: "Creating an abundance of content with little effort or originality with no editing or manual curation is often the defining attribute of spammy websites." Pages made at scale with no original content or added value "should be rated Lowest, no matter how they are created," even if unsure whether generative AI was used.
- Section 4.6.6: Lowest applies when all or almost all main content is copied, paraphrased, embedded, auto or AI generated, or reposted "with little to no effort, little to no originality, and little to no added value." Also: "the use of Generative AI tools alone does not determine the level of effort or Page Quality rating."
- Section 4.6.7 on paraphrased content: it is likely to "Only contain commonly known information", have high overlap with established sources, or "Have words or other indications of summarizing or paraphrasing generative AI tools, such as words like 'As an AI language model'."
- Generative AI is described as a tool that "can be a helpful tool for content creation, but like any tool, it can also be misused."

## 7. Indexation signals in Search Console (official)

Source: [Page indexing report](https://support.google.com/webmasters/answer/7440203)

- **Crawled - currently not indexed**: "The page was crawled by Google but not indexed." Common and not necessarily a problem, but worth diagnosing for important pages.
- **Discovered - currently not indexed**: "The page was found by Google, but not crawled yet." Often Google rescheduled the crawl to avoid overloading the site.

Secondary reporting: [Google On Discovered vs Crawled Not Indexed Quality Issues & AI-Generated Content](https://www.seroundtable.com/google-crawled-not-indexed-quality-ai-content-41701.html) (Search Engine Roundtable, July 16, 2026), quoting John Mueller on the Search Off the Record podcast:
- "if our systems are seriously worried about the quality of a website, that they will reduce the number of pages that they index."
- When many pages are not indexed with no technical reason, "take a step back and think about the quality overall."
- On AI sites: "Anyone could have written this. This tells me nothing." And: "That's not to say that all AI-generated content is bad."

## 8. Publishing frequency (secondary)

Source: [Google: Publishing Frequency Does Not Make Something Spam](https://www.seroundtable.com/google-publishing-frequency-spam-34744.html) (Search Engine Roundtable, January 17, 2023), quoting John Mueller: "Publishing frequency alone does not make something spam." And: "Posting every day is fine, if you have new & relevant things to post every day."

Implication for this skill: Google publishes no official daily posting limit. The velocity ramp in this skill is a conservative operating heuristic. Its purpose is to keep every batch reviewed, verified, and checked for indexation before more is published, and to avoid the scaled, low-value pattern the spam policy targets. A burst is a risk signal, not proof of a violation. In the source reel, 100 pages in 24 hours came together with fabricated research and slop.

## 9. Manual actions and reconsideration (official)

Sources:
- [Manual actions report](https://support.google.com/webmasters/answer/9044175)
- [Reconsideration requests](https://support.google.com/webmasters/answer/35843)

- A manual action is issued "when a human reviewer at Google has determined that pages on the site are not compliant with Google's spam policies." Google notifies the owner in the Manual actions report and the Search Console message center.
- "Major spam problems" covers aggressive spam such as "scaled content abuse, cloaking, and/or other repeated or egregious violations." Fix: update the site so it no longer violates policies, then Request Review and "Provide examples of bad content that you removed and good content that you added."
- Fixing only some affected pages "will not earn you a partial return." Affected pages must be reachable by Google (not blocked, noindex, or behind login).
- A good reconsideration request explains the exact quality issue, describes the fixes, and documents the outcome. Reviews "can take several days or weeks." Do not resubmit while a request is pending.

## 10. Sitemaps (official)

Source: [Build and submit a sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)

- Google uses a sitemap's lastmod value "if it's consistently and verifiably accurate." lastmod should reflect the last significant update; changing only a copyright date is not significant. Do not fake freshness.

## 11. Programmatic SEO vs doorway pages

No Google page uses the term "programmatic SEO" as a policy. The relevant policies are scaled content abuse and doorway abuse (section 1). Working distinction used by this skill:

| Safer programmatic pages | Doorway or scaled abuse pattern |
|--------------------------|---------------------------------|
| Each page answers a distinct need with unique data (inventory, prices, specs, local facts, availability) | Pages differ only by a swapped city or keyword |
| Real hierarchy: hub pages, filters, breadcrumbs | Flat sets of near-identical pages built to catch query variations |
| Each location page has real local proof: address, team, jobs, photos, reviews | Location pages funnel everyone to one central page or form |
| Pages are useful even if the visitor never searches again | Pages exist only to rank |

## 12. What this research does not establish

- No official Google threshold exists for posts per day, indexation ratio, or similarity. Numbers in the skill are operating heuristics.
- The source reel is a single creator's account. It shows the drop but not the exact enforcement mechanism.
