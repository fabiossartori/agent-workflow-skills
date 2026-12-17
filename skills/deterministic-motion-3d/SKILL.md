---
name: deterministic-motion-3d
description: Builds reproducible HTML/CSS and Three.js motion graphics using pure frame(t) functions, closed-form spring physics, and studio lighting.
---

# Deterministic Motion Graphics and 3D (`window.SCENE.frame(t)`)

Follow these rules whenever authoring programmable motion graphics or 3D web scenes intended for headless frame-by-frame video export.

## Core Rules

1. **Pure time contract:** Expose `window.SCENE = { duration, fps, width, height, frame(t) }` and set `window.READY = true` once fonts, meshes, and textures are loaded.
2. **Analytical motion only:** Use deterministic helpers (`spring`, `easeOutExpo`, `clamp`, `lerp`, seeded `rng`, `noise`, `stagger`).
3. **Forbid non-deterministic clocks:** Never drive animation state from `Date.now()`, `performance.now()`, `setTimeout`, `setInterval`, `requestAnimationFrame`, or unseeded `Math.random()`.
4. **3D + crisp UI layering:** Render 3D objects in WebGL2 (`MeshPhysicalMaterial` with key/fill/rim studio lighting and soft contact shadows) while keeping typography sharp in HTML/CSS above the canvas.
5. **Test slice first:** Build a 3 to 5 second vertical slice, render three stills (start, middle, end), and validate visual composition before animating the full sequence.
