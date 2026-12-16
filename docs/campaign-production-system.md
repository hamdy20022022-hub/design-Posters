# Masar Campaign Production System

## Campaign purpose
Produce a pre-launch teaser campaign for Masar BEFORE public website launch. The objective is curiosity and anticipation, not general destination promotion.

## Visual source of truth
The four original JPGs in `مجلد جديد/` are binding style references. See `.agents/design-context.md` and `skills/masar-launch-poster/SKILL.md`. Preserve their green gradient, centered white logo, bold white Arabic type, rough white brush photo cutouts, map/route/pins, smartphone mockup, magnifier, and bottom URL pill. Do not invent a new aesthetic or overwrite originals.

## Campaign sequence
1. Teaser: "شيء جديد يقترب..."
2. Curiosity: ask a question that invites audience participation.
3. Need: hint at easier discovery/planning without unverified feature claims.
4. Product hint: use only a real approved product screenshot.
5. Countdown/reveal: only after launch timing is approved.

## Code-first poster pipeline
- Editable Canvas composition for text, route graphics, pins, brush masks, device frames and footer.
- AI-generated image layers remain separate inputs, never final poster files.
- Arabic copy and official logo are overlaid by code to protect spelling and logo integrity.
- Formats: square 1080×1080, portrait 1080×1350, story 1080×1920, wide 1920×1080; each is re-laid out, not stretched.
- Original JPGs are references only; source files remain untouched.

## AI generation
The studio API route uses the official Higgsfield API server-side. Keep `HF_CREDENTIALS` only in hosting environment variables. Browser code must never receive credentials. Higgsfield API billing is separate from a standard Higgsfield website subscription. Use reference-guided edit generation with original poster images as `image_urls`. Confirm model schema and pricing before enabling paid generation.

## QA
Check visual similarity to references, official logo integrity, Arabic RTL and spelling, safe areas, contrast, image source, product claims, aspect ratio, file integrity and editable source. Keep all outputs as drafts until owner approval.
