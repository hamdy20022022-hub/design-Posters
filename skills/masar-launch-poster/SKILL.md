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
- **Primary Higgsfield style references:** exactly the eight Masar poster artworks generated with Higgsfield. Do not substitute the four older/source posters or the separate four root-level PNGs. Their exact repository paths must be registered in the campaign asset index; do not guess membership from filenames.
- **Secondary brand/layout references:** four original JPGs in `مجلد جديد/` may be consulted only for logo, Arabic type hierarchy and footer details; they are not the visual style authority.
- **Finished poster/brand references:** four original JPGs in `مجلد جديد/`. They govern logo placement, typography, hierarchy, green campaign identity, route/pin language and footer.
- **Official logo:** `campaign-ready/official-logo-white.png`, composited as a separate layer.

## Style lock
Match the Higgsfield references for image lighting, color grade, contrast, realism, texture, depth, camera language and polish. Match the original posters for the finished layout: emerald/leaf-green system, centered official white logo, bold centered white Arabic headline in Readex Pro, smaller support copy, restrained line-art/map/route/pins, and centered website pill between thin white footer rules. Use dry-brush photo masks only where the selected original composition uses them. No decorative frame.
Do not generate Arabic copy, logo, watermark, fake UI or readable signs inside the image model. Compose all text and the official logo separately as editable layers.

## Higgsfield workflow
1. Inspect all four root Higgsfield PNG references and the closest original poster reference.
2. Write one focused concept and one clear focal subject.
3. Attach the closest Higgsfield reference image(s) in the Higgsfield UI/API workflow when supported; the prompt alone is not a substitute for reference images.
4. Use the stable prompt template and negative instructions in `docs/higgsfield-style-guide.md`.
5. Generate a clean image layer with negative space for logo, Arabic headline, support copy and footer.
6. Generate portrait 4:5 by default; adapt each output ratio by recomposition, never stretching.
7. Compare the output against the references and reject style drift.
8. Save original output and prompt/model/date/reference metadata in a campaign-specific folder.
9. Compose Arabic typography, official logo and footer in editable SVG/HTML/Canvas; run RTL, spelling, contrast, logo and layout QA.

## Pre-launch campaign architecture
1. Teaser: hint at an upcoming discovery experience without revealing everything.
2. Curiosity: ask what the audience may be missing or how trip discovery could feel easier.
3. Need: hint at organizing discovery/planning in one place, but only state verified capabilities.
4. Product hint: use an actual approved screenshot; never fabricate a UI.
5. Countdown/reveal: only when the owner authorizes timing.

## Production and safety
- Preserve the four original JPGs and four Higgsfield reference PNGs unchanged.
- Keep all new outputs separate and mark drafts until owner approval.
- Higgsfield website credits and API billing may differ; verify before generation.
- Keep `HF_CREDENTIALS` server-side only.
- Never claim an image was generated with Higgsfield if another model was used. If switching tools, obtain owner approval.
