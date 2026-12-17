# Masar × Higgsfield — Official Visual Style & Prompt Playbook

**Status:** canonical production guide  
**Applies to:** every new Masar campaign image generated with Higgsfield, by any operator or ChatGPT account.  
**Language:** prompt instructions may be English for model reliability; all campaign copy is composed separately in Arabic.

## 1. Source-of-truth hierarchy

Use these references together; they serve different jobs:

1. **Primary AI-image style references:** the four Higgsfield-generated PNG assets at the repository root:
   - `hf_20261217_091319_706cb6e9228df589a48c05948dd8d78a6c1095271f9587fddde9e7223a8ef7d1_0e42e746-0433-4db6-9943-45324b496848.png`
   - `hf_20261217_092017_7912206f994d0fd407f75e0d1892b650cd6294fc4e1eeee1d855be92e4f07506_ad2c273c-9253-49ff-9a10-a9c6cb46d806.png`
   - `hf_20261217_092424_95d61424478cabf05256ef40a898123214a20a9492eb11002498eb1e1eed13a6_7591f5ae-9402-42d0-bd96-23453f06c590.png`
   - `hf_20261217_092642_4d46b698-d44c-450f-9baa-f17c42d8155f.6c82daaa24a3a77e01a567ef61c0a446fc804849318226d08aa1515949439d2d.png`
2. **Primary finished-poster layout references:** the four untouched original JPGs in `مجلد جديد/`. They define brand hierarchy, typography, logo placement, footer, and poster composition.
3. **Existing campaign implementations:** `campaign/posters/` and `backgrounds/`. These are working compositions/assets, not permission to drift from the references.

If there is any conflict: preserve the brand/layout rules from the original posters, and match the visual treatment, image mood, rendering quality, and art direction of the four Higgsfield PNG references for newly generated image layers. Never treat an older generic tourism look as the source of truth.

## 2. Style lock — what every new image must feel like

Before writing a prompt, open and visually inspect all four Higgsfield PNG references. Identify the recurring visual DNA (lighting, color grade, contrast, texture, camera language, realism level, subject scale, depth, atmosphere, and negative space). Keep those characteristics consistent across the campaign. Do not infer details from filenames.

Brand system inherited from the finished posters:
- Emerald/leaf-green family, with a rich deeper green supporting field; white is the main contrast color, pale/mint green is a restrained accent.
- Official white Masar logo is a separate compositing asset, never redrawn or generated.
- Arabic headline and supporting copy are separate editable layers, set in **Readex Pro**. Use bold, legible Arabic display typography.
- Footer URL is a separate layer, centered in a light-green rounded pill with fine white horizontal rules.
- White route paths, location pins, map motifs and small line-art accents are used sparingly where they support the concept.
- Photo fragments may use irregular white dry-brush masks when the chosen composition calls for collage.
- No decorative frame around the poster. No random borders.

## 3. Image-generation workflow in Higgsfield

1. Read this guide, `.agents/design-context.md`, and `skills/masar-launch-poster/SKILL.md`.
2. Open all four Higgsfield reference PNGs and the relevant original poster. Choose the closest visual reference for the new concept; use more than one only when it improves consistency.
3. Generate the **image layer / visual scene**, not the finished text poster. Keep clear negative space where the logo, Arabic headline, supporting line and footer will be composed later.
4. In Higgsfield, attach the chosen repository reference image(s) as visual references when the selected model/workflow supports references. Do not assume a text-only prompt can reproduce a reference precisely.
5. Keep the subject and composition specific to the campaign message. For a magnifying-glass concept, the lens must reveal a compelling, photographic detail from a real-feeling Yemeni urban/place environment; it must not become a generic tourism landscape.
6. Generate portrait 4:5 as the master unless the asset brief specifies another format. Compose with safe negative space; never stretch a finished image to another ratio.
7. Review against the four reference images side by side. Regenerate if palette, light, realism, texture, lens/material rendering, depth, or composition visibly drifts.
8. Save the generated original, prompt, model, aspect ratio, date, and reference filenames together. Do not overwrite an earlier approved reference.
9. Compose Arabic text, logo, route/pins and URL in editable SVG/HTML/Canvas layers. Export the finished poster only after visual and Arabic QA.

