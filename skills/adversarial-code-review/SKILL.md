---
name: adversarial-code-review
description: Red-team code and plan review checklist for catching silent assumptions, lookahead leaks, guardrail bypasses, secret exposure, and over-engineering before shipping.
---

# Adversarial Code and Plan Review

Invoke this skill before merging sensitive code, publishing an open-source release, or executing high-impact changes.

## Review Checklist

1. **Assume failure first:** Ask "how does this break silently in production?" before checking happy-path behavior.
2. **Boundary & guardrail audit:** Verify that security or safety constraints are enforced in code/hooks rather than relying solely on prompt instructions.
3. **Secret & local-path scan:** Check every changed file for hardcoded credentials, `.env` references, internal IDs, or machine-specific absolute home directory paths.
4. **Determinism & reproducibility:** Flag unseeded randomness, timezone assumptions, clock-dependent tests, and data-leakage / lookahead bugs.
5. **Minimal diff discipline:** Reject speculative abstractions and unused scaffolding; require at least one targeted regression test proving every non-trivial fix.

## Output Format

Report findings ordered by severity (`CRITICAL`, `HIGH`, `MEDIUM`, `LOW`) with file paths, exact reproduction steps, and concrete minimal patches.
