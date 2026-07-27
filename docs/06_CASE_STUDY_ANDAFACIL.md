# Case study — ANDAFACIL (ecommerce reference)

**ANDAFACIL** is a real multi-channel mobility ecommerce brand. This plugin’s patterns were battle-tested there, then generalized. Use it as a **reference implementation**, not as private data to copy.

- Public site: [https://andafacil.com](https://andafacil.com)  
- Optimized for: **ecommerce** (WooCommerce + marketplaces + WhatsApp + Meta/Google + programmatic SEO)  
- Also transferable to: any operator business that needs roles, approvals, and recipes  

Privacy: examples below are **public outputs** (social plates / content styles). No customer PII, no live API keys.

---

## What the “virtual company” looks like in practice

| Role (example names) | Owns at ANDAFACIL-scale |
|----------------------|-------------------------|
| Marketing | Guías / SEO, blog, social packs, promos, email nurture |
| Tech | Plugins, Flask dashboard, WC/API, deploys |
| Design | Manuals, packaging, listing images, creative plates |
| Product | Portfolio truth, suppliers, specs |
| Support | Tickets, MelI/Meta replies — not public blog authorship |
| Voice / Buyer | Senior readability + “would a family buyer act?” reviews |
| Finance / Strategy | Pricing CM, priorities |

Handoff example — blog: marketing draft → buyer review → voice proof → revise → human OK → publish.

---

## Example outputs (screenshots)

These are sample creatives / content plates produced under the operator system (public-style assets packaged with this plugin):

### Product social plate

![Product pack example](examples/andafacil/product-pack-bath.jpg)

**Use case:** Design + marketing recipe builds a priced product plate → human 👍/👎 → schedule/publish with placement-correct sizes.

### Review → social

![Review pack example](examples/andafacil/review-pack-1.jpg)

**Use case:** Crawl/import a review → creative pack → approval gate → no duplicate repost.

### Blog / educational content

![Blog card example](examples/andafacil/blog-bano-seguro.jpg)

**Use case:** Blog pipeline with internal links + voice pass; social companion after publish.

### Comparison / education plate

![Comparison plate example](examples/andafacil/comparar-manual-electrica.jpg)

**Use case:** Product intelligence + marketing explain offer differences without invented clinical claims.

---

## Surfaces a mature ecommerce setup touches

When ANDAFACIL “adds a product” or “changes a price,” the operator system expects **many surfaces in one turn**, for example:

| Surface | Why |
|---------|-----|
| WooCommerce | Source of truth for MX retail/sale |
| Programmatic guías / catalog HTML | Baked prices & images |
| ManyChat price sheet | Chat commerce quotes |
| Mercado Libre / Amazon / other marketplaces | Channel listings |
| Social product plates | Prices baked into JPGs |
| Manuals / FAQ / sitemaps | Customer-facing completeness |
| Activity + cost log | Who spent what |

Your business may need 3 of these on week 1 and 12 later — onboarding picks the modules; [integrations setup](05_INTEGRATIONS_SETUP.md) is the vendor checklist.

---

## Live public samples (optional browse)

| Example | URL |
|---------|-----|
| Product catalog hub | [andafacil.com/guias/producto/catalogo/](https://andafacil.com/guias/producto/catalogo/) |
| Educational guía (sample topic) | [baño seguro checklist](https://andafacil.com/guias/hogar-seguro-y-vida-diaria/bano-seguro-adulto-mayor-checklist/) |

---

## How to use this case study with the plugin

1. Read [What it does](00_WHAT_IT_DOES.md) and [Integrations setup](05_INTEGRATIONS_SETUP.md).  
2. In onboarding, say your industry (ecommerce or other) and pick week-1 modules.  
3. Tell the agent: “Use ANDAFACIL patterns as inspiration, but personalize names, channels, and claims for **my** brand.”  
4. Do **not** import ANDAFACIL secrets, customer lists, or private revenues.

---

## Honest limits

- Connecting MelI/Amazon/Meta still requires **your** developer apps and approvals (days–weeks).  
- Maps/Ads/OpenAI spend money — cost gate applies.  
- The plugin is the **operating system**; your repo still needs scripts/dashboard code for deep automation (ANDAFACIL built those over time).
