---
name: storyboard-beats
description: Builds a scene-by-scene script, tenth-of-a-second beat sheet, and keyframe approval sheet before rendering any deterministic video.
---

# Storyboard and Beat Sheet Workflow

Use this skill before animating or rendering a multi-scene video so layout, timing, and visual hierarchy are approved before spending render time.

## Steps

1. **Scene script (`script.md`):** Draft spoken lines or on-screen beats scene by scene (typically 4.5 to 6.5 seconds per scene), respecting your project's brand guidelines and safe mobile margins.
2. **Tenth-of-a-second beat sheet (`beats.md`):** Mark every meaningful visual event in tenths of a second (`0.0s`, `0.6s`, `1.8s`...) paired with its matching audio cue in `events.json`.
3. **Render one keyframe per scene:** Capture the busiest frame of each scene as a still image:
   `node tools/render.mjs <scene> --still <seconds>`
4. **Pause for human approval:** Present the keyframe stills with a one-line summary per scene and wait for explicit approval before rendering the full timeline.
