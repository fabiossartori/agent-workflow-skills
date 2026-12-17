---
name: render-and-qa-sheet
description: Renders a fast preview, builds a 0.4s timestamped visual QA contact sheet, muxes frame-accurate SFX, and validates the final MP4 with ffprobe.
---

# Render, Contact-Sheet QA, and Audio Verification

Use this skill after a deterministic scene is built to catch visual regressions before final HD export.

## Pipeline

1. **Fast low-res preview:**
   `node tools/render.mjs <scene> --scale 0.5 --fps 30`
2. **Generate visual QA contact sheet (1 frame every 0.4s):**
   `node tools/contact-sheet.mjs output/<scene>/preview.mp4`
3. **Mandatory visual inspection:** Inspect the generated contact sheet image to verify there is no text clipping, overlap, low contrast, blank frames, or awkward pacing. Fix any defect before HD export.
4. **Final HD render:**
   `node tools/render.mjs <scene> --fps 30` *(or `--fps 60` for ultra-fluid motion)*
5. **Exact-frame SFX & optional voiceover mux:**
   `python tools/sfx.py --video output/<scene>/final.mp4 --events scenes/<scene>/events.json --output output/<scene>/final_audio.mp4 [--voice voice.wav]`
6. **Technical verification:** Confirm final duration, resolution, frame rate, and audio stream integrity via `ffprobe`.
