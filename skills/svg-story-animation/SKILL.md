---
name: svg-story-animation
description: Turns a verified historical story or concept into a 60-second vertical hand-drawn SVG animation with a locked palette design sheet, shot list, and single-file 12 fps HTML player.
---

# 60-Second Hand-Drawn SVG Story Animation

Use this skill to create self-contained, zero-asset vertical (1080x1920) narrative animations built purely with code (SVG + HTML + Web Audio API).

## Gated Production Workflow

Pause for user sign-off at the end of each stage:

1. **Clarify scope:** Confirm topic, target duration (60s full or 10s test slice), captions-only vs. voiceover, and target channel niche.
2. **Fact-checked script:** Verify names, dates, and locations against primary/reliable sources with links. Drop unverified claims and label legends explicitly. Write ~150 words for 60s (~25 words for a 10s test) in concrete, drawable visual actions.
3. **Locked-palette design sheet (`design-sheet.html`):** Define original cast characters (front and side views, reusable `<symbol>` elements with separate head/arm/mouth groups), 3 backgrounds, and a locked 8-color hex palette (6 base + 2 accents) with subtle SVG turbulence paper grain. Never draw real living people or copyrighted characters.
4. **Shot list:** Plan 18 to 22 shots (2 to 4 seconds each; 3 to 5 shots for a 10s slice). Open with a close-up, specify framing, camera motion, and one animated element per shot.
5. **Single-file player (`animation.html`):**
   - 1080x1920 stage scaled cleanly inside a `#000000` viewport.
   - Deterministic 12 fps frame clock (83 ms step) computing all transforms strictly from frame index.
   - Animate only transform (translate/rotate/scale) and opacity; keep paper grain as a static overlay.
   - High-contrast mobile-safe captions (2-4 words at a time, bold outlined text positioned above social UI overlays).
   - Pure Web Audio API cut percussion initialized on user Play click; `R` key resets to frame 0.
