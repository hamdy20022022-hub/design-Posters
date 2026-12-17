---
name: masar-campaign-studio
description: End-to-end Masar pre-launch campaign planning and poster production, using the official Higgsfield visual references and original poster layout references.
---
# Masar Campaign Studio

## Source of truth
Read `.agents/design-context.md`, `docs/higgsfield-style-guide.md`, and `skills/masar-launch-poster/SKILL.md` first.
- Four root-level Higgsfield PNGs define the canonical AI image style.
- Four original JPGs in `مجلد جديد/` define the finished poster layout and brand hierarchy.
Never modify either reference set.

## Campaign objective
Promote the upcoming Masar platform before public website launch. Create curiosity, questions, anticipation and a gradual product reveal. Do not produce generic landscape, heritage or destination showcase campaigns.

## Locked visual language
New generated image layers must match the eight approved Higgsfield poster references in lighting, color grading, contrast, realism, texture, depth, camera language and finish. Finished posters must retain the original Masar system: emerald/leaf-green and white palette, centered official white logo, bold centered Readex Pro Arabic headline, smaller support copy, restrained white map/route/pin motifs, composition devices from the originals, and centered website pill between white footer rules. No decorative frame, generated Arabic text or generated logo.

## Production workflow
1. Inspect all four Higgsfield PNG references and all four original poster references.
2. Define one marketing job, audience response and focal idea per asset.
3. Write concise Arabic teaser copy; verify every product claim.
4. Generate clean photo layers in Higgsfield using the canonical prompt guide and attached reference images where supported.
5. Compose editable SVG/HTML/Canvas layers for image masks, text, pins, official logo and footer.
6. Adapt formats without stretching.
7. QA visual similarity, Arabic RTL, logo integrity, contrast, safe areas and dimensions.
8. Keep every asset as draft until owner approval.

## Technical boundaries
- Browser Canvas remains usable without API credentials.
- Higgsfield calls run only through `api/generate-image.js`; credentials stay in `HF_CREDENTIALS` server environment.
- GitHub Pages is static and cannot execute the API route. Use Vercel or another serverless host for direct generation.
- Higgsfield website credits/subscription and API billing may be separate; verify current account/API balance.
- Preserve all original reference assets unchanged.
