# Agentic Company

**Autonomous ops jobs inside Cursor** — agents crawl, summarize, draft assets, and prepare publish/sync; **you approve** anything public, paid, or irreversible.

**Optimized for ecommerce** (site + marketplaces + social/chat + SEO). Works for clinics, agencies, and SaaS with fewer channels.

| | |
|---|---|
| **Plugin id** | `agentic-company` |
| **Version** | 1.2.0 |
| **License** | MIT |
| **Author** | Alejandro Garcia Del Bosque · alejandro@garciadelbosque.com |

---

## Sell-itself examples (paste these)

> Every Monday, crawl all new reviews, give me a summary, create IG Feed+Story assets from the best quotes, and **wait for my approve** before posting.

> Every Tuesday, check Search Console for 28 days. Give me **exactly 3** traffic recommendations. If I approve #1, draft the blog, show a local preview, **don’t deploy until I say ship it**.

> SKU price is now $X,XXX. Propagate to store, chat sheet, marketplaces, and social plates. Don’t touch international.

Full play-by-play → **[`docs/07_AUTONOMOUS_JOBS.md`](docs/07_AUTONOMOUS_JOBS.md)**

---

## Start here

| Doc | Why |
|-----|-----|
| **[docs/07_AUTONOMOUS_JOBS.md](docs/07_AUTONOMOUS_JOBS.md)** | Concrete autonomous jobs that sell the idea |
| **[docs/00_WHAT_IT_DOES.md](docs/00_WHAT_IT_DOES.md)** | Scope in one page |
| **[docs/05_INTEGRATIONS_SETUP.md](docs/05_INTEGRATIONS_SETUP.md)** | Google / Meta / WC / MelI / Amazon checklists + links |
| **[docs/06_CASE_STUDY_ANDAFACIL.md](docs/06_CASE_STUDY_ANDAFACIL.md)** | ANDAFACIL screenshots / reference |
| **[onboarding/index.html](onboarding/index.html)** | Visual wizard |

This is an **operating system for agents**, not a one-click OAuth SaaS. You enable vendor apps; the plugin gives jobs + checklists.

---

## Install & demo

```bash
ln -sfn "$(pwd)" ~/.cursor/plugins/local/agentic-company
# Reload Window

cd 15_Agentic_Company   # or this folder if standalone
python3 -m http.server 8892
# → http://127.0.0.1:8892/onboarding/
```

## Marketplace

MIT · public GitHub repo → [cursor.com/marketplace/publish](https://cursor.com/marketplace/publish) · see [`PUBLISH.md`](PUBLISH.md)

## Changelog

[`CHANGELOG.md`](CHANGELOG.md)
