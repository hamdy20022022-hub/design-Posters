---
name: masar-launch-poster
description: Build Masar pre-launch posters by matching the Higgsfield-generated campaign image references and the original four finished poster layouts.
license: MIT
---
# Masar Launch Poster Skill

## Mandatory reading
Before creating any poster or image prompt, read:
1. `.agents/design-context.md`
2. `docs/higgsfield-style-guide.md`
3. This skill.

## Non-negotiable objective
Create teaser and launch-awareness marketing for Masar BEFORE the website is publicly launched. The poster sells curiosity about the platform, not a specific Yemeni destination. Do not default to generic landscapes, heritage, Socotra, mountains, coasts or generic tourism imagery.

## Binding reference set
- **Approved campaign backgrounds:** exactly six files in the root `backgrounds/` folder: `teaser-gateway.png`, `teaser-globe.png`, `teaser-road.png`, `compass-discovery.png`, `globe-discovery.png`, and `lighthouse-discovery.png`.
- Do not substitute root-level `hf_*.png`, files in `backgrounds/generated/`, or older/source posters.
- **Official logo:** `campaign-ready/official-logo-white.png`, composited as a separate layer.

## Style lock
Match the Higgsfield references for image lighting, color grade, contrast, realism, texture, depth, camera language and polish. Match the original posters for the finished layout: emerald/leaf-green system, centered official white logo, bold centered white Arabic headline in Readex Pro, smaller support copy, restrained line-art/map/route/pins, and centered website pill between thin white footer rules. Use dry-brush photo masks only where the selected original composition uses them. No decorative frame.
Do not generate Arabic copy, logo, watermark, fake UI or readable signs inside the image model. Compose all text and the official logo separately as editable layers.

## Background and composition workflow
1. Select one of the six approved backgrounds based on the campaign message.
2. Keep the image full-bleed; do not add a decorative frame or border.
3. Compose Arabic typography, official logo and footer separately as editable layers.
4. Adapt formats by recomposition, never by stretching.
5. Run RTL, spelling, contrast, logo and layout QA.

## Pre-launch campaign architecture
1. Teaser: hint at an upcoming discovery experience without revealing everything.
2. Curiosity: ask what the audience may be missing or how trip discovery could feel easier.
3. Need: hint at organizing discovery/planning in one place, but only state verified capabilities.
4. Product hint: use an actual approved screenshot; never fabricate a UI.
5. Countdown/reveal: only when the owner authorizes timing.

## Production and safety
- Preserve all six approved background files unchanged; do not use excluded image sets as campaign backgrounds.
- Keep all new outputs separate and mark drafts until owner approval.
- Higgsfield website credits and API billing may differ; verify before generation.
- Keep `HF_CREDENTIALS` server-side only.
- Never claim an image was generated with Higgsfield if another model was used. If switching tools, obtain owner approval.
