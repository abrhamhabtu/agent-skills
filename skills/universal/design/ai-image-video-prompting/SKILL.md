---
name: universal-ai-image-video-prompting
description: Prompt image and video models with clear direction (subject, camera, light, audio, references). Use when writing or revising prompts for Nano Banana / Gemini image models or Veo, including image-to-video and multi-shot workflows.
triggers:
  - Nano Banana
  - Veo
  - image prompt
  - video prompt
  - Gemini image
  - first and last frame
  - ingredients to video
agent: universal
---

# AI image and video prompting

Write directed prompts for stills and short video, then iterate. This skill paraphrases official Google Cloud prompting guides. It is not a substitute for those pages, and it does not copy their long examples. Check the live docs for current model names, limits, and aspect ratios.

## Sources

- [Ultimate prompting guide for Nano Banana](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana) (Google Cloud, 5 Mar 2026)
- [Ultimate prompting guide for Veo 3.1](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1) (Google Cloud, 15 Oct 2025)
- Product docs linked from those posts for up-to-date capabilities

Related: [enhance-prompt](../enhance-prompt/SKILL.md) for UI-generation prompts, [gemini-frontend-design](../gemini-frontend-design/SKILL.md) and [design-md](../design-md/SKILL.md) when the stills or clips have to match a product UI.

## Shared habits

- Start with a strong verb (generate, edit, animate, transform) so the primary operation is obvious.
- Be specific about subject, action, place, composition, and style. Keyword lists under-direct these models.
- Say what should be in the frame, not a long list of what to omit. "An empty street at dawn" beats "no cars, no people, no signs."
- Use camera language: lens, angle, shot size, depth of field, film or grade when it matters.
- Describe materials and texture ("navy tweed," "glazed ceramic") instead of generic nouns.
- Iterate in conversation. Change one thing at a time and say what must stay identical.
- For typography in a still, put the exact words in quotes and name the type style. The image guides also suggest drafting the copy with the model first, then asking for the picture that uses it.
- Capabilities, resolutions, and aspect ratios change by model version. Confirm them in the current API or Vertex docs rather than from memory. The Nano Banana guide notes that generated images include C2PA Content Credentials and a SynthID watermark; the Veo guide notes SynthID on generated video.

## Still images (Nano Banana / Gemini image models)

**Text-to-image (no references):**

`[Subject] + [Action] + [Location or context] + [Composition] + [Style]`

Direct the scene as a narrative, including lighting (studio softbox, chiaroscuro, golden-hour backlight) and camera (body, lens, focus).

**With reference images:**

`[What each reference is] + [How they relate] + [The new scenario]`

Use references for character consistency, a product in a new setting, or a structure-plus-material combination. The official guide describes mixing multiple reference images in one prompt; use the current docs for the allowed count and MIME types.

**Editing:** Name the change and what must remain. You can describe the region to edit in words (a text "mask") rather than only a global restyle. For style transfer or inserting an object, attach the new reference and say how it should combine with the base.

**Live or searched facts:** If you need a real condition (weather, a current event), the official image guide uses a pattern of `[retrieve the fact] + [how it should change the scene] + [how to visualize it]`. Do not invent the fact if the run cannot actually search.

## Video (Veo 3.1)

A structured prompt is more repeatable. The official Veo guide uses:

`[Cinematography] + [Subject] + [Action] + [Context] + [Style and ambiance]`

- **Cinematography:** shot size, move (dolly, tracking, crane, aerial, pan, POV), lens and focus.
- **Sound:** Put spoken lines in quotation marks. Spell out sound effects (`SFX: ...`) and the room tone (`Ambient noise: ...`).
- **Length and format:** The Veo 3.1 guide describes short clips, 16:9 or 9:16, and optional audio. Confirm current lengths and resolutions in the product docs before promising them.

**Workflows the Veo guide documents:**

1. **First and last frame.** Generate (or choose) a start still and an end still, often with an image model. Hand both to Veo and describe the camera move and audio that should connect them.
2. **Ingredients to video.** Provide reference stills for characters, objects, or a setting, then prompt each shot against those ingredients so identity holds across cuts, including dialogue.
3. **Timestamp prompting.** In one generation, assign action, shot, and sound to time ranges (for example `[00:00-00:02] ...`) so a short multi-shot sequence stays consistent.

The Veo guide also describes image-to-video, adding or removing an object (with a documented limitation that this path may use an earlier Veo version and may not include audio), and using a text model to enrich a thin prompt with cinematic detail. Check those limitations at run time.

## Review before you ship

- Does the prompt say what stays the same?
- Would a cinematographer know the lens, light, and camera move?
- Are on-screen words quoted exactly?
- If this is brand work, do palette and type match the DESIGN.md or existing UI?

## Pitfalls

- Pasting huge example prompts from a blog post instead of writing the scene you need
- Promising aspect ratios, durations, or reference counts you have not checked in current docs
- Copying a third-party brand's likeness or a person's face without rights
- Treating one lucky still as a reusable character without reference images
- Claiming a pass on legal or safety review; follow the product's own usage policies
