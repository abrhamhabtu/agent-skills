---
name: universal-design-md
description: Write, lint, and apply a DESIGN.md visual-identity file for coding agents. Use when starting a design system, documenting tokens, or keeping UI work consistent across sessions and tools.
triggers:
  - DESIGN.md
  - design tokens
  - design system markdown
  - visual identity
  - atmospheric glass
agent: universal
---

# DESIGN.md

Give coding agents a persistent, structured visual identity. A `DESIGN.md` file mixes human-readable guidance with machine-readable YAML tokens so later sessions (and other tools) follow the same system.

This skill is an original workflow guide. The format itself is specified by Google Labs in the [DESIGN.md spec](https://github.com/google-labs-code/design.md/blob/main/docs/spec.md) (Apache-2.0). Read that document when you need a normative rule. A complete worked example is [Atmospheric Glass](https://github.com/google-labs-code/design.md/blob/main/examples/atmospheric-glass/DESIGN.md).

## Related skills

- [extract-design-md](../extract-design-md/SKILL.md) to pull a DESIGN.md from existing source or a live URL
- [enhance-prompt](../enhance-prompt/SKILL.md) to include DESIGN.md tokens in a UI generation prompt
- [gemini-frontend-design](../gemini-frontend-design/SKILL.md) when building the interface itself
- [impeccable](../impeccable/SKILL.md) for polish, critique, and audit commands
- [taste-skill](../taste-skill/SKILL.md) for marketing-site art direction with a browser check
- [emil-skills](../emil-skills/SKILL.md) for animation and UI review, including `learn-taste` writes into DESIGN.md
- [interface-design](../interface-design/SKILL.md) for product UI systems with memory
- [stitch-skills](../stitch-skills/SKILL.md) and [ui-skills](../ui-skills/SKILL.md) when you need those packs or registries
- [scrolltide-ai-studio](../scrolltide-ai-studio/SKILL.md) for official Scrolltide scroll-driven site builds
- [awesome-design-md](../awesome-design-md/SKILL.md) for a collection of brand DESIGN.md files
- [create-design-md](../create-design-md/SKILL.md) and [extract-taste](../extract-taste/SKILL.md) from Ibelick's skill pack
- [hallmark](../hallmark/SKILL.md) and [unslop](../unslop/SKILL.md) when building or cleaning up UI
- [a11y-debugging](../../frontend/a11y-debugging/SKILL.md) and [core-web-vitals](../../seo-aeo/core-web-vitals/SKILL.md) after the look is in place
- [modern-web-guidance](../../frontend/modern-web-guidance/SKILL.md) for current HTML and CSS platform patterns

## When to Use

- Starting a new site or product UI and you want the visual system written down first
- An existing app has implicit colors and type that should become tokens
- Multiple agents or tools need the same brand rules

## What a DESIGN.md is

Two layers, in one plain-text file:

1. **Tokens (normative).** YAML in the front matter (between `---` lines) and/or fenced `yaml` blocks inside sections. Tokens win when prose and tokens disagree.
2. **Prose (context).** Markdown that explains personality, when to use a token, and what to avoid.

The token model is inspired by the [Design Tokens Format](https://www.designtokens.org/tr/2025.10/format/#abstract): typed groups (colors, typography, spacing) and `{path.to.token}` references. Tokens can be exported toward `tokens.json`, Figma variables, or Tailwind theme config with the official CLI.

You may put document metadata (`name`, `description`, `version`) in the front matter and section tokens (`colors`, `typography`) in the section that discusses them. All YAML blocks merge into one tree. Each top-level schema key may appear only once in the file.

Schema keys (from the spec; `version` is currently `"alpha"`): `name`, `description`, `omitted`, `colors`, `typography`, `rounded`, `spacing`, `motion`, `components`. Color values are any valid CSS color (hex, named, `rgb()`, `oklch()`, and so on). Typography objects use fields such as `fontFamily`, `fontSize`, `fontWeight`, `lineHeight`, and `letterSpacing`.

## Section order

Present sections must appear in this sequence (aliases from the spec in parentheses). Omit a section only if it does not apply, and list omitted sections in `omitted` when you do that on purpose.

1. Overview (Brand & Style)
2. Colors
3. Typography
4. Layout (Layout & Spacing)
5. Elevation & Depth (Elevation)
6. Shapes
7. Motion & Micro-interaction (Motion, Motion & Micro-interactions)
8. Voice & Content Strategy
9. Components
10. Do's and Don'ts

Use `##` headings. An optional `#` title is for humans only and is not parsed as a section.

## Steps

1. **Collect the brief.** Audience, product job, constraints (existing fonts, brand colors, accessibility). If the user has not named a look, propose one direction and wait for a yes before inventing a second system.
2. **Draft Overview / Brand & Style.** Personality, materials, and the feeling the UI should have. Be specific. "Clean and modern" is not a direction.
3. **Write tokens, then prose around them.** Start with color (the spec requires at least a `primary` color) and typography. Add spacing, radius, motion, and component mappings (`backgroundColor: "{colors.primary}"`).
4. **Fill the remaining sections** that matter for this product. Elevation and shapes are where glass, grain, or hard edges get defined. Voice covers how UI copy should sound. Do's and Don'ts catch generic habits to avoid.
5. **Lint.** From the official CLI, documented in the [DESIGN.md README](https://github.com/google-labs-code/design.md):

   ```bash
   npx @google/design.md lint DESIGN.md
   npx @google/design.md lint --format json DESIGN.md
   ```

   Other documented commands include `diff` between two files, `export` (`--format json-tailwind`, `css-tailwind`, or `dtcg`), and `spec` to print the specification. On Windows shells that treat the `.md` bin oddly, the docs recommend `npx -p @google/design.md designmd lint DESIGN.md`.
6. **Apply it.** Point UI work, Stitch prompts, and later agents at this file. Do not let a later session invent a second palette "to make it pop."
7. **Re-lint after edits.** Keep tokens and rendered CSS in sync.

## A concrete example: Atmospheric Glass

Study [examples/atmospheric-glass/DESIGN.md](https://github.com/google-labs-code/design.md/blob/main/examples/atmospheric-glass/DESIGN.md) rather than copying it into a new product. It shows the format working in practice: a named system in front matter, a large token set (surfaces, primary/secondary/tertiary, type roles such as `display-lg` and `body-md`), then prose sections (Brand & Style, Colors, Typography, Layout & Spacing, Elevation & Depth, Shapes, Components) that explain how those tokens feel, including glass-like containers and action elements.

Use it as a structural reference. Do not paste its colors onto an unrelated brand.

## Choosing a visual direction

Commit to one point of view and sustain it. Generic "SaaS dashboard" chrome (interchangeable cards, default indigo, interchangeable sans, leftover margins) is a fallback, not a design.

One valid direction, when the brief is open and the product can carry it, is an everyday-carry or tool-like energy: physical materials, tight typography, purposeful weight and hardware-like detail, rather than soft marketing gradients. That is an example, not a default. Honor an explicit style request first. Draw palette and materials from the subject's real environment when the brief is open. For craft notes on typography, first-screen purpose, and avoiding generic palettes, follow [gemini-frontend-design](../gemini-frontend-design/SKILL.md).

## Other references (not separate skills)

- [Designing Google for the AI Era](https://design.google/library/google-ai-era-visual-identity) is a case study of a large identity system (energy as a metaphor, translucent layers, hue-shifted gradients, motion as a state signal). Use it to think about how a system communicates "the product is thinking or ready." Do not copy Google's wordmark, icons, or palette unless you are working on a Google product.
- [Learn Responsive Design](https://web.dev/learn/design) on web.dev. In particular, do not infer input method from viewport width. Use CSS media features such as `pointer`, `any-pointer`, and `hover` (for example `@media (pointer: coarse)`) so touch and fine pointers are handled honestly, including devices that have both.

## Pitfalls

- Inventing tokens that never appear in CSS, or CSS colors that are not in the file
- Reordering or renaming sections in a way that breaks the spec
- Defining the same top-level YAML key twice
- Treating Atmospheric Glass, Google's identity, or a taste example as a skin to clone
- Skipping `lint` and shipping a file the CLI would reject
