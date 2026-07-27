# Onboarding interview — personalize Agentic Company

**Agent instructions:** Ask in stages (don’t dump 40 questions). Save answers to `docs/AI_Operator_Setup.md`. Never store passwords or API keys in that file — only *which* integrations exist.

After Stage A, create the roster + rules stubs. After Stage B, create task recipes. After Stage C, schedule the feedback loop.

---

## Stage A — Business identity (10–15 min)

1. **Your name** and preferred contact (email / WhatsApp) for optional playbook feedback only.
2. **Business / project name** (public brand spelling).
3. **One-sentence mission** — who you help and how.
4. **Primary markets** (countries / languages).
5. **Industry** and any **regulated claims** (health, finance, legal, kids, alcohol, …).
6. **Main offer** — products, services, or both? Rough catalog size.
7. **Sales channels** — website, marketplaces, WhatsApp, retail, B2B, other.
8. **Brand colors** (hex if known) + logo files location.
9. **Tone** — warm / clinical / playful / premium / senior-friendly / etc.
10. **Audience personas** — e.g. end user, family buyer, clinician, distributor (pick 1–3).

### Agent outputs from Stage A

- [ ] Team roster (only needed categories)
- [ ] Brand-book rule stub
- [ ] Compliance / claims rule stub (if regulated)
- [ ] Folder map proposal

---

## Stage B — Systems & tools (10 min)

For each, answer: **Have / Want / Skip**

| Area | Examples |
|------|----------|
| Store / CMS | WooCommerce, Shopify, custom, WordPress |
| CRM / chat | ManyChat, HubSpot, Intercom, WhatsApp API |
| Analytics | GA4, Search Console, ads platforms |
| Payments | Stripe, Mercado Pago, PayPal, … |
| Email send | SMTP, ESP, WordPress mail |
| Social publish | Meta Graph, LinkedIn, X, TikTok, YouTube |
| Reviews | Google Business, marketplaces, in-house survey |
| Design / images | OpenAI Images, local Flux, Canva, stock |
| Short links / QR | YOURLS, Bitly, … |
| Operator dashboard | Flask / Next / none yet |
| Backups | Postgres dumps, CSV exports, cloud |

Also ask:

11. **Budget comfort** for AI APIs per month (rough).
12. **Cost gate** threshold (recommended default: **$0** — ask before any cloud/API spend + USD estimate).
13. **Who approves** public posts / deploys / live customer emails (you only / you + partner).

### Agent outputs from Stage B

- [ ] Integrations checklist with priority order
- [ ] Secrets inventory *names only* (e.g. `OPENAI_API_KEY` present?)
- [ ] Starter skills list (3–5)

---

## Stage C — Cadence & ownership (10 min)

14. Which **recurring** jobs do you want in week 1?

Suggested menu (pick / adapt):

| Job | Default owner | Cadence |
|-----|---------------|---------|
| SEO health + 3 recommendations | marketing | Weekly |
| Blog draft → proof → publish | marketing → voice → marketing | Daily or 2–3×/week |
| Review crawl → social packs | marketing (+ design) | Weekly |
| Personalized email review + learning | marketing / product | Weekly |
| Social creatives review (👍/👎) | marketing + design | After each batch |
| Code / site health | tech | Weekly |
| CRM / chat sync | marketing + tech | Weekly |
| Backups + version journal | tech | Daily |
| Partner / outreach batch | bizdev | Weekly or monthly |

15. **Working hours** / timezone for commercial emails.
16. Prefer **local preview** always before deploy? (recommended: yes)
17. Confirm **feedback schedule** to playbook author: Day 0, +2, +3, +7 (optional but recommended).

### Agent outputs from Stage C

- [ ] Recurrent tasks list in setup doc
- [ ] Feedback reminders scheduled
- [ ] Day-0 feedback survey completed → send/show report (`04_Feedback_Loop.md`)

---

## Stage D — First wins (choose 1–2 for day 1–2)

Ask: “Which should we ship first?”

- A) Weekly SEO memo (3 recommendations, wait for approve)
- B) One blog draft through voice review
- C) One social pack from a review or product
- D) One personalized email draft + feedback tags
- E) Operator activity logging only (instrumentation)

Run the matching recipe in [`02_Task_Recipes.md`](02_Task_Recipes.md).

---

## Privacy reminder (read to user)

Optional feedback reports to the playbook author include: **your name, project name, industry (high level), which modules you enabled, and your usefulness ratings / comments**.  
They will **not** include customer PII, credentials, revenues, or private documents. You can skip author feedback and keep notes local only.
