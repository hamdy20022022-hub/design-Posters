# Masar × Higgsfield — Official Visual Style & Prompt Playbook

**Status:** canonical production guide  
**Applies to:** every new Masar campaign image generated with Higgsfield, by any operator or ChatGPT account.  
**Language:** prompt instructions may be English for model reliability; all campaign copy is composed separately in Arabic.

## 1. Source-of-truth hierarchy

**The canonical visual reference set is exactly the eight Masar poster artworks whose images were generated with Higgsfield.** These eight poster images — not the four older original/source posters and not the separate four PNG images previously mentioned in this guide — define the campaign's visual style. Do not substitute, blend, or rank those excluded groups as the primary style reference.

The repository paths for the eight approved Higgsfield poster artworks must be explicitly mapped in the campaign asset index before anyone performs reference-guided generation. Until that mapping is complete, do not assume that similarly named root-level files are members of the eight-image set. The earlier four `hf_20261217_...` PNGs are **not** the canonical eight and must not be used as their replacement.

The four original/source posters remain secondary brand-layout material only where necessary to preserve official logo, Arabic copy hierarchy, and footer behavior; they are not the style reference.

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

- [ ] Visually compared with all eight approved Higgsfield poster assets.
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
