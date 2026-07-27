# Agentic Company — Playbook

**Version:** 1.0.0 · **Audience:** any business adopting Cursor-led AI operators  
**Privacy:** no customer names, SKUs, prices, or private credentials — only reusable patterns.

This plugin packages the operating system: rules + skills + recipes. Use this doc for philosophy; use skills for execution.

---

## 1. What you are building

An **operator system**: not a single chatbot, but a small virtual company inside your project.

| Layer | What it is | Why it matters |
|-------|------------|----------------|
| **Team members** | Named AI roles with ownership | Stops “everyone does everything”; enables handoffs |
| **Memory / context** | Compact persona + do-not lists per member | Voice and judgment stay consistent across sessions |
| **Rules** | Always-on policies (safety, brand, cost, deploy) | Guardrails without pasting a novel every prompt |
| **Skills / playbooks** | Step-by-step how-tos loaded on demand | Heavy workflows stay discoverable, not always in context |
| **Activity log** | Who did what, when, cost | Accountability + efficiency |
| **Learning store** | Operator likes/dislikes → durable JSON/DB | Quality improves without re-teaching in chat |
| **Feedback loop** | Day 0 / 2 / 3 / 7 surveys | Improves this system for the next business |

---

## 2. Core principles (non-negotiable)

1. **Who ≠ How** — Teammate = owner. Skill = procedure. Log both.
2. **Human approval** for irreversible or public actions — publish, deploy, paid spend, live customer messages.
3. **Local demo before live** — show a local URL / preview; wait for “ship it.”
4. **One source of truth per domain** — prices, brand copy, product names; propagate in the same turn.
5. **Merge, don’t overwrite** — CRM / chatbots must not clobber operator-entered identity.
6. **Cost gates** — ask before paid cloud/API spend; always include a USD estimate.
7. **Teach the store, not only the chat** — feedback must persist.
8. **No invented compliance claims** — regulated industries: stick to approved wording.
9. **Version everything shippable** — bump version + changelog when behavior changes.
10. **Clean up test data** — delete probe rows the same turn.

---

## 3. Example AI team (adapt names & focus)

Categories matter more than stylized names. See rule `agentic-team` and template `templates/team_roster_stub.md`.

### Example handoff — blog / public article

1. marketing → `draft`
2. buyer → `buyer_review` (when audience is family/caregiver)
3. voice → `proofread`
4. marketing → `revise`
5. human / strategy → `approve` (optional)
6. marketing → `publish`

Always share a **`workflow_id`** across steps.

---

## 4. Member memory (required pattern)

Before acting *as* a teammate, load their profile once per session:

| Field | Purpose |
|-------|---------|
| **Role & ownership** | What they may claim |
| **Voice** | Tone, reading level, language |
| **Knows** | Domain facts they should reuse |
| **Do not** | Hard bans |
| **Compact context** | Default injection — short, cache-friendly |
| **Full context** | Only for heavy deliverables |

Prepend persona **once** at the top of a Task prompt; keep it byte-identical within a session.

---

## 5. Rules vs skills

| Kind | When loaded | In this plugin |
|------|-------------|----------------|
| **Always-on rules** | Every session | `rules/*.mdc` |
| **Skills** | On intent | `skills/*/SKILL.md` |
| **Recipes / docs** | Linked from skills | `docs/02_Task_Recipes.md` |

Keep a project `SKILLS_INDEX.md` as you grow beyond the starters.

---

## 6. Personalization

Run skill `ai-operator-onboarding` → interview in `01_Onboarding_Interview.md` → write `AI_Operator_Setup.md` → Day-0 feedback.

## 7. Success metrics (first 7 days)

| Day | Expect |
|-----|--------|
| 0 | Interview done; roster + rules stubs + feedback schedule |
| 2 | First real task completed with approval |
| 3 | Feedback tags used at least once |
| 7 | Recurring cadence running; operator can name who owns what |

---

## Related files

- [`00_WHAT_IT_DOES.md`](00_WHAT_IT_DOES.md) — use cases & scope  
- [`05_INTEGRATIONS_SETUP.md`](05_INTEGRATIONS_SETUP.md) — vendor console checklists + links  
- [`06_CASE_STUDY_ANDAFACIL.md`](06_CASE_STUDY_ANDAFACIL.md) — ecommerce reference + screenshots  
- [`01_Onboarding_Interview.md`](01_Onboarding_Interview.md)  
- [`02_Task_Recipes.md`](02_Task_Recipes.md)  
- [`03_Stack_Catalog.md`](03_Stack_Catalog.md)  
- [`04_Feedback_Loop.md`](04_Feedback_Loop.md)  
- [`templates/`](templates/)
