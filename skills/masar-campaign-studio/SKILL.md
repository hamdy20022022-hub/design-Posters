---
name: masar-campaign-studio
description: End-to-end Masar pre-launch campaign planning and poster production, using the official Higgsfield visual references and original poster layout references.
---
# Masar Campaign Studio

## Source of truth
Read `.agents/design-context.md` first.
- The only approved poster backgrounds are the six images directly inside the root `backgrounds/` folder: `teaser-gateway.png`, `teaser-globe.png`, `teaser-road.png`, `compass-discovery.png`, `globe-discovery.png`, and `lighthouse-discovery.png`.
- Never load or export `backgrounds/generated/`, root-level `hf_*.png`, or older/source poster images as backgrounds.
- Keep the official logo and Arabic copy as separate editable layers.

## Campaign objective
Promote the upcoming Masar platform before public website launch. Create curiosity, questions, anticipation and a gradual product reveal. Do not produce generic landscape, heritage or destination showcase campaigns.

## Locked visual language
Use only the six approved backgrounds. Finished posters must retain a consistent Masar identity: emerald/leaf-green and white palette, centered official white logo, bold Readex Pro Arabic headline, smaller support copy, and centered website footer. Use full-bleed imagery with no decorative frame, no generated Arabic text and no generated logo.

## Production workflow
1. Review the six approved backgrounds in the root `backgrounds/` folder and select the one that best serves the asset message.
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