## 4. Reusable Higgsfield prompt template

Replace only the bracketed brief-specific fields. Keep the style paragraph stable:

> Create a premium campaign image layer for Masar, a Yemeni discovery and trip-planning brand. Concept: [ONE CLEAR VISUAL IDEA]. Main subject: [SPECIFIC SUBJECT AND ACTION]. Setting: [SPECIFIC, BELIEVABLE YEMENI CONTEXT; do not invent named landmarks]. Composition: [SUBJECT PLACEMENT], with generous clean negative space at [TOP / LOWER THIRD / FOOTER] for later Arabic typography and brand overlays.  
>
> Match the attached Masar Higgsfield reference images as the visual style authority: preserve their recurring color grading, lighting character, contrast, realism, image texture, depth, atmosphere, camera treatment and premium art direction. Match the campaign's emerald/leaf-green and white visual world where visible; keep the image coherent with the original Masar poster family. The result must look like another image from the same carefully art-directed campaign, not a new unrelated concept.  
>
> Create a clean, high-quality photographic/photorealistic image with deliberate focal hierarchy and polished visual storytelling. [CONCEPT-SPECIFIC DETAILS]. Portrait 4:5 composition, subject fully inside frame, enough breathing room for later layout.

**Negative instructions (append to every prompt):**

> No text, no letters, no Arabic calligraphy, no typography, no captions, no watermark, no generated logo, no fake interface, no fabricated signs or readable writing, no poster border or frame, no unrelated palette, no generic stock-tourism look, no random collage, no visual clutter, no extra fingers or malformed objects, no distorted lens geometry. Do not place important subject matter in the reserved text-safe areas.

## 5. Example: magnifying-glass discovery concept

> A striking oversized precision magnifying glass is the clear hero object, angled diagonally across the composition. Inside the circular lens, reveal a richly detailed, photorealistic fragment of an intriguing Yemeni urban environment — a distinctive architectural texture, narrow old-city passage, crafted doorway, or lively street detail — with the area outside the lens subtly less emphasized. The lens magnification must be optically convincing, with realistic glass reflections, edge distortion and a crisp enlarged focal detail. Keep the scene mysterious and discovery-led rather than presenting a broad scenic panorama. Match the attached Masar Higgsfield campaign references in lighting, color grade, contrast, realism, depth and premium art direction. Reserve clear space for the separately composed white Masar logo above and bold Arabic campaign copy in the lower third, plus the website footer. No text, no logo, no frame.

## 6. Consistency checklist (must pass before accepting an image)

- [ ] Visually compared with all four Higgsfield PNG reference assets.
- [ ] Same campaign-level lighting, grade, realism, contrast, texture and finish.
- [ ] Emerald/leaf-green and white world remains compatible with the Masar poster system.
- [ ] One clear focal idea; no generic tourism stock aesthetic.
- [ ] No generated Arabic text, logo, watermark, fake UI or border/frame.
- [ ] Clear safe areas for separate logo, Arabic copy and footer.
- [ ] Correct aspect ratio and no stretching.
- [ ] Prompt and generation metadata saved with the output.
- [ ] Final Arabic copy, logo integrity, footer and visual hierarchy checked after composition.

## 7. Important operational notes

- Higgsfield website credits/subscription and API billing/credentials may be separate. Check the current generation route and billing before promising generation.
- Keep `HF_CREDENTIALS` server-side only. Never expose credentials in browser code, prompts, repository files or chat.
- If Higgsfield is unavailable or out of credits, do not silently substitute another image model while claiming it was Higgsfield. Keep the same written style guide and obtain owner approval before switching tools.
- These four root PNGs are reference assets. Preserve them unchanged. New generations belong in a clearly named campaign asset folder and must not replace the references.
