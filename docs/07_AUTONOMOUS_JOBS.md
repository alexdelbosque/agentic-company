# Autonomous jobs — what the agents actually do for you

This is the product pitch in plain English.

You are not buying “another chatbot.” You are installing a **virtual ops team** that runs **repeatable jobs** on a cadence: crawl → analyze → draft assets → stop for your OK → publish / sync.

**Default autonomy model:** agents do **100% of the grunt work**; **you approve** anything public, paid, or irreversible. (You can loosen that later.)

**Best for:** ecommerce brands (site + marketplaces + social/chat).  
**Also works for:** clinics, agencies, SaaS — same job shapes, fewer channels.

---

## Job 1 — Weekly reviews → summary → social posts

**Say this once:**  
> Every Monday, crawl all new reviews, give me a summary, create social assets from the best ones, and queue them for Instagram/Facebook. Wait for my approve before posting.

| Phase | Autonomous (agent) | You |
|-------|--------------------|-----|
| 1. Crawl | Pull new Google / marketplace / site reviews since last run | — |
| 2. Triage | Score helpfulness, sentiment, product mentioned, quote-safe lines | — |
| 3. Summary | One-page brief: top wins, top complaints, themes, products to feature | Read ~3 min |
| 4. Creatives | Build Post + Story (+ square) from approved quotes + product cutouts | 👍/👎 on plates |
| 5. Captions | Brand-voice captions + hashtags; no invented clinical claims | Edit if needed |
| 6. Publish | Upload to Meta when you say **Approve & post** | One click |

**Output you wake up to:** `reviews-weekly-YYYY-MM-DD.md` + a folder of creatives ready to ship.  
**Recipe:** [`02_Task_Recipes.md`](02_Task_Recipes.md) #4 · Case study plates: [`06_CASE_STUDY_ANDAFACIL.md`](06_CASE_STUDY_ANDAFACIL.md)

---

## Job 2 — Weekly SEO health → 3 fixes → blog/pages that grow traffic

**Say this once:**  
> Every Tuesday, check Search Console and my key pages. Give me exactly 3 recommendations to grow traffic. If I approve #1 and #2, draft the blog/page updates, show me a local preview, then publish after I say deploy.

| Phase | Autonomous (agent) | You |
|-------|--------------------|-----|
| 1. Pull data | Queries, pages, CTR, position, drops/risers (7–28 days) | — |
| 2. Diagnose | Cannibalization, thin pages, title/CTR gaps, 404s, content gaps | — |
| 3. Brief | **Exactly 3** recommendations with effort S/M/L + owner | Pick which to do |
| 4. Execute | Draft blog or page rewrite; internal links; hero image | Preview |
| 5. Voice pass | Senior/audience readability pass when that role exists | Optional notes |
| 6. Ship | Local demo URL → deploy only after **“ship it”** | Approve deploy |

**Output you wake up to:** a 1-page SEO memo + (after approve) a draft post and a local URL.  
**Recipe:** #1 + #2

---

## Job 3 — Price / promo drift across every channel

**Say this once:**  
> If WooCommerce price changes (or you ask to reprice SKU X), update the site, ManyChat sheet, marketplaces, and social plates that bake the price — same turn. Don’t touch international prices unless I say so.

| Phase | Autonomous | You |
|-------|------------|-----|
| Detect / apply | Sync store ↔ dashboard ↔ chat sheet | Confirm material price change |
| Propagate | Guías/catalog HTML, MelI/Amazon/etc. where APIs allow | Paste marketplace files if portal-only |
| Creatives | Re-render product plates with new `$X,XXX.XX` | Visual check if scheduled |
| Verify | Live curl/spot-check old price gone | — |

**Recipe:** #7

---

## Job 4 — New product go-live (multi-surface, one playbook)

**Say this once:**  
> We’re launching SKU AF-…. Run the full go-live checklist: store, images, guías, marketplaces list, FAQ, manuals, sitemaps. Stop before any live marketplace publish for my OK.

| Phase | Autonomous | You |
|-------|------------|-----|
| Truth | Specs, name with brand mark, costs/price, Image 1 cutout | Confirm specs |
| Site | WC product, guía page, catalog index | Local preview |
| Ops | Manual / battery docs if needed; FAQ rows | Approve copy |
| Channels | Draft MelI/Amazon/etc. packs | Click publish per channel |
| Verify | Live URLs, prices, Image 1 rules | Spot-check |

**Recipe:** #6

---

## Job 5 — Personalized email drafts that learn your taste

**Say this once:**  
> Draft this week’s nurture / cart emails. I’ll 👍/👎 in the review UI. Regenerate the rest from my feedback. Don’t send anything still pending.

| Phase | Autonomous | You |
|-------|------------|-----|
| Draft | Segment + personalization + real product images | — |
| Learn | Persist tags/notes; shrink pending queue on approve | 👍/👎 |
| Send | Only approved rows in allowed hours | Final send OK |

**Recipe:** #3

---

## Job 6 — Overnight / scheduled “while you sleep”

Once integrations exist, the same jobs can be **looped** (Cursor Automations / cron / Open Tasks):

| Cadence | Job | Stops for you when… |
|---------|-----|---------------------|
| Daily | Backup DB before risky syncs | — (unless restore) |
| Mon | Reviews crawl → summary → creatives | Before social publish |
| Tue | SEO memo → optional blog draft | Before deploy |
| Wed | Support macro refresh from new tickets themes | Before live macro push |
| Thu | Partner / affiliate one-pager batch | Before send |
| Fri | Activity + API cost digest | — |
| On event | Price change / new SKU | Before marketplace go-live |

---

## What “autonomous” means here (honest)

| Agents do without asking | Agents always ask (default) |
|--------------------------|-----------------------------|
| Read APIs, crawl, summarize | Paid API spend (cost gate + USD estimate) |
| Draft posts, emails, pages, plates | Live social / ads publish |
| Rebuild local HTML, indexes | Production deploy / FTPS |
| Fill empty `creds.env` *key names* | Live customer email/WhatsApp |
| Log who did what | Anything irreversible on CRM/sales |

---

## How to turn a wish into a running job

1. Pick a job above (or invent one in the same shape).  
2. Enable the vendor apps in [`05_INTEGRATIONS_SETUP.md`](05_INTEGRATIONS_SETUP.md).  
3. In Cursor:  
   > Run autonomous job: weekly reviews → summary → social. Use recipe #4. Stop before publish.  
4. After it works once, schedule it (Automation / calendar reminder / Open Task).  

---

## One-liners you can paste tomorrow

```text
Crawl all new reviews since last Monday, write a Spanish executive summary,
pick the 3 best quotes, create IG Feed+Story assets, and wait for my approve to post.

Check Search Console for the last 28 days. Give me exactly 3 traffic recommendations.
If I approve #1, draft the blog post, show local preview, don’t deploy until I say so.

SKU AF-XXXX regular price is now $X,XXX. Propagate everywhere MX shows price.
Refresh social plates. Don’t touch international.

We’re launching [product]. Run the full go-live checklist and stop before MelI/Amazon publish.
```

Screenshots of real outputs: [`06_CASE_STUDY_ANDAFACIL.md`](06_CASE_STUDY_ANDAFACIL.md)
