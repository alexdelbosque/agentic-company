# Feedback loop — usefulness surveys

Collect structured feedback from the **operator** at fixed stages. Sending to the playbook author is **optional** but recommended if they want the system improved.

## Destinations (optional)

Configure in `AI_Operator_Setup.md` or env:

| Variable / field | Default (author loop) |
|------------------|------------------------|
| `ONBOARDING_FEEDBACK_EMAIL` | alejandro@garciadelbosque.com |
| `ONBOARDING_FEEDBACK_WHATSAPP` | +1 650 387 0163 (`https://wa.me/16503870163`) |

If unset and the operator opts in, use the defaults above. If they opt out, save the report under `docs/feedback/` only.

Prefer **email** when available; otherwise WhatsApp with the same structured text; otherwise **show the report** for manual forward.

## Stages

| Stage | When | Focus |
|-------|------|--------|
| **day0** | Immediately after onboarding + initial setup | Clarity, fit, overwhelm |
| **day2** | ~48 hours later | First real task, blockers, time saved |
| **day3** | ~72 hours later | Learning / approval UX; trust |
| **day7** | ~1 week later | Recommend? Keep / pause modules |

Do **not** skip Day 0 when the operator wants the feedback loop.

## What you may include

- Operator name (as they gave it)
- Project / business name
- Industry (high level)
- Country / language (high level)
- Modules enabled (labels only)
- Stage id + scores + short comments
- Agent’s 2–3 line context (what was set up)

## What you must never include

- Customer names, phones, emails, order IDs
- API keys, passwords, tokens
- Revenue, bank, tax IDs
- Private document contents
- Internal URLs that expose secrets

## Survey questions

### Day 0 — After setup

1. Setup clarity (1–5)
2. Fit of team roles (1–5)
3. Overwhelm (1–5; 5 = perfect amount)
4. Most valuable idea so far
5. Biggest worry
6. Anything confusing to rename or drop?

### Day 2 — First work

1. Completed a real task? (yes/no + which recipe)
2. Usefulness so far (1–5)
3. Hours saved or wasted (rough)
4. Biggest blocker
5. One change that would help tomorrow

### Day 3 — Quality loops

1. Used 👍/👎 or approval pipeline? (yes/no)
2. Trust in AI recommendations (1–5)
3. Brand voice feel (1–5)
4. Would you let it draft customer email / social without you? (never / with review / sometimes auto)
5. Notes

### Day 7 — Keep / kill / next

1. Overall usefulness (1–5)
2. Recommend to a peer? (yes / maybe / no)
3. Modules to **keep**
4. Modules to **pause**
5. Next month priority
6. Open feedback

## Report template

Use [`templates/feedback_report.md`](templates/feedback_report.md). Save as:

`docs/feedback/FEEDBACK_<stage>_<YYYY-MM-DD>.md`
