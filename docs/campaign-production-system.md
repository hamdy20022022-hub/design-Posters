# Masar Campaign Production System

The campaign is the production unit, not an isolated poster.

## Pipeline
Brief → Brand lock → Campaign strategy → Content sequence → Creative directions → Image production → Layout/compositing → Format adaptation → QA → Approval → Export.

## Suggested campaign folder
campaigns/2026-launch/
- campaign-brief.md
- strategy.md
- content-calendar.csv
- copy-deck.md
- creative-directions.md
- prompts/
- assets/source/ and assets/working/
- exports/instagram-square/, instagram-portrait/, stories/, landscape/
- QA/report.md
- manifest.json

## Launch sequence
1. Teaser: create curiosity.
2. Insight: show the discovery or trip-planning gap.
3. Reveal: introduce Masar and its promise.
4. Value: explain verified benefits.
5. Destination inspiration: show Yemen's diversity.
6. Product proof: use genuine product screens or verified features.
7. CTA: direct users to the official Masar website.
8. Reminder: reinforce the message with a fresh visual angle.

Never claim features not verified in the live product.

## Visual identity
- Deep green #174d43; Masar green #2c806b; sand gold #d79a55; ivory #fbfaf5.
- Arabic-first RTL layout.
- Use the official logo from the Masar repository.
- Four original posters are visual references only; never replace source originals in place.

## Formats
| Format | Dimensions | Use |
|---|---:|---|
| Square | 1080 × 1080 | Feed |
| Portrait | 1080 × 1350 | Feed |
| Story | 1080 × 1920 | Stories/Reels cover |
| Landscape | 1920 × 1080 | Website/video |

Each ratio needs deliberate re-layout and safe-area checks.

## Typography and image production
Generate/source the visual scene without relying on an image model for final Arabic text. Add Arabic typography, CTA, and exact official logo in a deterministic compositing step. This protects spelling, legibility, and logo accuracy.

## Quality gate
A deliverable is not approved unless the logo is official and undistorted; Arabic is proofread and RTL-correct; dimensions and safe zones pass; contrast is clear; visual matches campaign and brand; claims are verified; and source/editable production record exists.

## Implementation boundary
The browser studio currently provides template-based PNG output. This is not an AI image-generation backend. True generative imagery requires a configured provider or connected generation service. Keep credentials out of source code and use secure server-side secrets. Template-only mode must remain functional.
