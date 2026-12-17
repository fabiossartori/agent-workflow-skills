# Agent Workflow Skills

**Reusable, vendor-neutral `SKILL.md` workflow modules for coding agents (OpenAI Codex, Claude Code, Antigravity), backed by a zero-dependency CI linter and secret-leak validator.**

## Included Skills

| Skill | Purpose |
|---|---|
| `storyboard-beats` | Scene-by-scene script, tenth-of-a-second beat sheet, and keyframe approval workflow before rendering |
| `deterministic-motion-3d` | Pure `frame(t)` HTML/CSS + Three.js motion graphics discipline with closed-form spring physics |
| `render-and-qa-sheet` | Low-res preview, 0.4s timestamped visual QA contact sheet, exact-frame SFX muxing, and `ffprobe` validation |
| `video-style-deconstruction` | Quantitative video reverse-engineering separating reusable visual grammar from original content |
| `svg-story-animation` | Gated 60-second vertical hand-drawn SVG animation workflow (script -> design sheet -> shot list -> 12 fps HTML player) |
| `adversarial-code-review` | Red-team code and plan audit checklist for catching lookahead leaks, guardrail bypasses, and secret exposure |

## Installation

Copy any folder from `skills/` into your agent's skills directory:
- **OpenAI Codex / project-local:** `.agents/skills/<skill-name>/SKILL.md`
- **Claude Code:** `.claude/skills/<skill-name>/SKILL.md`
- **Antigravity:** `~/.gemini/config/skills/<skill-name>/SKILL.md`

## Validation & Catalog CLI

Validate all skills (frontmatter schema, kebab-case naming, heading presence, zero leaked secrets or hardcoded user paths):

```bash
python scripts/validate_skills.py skills --catalog
python -m unittest discover -s tests -v
```

## License

MIT License — see [LICENSE](LICENSE).
