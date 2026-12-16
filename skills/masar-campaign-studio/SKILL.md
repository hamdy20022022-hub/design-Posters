---
name: masar-campaign-studio
description: End-to-end pre-launch teaser campaign planning and code-based poster production for Masar, strictly following the four original poster references.
---
# Masar Campaign Studio

## Source of truth
Read `.agents/design-context.md` and `skills/masar-launch-poster/SKILL.md` first. The four original JPGs in `مجلد جديد/` are the binding visual references. The old general tourism art direction in earlier drafts is superseded.

## Campaign objective
Promote the upcoming Masar platform before public website launch. Create curiosity, questions, anticipation and a gradual product reveal. Do not produce generic landscape, heritage or destination showcase campaigns.

## Locked visual language
Green gradient, centered official white logo, bold centered white Arabic headline, smaller supporting copy, rough white brush photo cutouts, map/route/pins, tilted smartphone, magnifying-glass image detail, and centered website pill between white footer rules. Use only composition devices present in the four original designs. Do not invent a new palette, type system or aesthetic.

## Production workflow
1. Inspect all four originals and the current official logo.
2. Define one marketing job and audience response per asset.
3. Write concise Arabic teaser copy; verify every product claim.
4. Generate photo layers with the original posters as image references.
5. Compose editable Canvas/SVG/HTML layers for image masks, text, pins, logo and footer.
6. Adapt formats without stretching.
7. QA visual similarity, Arabic RTL, logo integrity, contrast, safe areas and dimensions.
8. Keep every asset as draft until owner approval.

## Technical boundaries
- Browser Canvas remains usable without API credentials.
- Higgsfield calls run only through `api/generate-image.js`; credentials stay in `HF_CREDENTIALS` server environment.
- GitHub Pages is static and cannot execute the API route. Use Vercel or another serverless host for direct generation.
- Higgsfield API billing is separate from website subscription/credits.
- Preserve all original poster files and legacy logo references unchanged; final exports use the current official logo separately.
