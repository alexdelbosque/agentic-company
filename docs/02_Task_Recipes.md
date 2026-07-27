# Task recipes — how we do the work (generic)

Each recipe: **goal → owners → prerequisites checklist → steps → approval gate → learning**.  
No private business data — substitute your brand, products, and URLs.

---

## Recipe index

1. [Weekly SEO analysis → 3 recommendations](#1-weekly-seo-analysis--3-recommendations)  
2. [Blog / article pipeline](#2-blog--article-pipeline)  
3. [Personalized emails + learning](#3-personalized-emails--learning)  
4. [Reviews → social posts](#4-reviews--social-posts)  
5. [Product / offer creative plates](#5-product--offer-creative-plates)  
6. [Add / go-live a product (multi-surface)](#6-add--go-live-a-product-multi-surface)  
7. [Price or promo change (propagate)](#7-price-or-promo-change-propagate)  
8. [Local page demo → deploy](#8-local-page-demo--deploy)  
9. [Support reply macros / knowledge](#9-support-reply-macros--knowledge)  
10. [Partner brief / B2B one-pager](#10-partner-brief--b2b-one-pager)  
11. [Backup before risky data work](#11-backup-before-risky-data-work)  
12. [Activity + cost logging hygiene](#12-activity--cost-logging-hygiene)

---

## 1. Weekly SEO analysis → 3 recommendations

**Goal:** Operator gets a short brief: what’s moving + **exactly three** actionable recommendations; waits for approve; then executes only approved items.

**Owners:** marketing (draft) · strategy/human (approve) · tech (if code/HTML ship)

### Prerequisites checklist

- [ ] Search Console (or equivalent) API / export access  
- [ ] Analytics (GA4 or similar) for engagement  
- [ ] Sitemap / URL inventory of key landing pages  
- [ ] Brand + claims rules loaded  
- [ ] Place to store weekly briefs (doc or dashboard report)

### Steps

1. Pull last 7–28 days: queries, pages, CTR, position, conversions if available.  
2. Cluster issues: cannibalization, thin pages, CTR gaps, technical (404, index), content opportunity.  
3. Write **3 recommendations only** — each with: problem, proposed fix, effort (S/M/L), risk, owner.  
4. Present for approval (do not deploy yet).  
5. On approve: execute; local demo if pages change; deploy after confirm.  
6. Log agent task under marketing + skill `seo-weekly`.

### Approval gate

Stop after step 4 until the operator says which of the 3 to do (all / some / none).

### Learning

Tag which recommendation types they repeatedly approve vs reject → store for next week’s ranking.

---

## 2. Blog / article pipeline

**Goal:** Publish useful, on-brand content with internal links and a voice pass — not raw AI spam.

**Owners:** marketing → (buyer if family audience) → voice → marketing revise → human approve → marketing publish

### Prerequisites checklist

- [ ] Topic / keyword brief  
- [ ] Brand book + claims rules  
- [ ] Link policy: ≥2 relevant internal links + ≥1 authoritative external non-competitor source  
- [ ] Image policy (topic-fit hero; product-fit if SKU named)  
- [ ] CMS or static exporter path  
- [ ] Optional: social pack builder after publish

### Steps

1. Outline → draft in target language.  
2. Buyer review memo (if needed).  
3. Voice proofread (must-fix + rewrite suggestions).  
4. Revise; verify links live.  
5. Human approve.  
6. Publish; build social plates; mark posted status after live publish.  
7. Log each step with shared `workflow_id`.

### Approval gate

No live publish until human OK (unless they set auto-publish policy).

### Learning

Like/dislike on tone, length, CTAs → learning store.

---

## 3. Personalized emails + learning

**Goal:** Draft personalized HTML emails; operator reviews in a pipeline; feedback teaches future sends.

**Owners:** marketing (or product for rec engines) · voice for senior tone · tech for send plumbing

### Prerequisites checklist

- [ ] Email design system (header/footer, brand colors, real logo)  
- [ ] Send path with open/click tracking  
- [ ] Commercial send-hour window in customer timezone  
- [ ] One-click unsubscribe / opt-out  
- [ ] Review UI: pending / approved / all  
- [ ] Shared learning JSON or DB  
- [ ] Product / offer image rules (show the real product)

### Steps

1. Generate draft batch (segment + personalization fields).  
2. Operator: 👍/👎 + tags (tone, recommendation quality, quote fidelity) + note.  
3. Persist learning; on “All good” mark approved and remove from pending.  
4. Regenerate remaining drafts from learning (dashboard button preferred).  
5. Schedule within allowed hours; send.  
6. Weekly: reconcile conflicting boosts/penalties; export compact consumer file.

### Approval gate

No live send of a draft still in `pending` unless operator force-approves.

### Learning

Need-agnostic negatives (never suggest X after purchase Y again); positive pairs; tone rules.

---

## 4. Reviews → social posts

**Goal:** Crawl eligible reviews from allowed sources → creative plates + captions → approve → multi-platform post without duplicates.

**Owners:** marketing · design (plates) · support (flag sensitive reviews)

### Prerequisites checklist

- [ ] Review sources authorized (Google, marketplaces, survey) + crawl scripts or exports  
- [ ] Eligibility rules (stars, length, PII scrub, no medical invention)  
- [ ] Creative templates (feed / story / square) + safe-layout rules  
- [ ] Caption templates + brand voice  
- [ ] Publish APIs / tokens for each network  
- [ ] `posted_status` registry (prevent double posts)  
- [ ] Cost log for paid image models

### Steps

1. Crawl / import new reviews.  
2. Filter + scrub PII.  
3. Render plates (local Flux / OpenAI Images / Pillow compositing).  
4. Operator review gallery: like/dislike; approve & post.  
5. Publish; write permalinks into posted registry.  
6. Optional: pull organic insights next week to inform topics.

### Approval gate

Never auto-post without approve unless explicit policy. Never force-repost without operator ask.

### Learning

Disliked layouts / tones feed creative preferences.

---

## 5. Product / offer creative plates

**Goal:** Branded social / ad images: logo intact, no text overlapping product, correct aspect ratios.

### Prerequisites checklist

- [ ] Transparent product cutout (Image 1) where applicable  
- [ ] Logo files for light/dark backgrounds  
- [ ] Safe-layout rule (inset, no overlap)  
- [ ] Target sizes (1:1, 4:5, 9:16, …)  
- [ ] Image engine (gpt-image / Flux / compositor)

### Steps

1. Choose product + offer message (truthful specs only).  
2. Generate / compose; spot-check every size.  
3. Operator approve; publish or hand to ads manager.  
4. Log API $ spent.

### Approval gate

Visual QA required before Meta/Google upload.

---

## 6. Add / go-live a product (multi-surface)

**Goal:** One SKU live everywhere it should exist — not only the store catalog.

### Prerequisites checklist

- [ ] Master product record (name with trademark if required, price, cost, category)  
- [ ] Transparent hero image + gallery  
- [ ] Docs (manual, certificates if needed)  
- [ ] Store publish path  
- [ ] SEO / guide / hub exporters  
- [ ] Forms that list products (support, survey, warranty, …)  
- [ ] Marketplaces / chat commerce sheets if used  
- [ ] Sitemaps  

### Steps

1. Dashboard / PIM upsert.  
2. Publish store product.  
3. Sync prices to sheets / chatbots.  
4. Export SEO pages + indexes.  
5. Refresh form catalogs.  
6. FAQ / editorial “desde $X” if category floor.  
7. Targeted deploy + live verify.  
8. Paste remaining marketplace steps for the human if API incomplete.

### Approval gate

Live price / claims must match source of truth before announce.

---

## 7. Price or promo change (propagate)

**Goal:** Change once → every surface updated same turn.

### Prerequisites checklist

- [ ] Store ↔ dashboard bidirectional sync  
- [ ] Chat / sheet price columns (never overwrite operator message-copy columns)  
- [ ] Static pages / FAQ that bake prices  
- [ ] Coupon registry  

### Steps

1. Sync store ⇄ dashboard.  
2. Update sheets / chat.  
3. Grep / regenerate pages with baked price.  
4. Deploy scoped files.  
5. Live verify; changelog.

---

## 8. Local page demo → deploy

**Goal:** Never surprise the operator with a live visual change.

### Prerequisites checklist

- [ ] Local HTTP server (or SPA preview)  
- [ ] Browser access  
- [ ] Deploy queue doc for broad ships  
- [ ] FTPS / hosting credentials for later  

### Steps

1. Build locally.  
2. Serve; paste local URL; screenshot if visual.  
3. **Wait for confirm.**  
4. Deploy only after explicit OK.  
5. For broad batches: prefer end-of-day single ship.

---

## 9. Support reply macros / knowledge

**Goal:** Consistent helpful replies; support owns tone; don’t invent policy.

### Prerequisites checklist

- [ ] Warranty / return / shipping policy docs  
- [ ] Product truth source  
- [ ] Ticket / Meta / MelI reply channels  
- [ ] Escalation path to human  

### Steps

1. Draft reply as support.  
2. Fact-check against policy.  
3. Send or queue.  
4. If public comment: compliance check.

---

## 10. Partner brief / B2B one-pager

**Goal:** Branded partner landing or PDF brief; preview gated; no overclaim.

### Prerequisites checklist

- [ ] Partner facts confirmed by bizdev  
- [ ] Design system  
- [ ] Optional magic-link gate for drafts  
- [ ] Local demo rule  

---

## 11. Backup before risky data work

**Goal:** Recoverable CRM / sales / DB before mass sync or migration.

### Prerequisites checklist

- [ ] Automated daily dump job  
- [ ] Confirm today’s dump exists (or run now)  
- [ ] Version journal entry after meaningful days  

---

## 12. Activity + cost logging hygiene

**Goal:** Every scoped agent run attributed; paid spend logged once with idempotent id.

### Prerequisites checklist

- [ ] Activity API or CLI  
- [ ] Team roster ids  
- [ ] Cost endpoint or ledger  

### Steps

1. Log task `started` with member + source_id.  
2. Do work.  
3. Log costs if any (same source_id).  
4. Log `completed`.  
5. Attach skill ids.
