---
name: video-style-deconstruction
description: Deconstructs a reference video quantitatively (cuts, cadence, hex palette, accents, LUFS, BPM) and extracts reusable visual grammar without copying original content.
---

# Quantitative Video Style Deconstruction

Translate any reference video into measurable visual and rhythmic rules so agents can learn its **grammar** without copying someone else's **content**.

## Steps

1. **Measure numbers first:** Run a video metrics extractor (`python tools/analyze_video.py reference.mp4`) to capture duration, resolution, FPS, scene-cut timestamps, cuts/sec cadence, dominant hex palette, saturated accent colors, integrated loudness (LUFS), and estimated BPM.
2. **Slice contact sheets:**
   - Overview sheets at 4 fps: `ffmpeg -y -i reference.mp4 -vf "fps=4,scale=360:-1,tile=6x5" -q:v 3 sheet_%02d.jpg`
   - Full-frame transition strips around each detected cut (`T - 0.5s`) so fast motion transitions are never missed.
3. **Document `ANALYSIS.md` with explicit measurements:**
   - **Color grammar:** hex palette, dark vs. light polarity, accent frequency.
   - **Typography hierarchy:** font family class, casing, size ratios, screen safe-zone placement, and entrance motion.
   - **Editing cadence:** cuts per second, longest shot, alignment to musical beat.
   - **Camera & lighting:** framing mix, movement style, lighting contrast.
4. **Separate grammar from content:**
   - **Keep grammar:** pacing, shot transitions, text hierarchy, camera movement, and lighting structure.
   - **Never copy content:** logos, brand colors, copyrighted audio, likenesses, scripts, or original footage.
5. **Golden rule:** Copy the grammar, never the content.
