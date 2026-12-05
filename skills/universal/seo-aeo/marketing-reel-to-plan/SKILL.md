---
name: universal-marketing-reel-to-plan
description: Turn a marketing, SEO, AEO, or growth reel or post (Instagram, TikTok, X, YouTube) into saved notes and a gated plan item. Use when the user shares a reel or post and wants it broken down and folded into an existing playbook or brief.
triggers:
  - marketing reel
  - growth reel
  - SEO reel
  - TikTok marketing
  - Instagram reel
  - fold into playbook
  - saved reel
agent: universal
---

# Marketing reel to plan

Turn a saved reel or post into a usable, gated plan item without acting on it.

## Related skills

- [local-seo-launch-playbook](../local-seo-launch-playbook/SKILL.md) for the phased local SEO and AEO checklist
- [aeo-site-implementation](../aeo-site-implementation/SKILL.md) when the reel implies on-site code work
- [borrowed-authority-seo](../borrowed-authority-seo/SKILL.md) when the reel is about off-site or borrowed-authority content
- [core-web-vitals](../core-web-vitals/SKILL.md) when the reel is about page speed or LCP, INP, or CLS

## Steps

1. **Save the source.** Download the video and metadata into the project's marketing-refs folder (create the folder next to the playbook if needed):

   ```bash
   yt-dlp -o "<platform>-reel-<id>.%(ext)s" --write-info-json <url>
   ```

   For X (Twitter) posts, fetch the post text with whatever X or web access you have. Some X APIs put the full text in `note_tweet`. If you have no X connector, open the public URL or ask the user to paste the text. Note the creator and caption from the info JSON. If the caption already explains the idea fully, you may skip watching.

2. **Watch it.** Transcribe or watch the video with whatever tool this agent has (a video-watching subagent, a transcription API, or a local transcriber). Ask for a full transcript and every tool, site, prompt, setting, and number shown on screen. This step is optional if you cannot watch or transcribe video here: say so, work from the caption and info JSON, and label those notes as not verified against the picture.

3. **Verify names.** If a repo, tool, or product is named, confirm the real URL (search GitHub or the web, read the README for pricing). On-screen handles are often wrong; label best matches as such.

4. **Write a notes file** (`<topic>.md`) in the same folder: a source table (creator, link, saved copy, date), what it is, the steps or tools mapped to this business in a table (use, risk, cost, when), the creator's claims labeled unverified, and guardrails.

5. **Gate every item.** Sort into: can do now (free, private, reversible), launch day (needs owner approval: publish, DNS, purchase), after launch, or parked. Anything public that needs a name, address, or phone waits for real info. No fake reviews, no placeholder contact info, no link buying or indexer tricks on the main site.

6. **Fold it into the existing playbook.** Edit the playbook or plan document the user already has. Do not create a new plan unless there is none. In one edit batch:
   - Add a row to the links or sources table (newest first): date saved, source, link, and a one or two sentence "what we can do" summary naming what is possible now versus later.
   - Add a clickable entry for the reel at the top of the saved-reels list, and add any new tool or repo to the tools-and-repos list. If the document format supports card-style links (for example LinkCards on a Page), use those. If you are editing plain markdown, use a markdown link list. Table cells often do not render URLs as links, so a dedicated links list is required.
   - Add new items to the phase checklists, parked ideas to the parked table, and a section for the reel if it has several tactics.

7. **Implementation skills.** If the reel introduces a repeatable technique, write or update a generic skill an agent can follow to implement it (see the related skills above). If code work follows, write or update a brief for a coding agent that opens a pull request only. Do not merge.

8. **Remember (optional).** If this agent has a memory or notes feature, save a one-line pointer to the notes file, especially for parked ideas to bring up when the user asks what else to do. Skip this if you have no memory store.

9. **Reply briefly.** Lead with what the reel says in plain words, what applies now versus later, and link the playbook. Never buy, sign up, post, publish, or run code without the user's explicit OK.

## Pitfalls

- Acting on the reel (buying, posting, publishing, or changing DNS) before the user says to
- Inventing contact details or treating creator results as promises
- Creating a second playbook instead of updating the existing one
- Skipping the gate (now / launch day / after launch / parked)
