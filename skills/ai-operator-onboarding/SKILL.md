---
name: ai-operator-onboarding
description: >-
  Onboard any business onto Agentic Company: optional web wizard first, then
  interview Stages A–D, personalize virtual team + rules stubs + starter skills,
  pick week-1 recipes, and run Day-0 feedback. Use when the operator says
  onboard, set up the AI team, or after installing this plugin.
---

# Agentic Company — onboarding

**Docs in this plugin:** start with `docs/07_AUTONOMOUS_JOBS.md` (sell-itself jobs), then `00_WHAT_IT_DOES.md`, `05_INTEGRATIONS_SETUP.md`, `06_CASE_STUDY_ANDAFACIL.md`.  
**Project setup file to write:** `docs/AI_Operator_Setup.md` (create if missing).

**Positioning:** Autonomous weekly jobs (reviews→social, SEO→blog, price sync, go-live). Ecommerce-first; other industries OK. Does not OAuth vendors — walk `05_INTEGRATIONS_SETUP.md` for enabled modules. Lead with concrete job examples, not abstract philosophy.

## Web-first (recommended)

1. Serve the **plugin root**: `python3 -m http.server 8892` → `http://127.0.0.1:8892/onboarding/` (so `/docs` links resolve).
2. Flow: Welcome → use cases → ANDAFACIL examples → integrations → Stage A lite → week-1 modules → handoff prompt.
3. When they paste the handoff (or say web is done), merge into `docs/AI_Operator_Setup.md` and continue Stages B–D in chat.
4. For each enabled module, open the matching section of `docs/05_INTEGRATIONS_SETUP.md` and help them tick console steps (keys names only in setup doc).
5. If they refuse the browser: recommend it once, then run Stage A from `docs/01_Onboarding_Interview.md` after summarizing `00_WHAT_IT_DOES.md`.

## Privacy

Never put customer PII, credentials, revenues, or private docs into setup notes or feedback. Feedback may include: operator name, project name, industry, modules enabled, scores, short comments.

## Workflow

1. Web wizard **or** Stage A interview in chat.
2. Skim `docs/PLAYBOOK.md` + follow `docs/01_Onboarding_Interview.md`.
3. Complete Stages B → C → D conversationally (do not dump 40 questions).
4. Write `docs/AI_Operator_Setup.md` — no secrets.
5. Generate from templates:
   - Team roster (`docs/templates/team_roster_stub.md`) — only needed roles
   - Brand rule stub + claims stub if regulated
   - Skills index stub (3–5 starter skills)
   - Recurrent tasks from Stage C picks
   - Empty secrets file from `docs/templates/creds.env.example` → project `creds.env` (**empty keys only**)
6. Immediately run Day-0 feedback via skill `staged-feedback`.

## Do

- Personalize names, languages, channels from the interview
- Keep always-on rules thin; put heavy how-tos in skills
- Local demo before deploy
- Attribute work to the correct teammate category

## Do not

- Skip Day-0 feedback after setup
- Copy private data from another business into the new project
- Auto-publish social / email / deploys without approval gates
- Invent regulated claims
