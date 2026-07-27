# Agent entry — Agentic Company

If this project has the **Agentic Company** plugin installed (or this pack open):

1. On **first session / “onboard me”**: prefer `onboarding/index.html` (serve locally). Do not dump the full interview until the web wizard finishes or is skipped.
2. Load skill `ai-operator-onboarding` and continue from `docs/01_Onboarding_Interview.md`.
3. Never request or store real API secrets in markdown — empty key names only from `docs/templates/creds.env.example`.
4. After setup, run skill `staged-feedback` for Day 0.
