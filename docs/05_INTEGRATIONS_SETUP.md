# Integrations setup — full checklists

Agentic Company tells the agent **what to do** once keys exist. **You** create developer apps and enable APIs in each vendor console. Work top-down: only enable modules you picked in onboarding.

Secrets go in a **gitignored** `creds.env` (start from [`templates/creds.env.example`](templates/creds.env.example)). Never paste values into chat or `AI_Operator_Setup.md`.

---

## 0. Day-zero (every business)

| Step | Do this | Link / note |
|------|---------|-------------|
| 1 | Install Cursor + this plugin (local symlink or Marketplace) | [Cursor Plugins](https://cursor.com/docs/plugins) |
| 2 | Copy empty secrets template → `creds.env` | `cp docs/templates/creds.env.example creds.env` |
| 3 | Run web onboarding → paste handoff into Agent | `onboarding/index.html` |
| 4 | Set cost gate (default **$0** + USD estimate) | Rule `cost-api-gate` |
| 5 | Decide who approves publish / deploy / live customer mail | Rule `human-approval-gates` |

---

## 1. Google Cloud (Sheets, Drive, Search Console, Ads, Maps)

Use one Google Cloud project for the brand (or one per environment).

### Checklist

| # | Task | Done? |
|---|------|-------|
| 1 | Create / select a project in [Google Cloud Console](https://console.cloud.google.com/) | ☐ |
| 2 | Enable billing if required by the APIs you use | ☐ |
| 3 | **APIs & Services → Library** — enable only what you need (below) | ☐ |
| 4 | **APIs & Services → Credentials** — create OAuth 2.0 Client (Desktop or Web) | ☐ |
| 5 | Download client JSON → store under gitignored `creds/` (path in `GOOGLE_OAUTH_CLIENT_JSON`) | ☐ |
| 6 | Configure OAuth consent screen (Internal for Workspace, or External + test users) | ☐ |
| 7 | First local login produces a token file → `GOOGLE_OAUTH_TOKEN_PATH` (gitignored) | ☐ |

### APIs to enable (pick by module)

| Module | Enable | Docs |
|--------|--------|------|
| Spreadsheets (price sync, ops) | **Google Sheets API** | [Sheets API](https://developers.google.com/sheets/api) |
| Asset / doc storage | **Google Drive API** | [Drive API](https://developers.google.com/drive/api) |
| SEO weekly | **Search Console API** | [Search Console API](https://developers.google.com/webmaster-tools) |
| Analytics (optional) | **Google Analytics Data API** | [GA4 Data API](https://developers.google.com/analytics/devguides/reporting/data/v1) |
| YouTube crawl / upload | **YouTube Data API v3** | [YouTube Data API](https://developers.google.com/youtube/v3) |
| Paid search / Demand Gen | **Google Ads API** (+ developer token) | [Google Ads API](https://developers.google.com/google-ads/api/docs/start) |
| City / Places enrichment | **Maps JavaScript / Places / Geocoding** (billed) | [Places API](https://developers.google.com/maps/documentation/places/web-service/overview) |
| Merchant / Shopping feeds | **Merchant API** (+ Merchant Center registration) | [Merchant API registration](https://developers.google.com/merchant/api/guides/quickstart/registration) |

### Typical `creds.env` keys

```text
GOOGLE_OAUTH_CLIENT_JSON=
GOOGLE_OAUTH_TOKEN_PATH=
GOOGLE_SHEETS_API_KEY=          # only if you use API-key paths
GOOGLE_MAPS_API_KEY=            # Places / Geocoding — cost gate!
GOOGLE_ADS_DEVELOPER_TOKEN=
GOOGLE_ADS_CLIENT_ID=
GOOGLE_ADS_CLIENT_SECRET=
GOOGLE_ADS_REFRESH_TOKEN=
GOOGLE_ADS_CUSTOMER_ID=
```

**Cost note:** Maps/Places and Ads are paid. The plugin’s cost gate requires a USD estimate before any agent call.

---

## 2. Meta (Facebook / Instagram) — Developer App

Needed for organic publish, comments, insights, and WhatsApp CTWA ads.

### Checklist

| # | Task | Done? |
|---|------|-------|
| 1 | Create an app at [Meta for Developers](https://developers.facebook.com/) | ☐ |
| 2 | Add products: **Facebook Login**, **Instagram**, optionally **WhatsApp**, **Marketing API** | ☐ |
| 3 | Create a **Page** + connect **Instagram Business** account | ☐ |
| 4 | Generate long-lived **Page access token** (Graph API Explorer or app roles) | ☐ |
| 5 | Note `PAGE_ID`, `IG_USER_ID` | ☐ |
| 6 | For ads: link [Meta Business Suite](https://business.facebook.com/) ad account; request Marketing API access | ☐ |
| 7 | For CTWA: WhatsApp Business account linked; set Spanish `page_welcome_message` (not English defaults) | ☐ |
| 8 | Put tokens only in `creds.env` | ☐ |

### Docs

- [Meta App Dashboard](https://developers.facebook.com/apps/)
- [Graph API](https://developers.facebook.com/docs/graph-api)
- [Instagram Content Publishing](https://developers.facebook.com/docs/instagram-api/guides/content-publishing)
- [Marketing API](https://developers.facebook.com/docs/marketing-apis)

### Typical keys

```text
META_APP_ID=
META_APP_SECRET=
META_PAGE_ACCESS_TOKEN=
META_PAGE_ID=
META_IG_USER_ID=
```

---

## 3. Ecommerce storefront (WooCommerce / WordPress)

### Checklist

| # | Task | Done? |
|---|------|-------|
| 1 | WooCommerce installed + HTTPS live | ☐ |
| 2 | **WooCommerce → Settings → Advanced → REST API** — create key (Read/Write as needed) | ☐ |
| 3 | Save Consumer Key / Secret in `creds.env` | ☐ |
| 4 | Optional: WordPress Application Password for plugin/CPT REST | ☐ |
| 5 | Confirm Store API / product SKUs match dashboard SKUs | ☐ |

### Docs

- [WooCommerce REST API](https://woocommerce.github.io/woocommerce-rest-api-docs/)
- [WP Application Passwords](https://make.wordpress.org/core/2020/11/05/application-passwords-integration-guide/)

### Typical keys

```text
WC_STORE_URL=
WC_CONSUMER_KEY=
WC_CONSUMER_SECRET=
WP_URL=
WP_USER=
WP_APP_PASSWORD=
```

---

## 4. Marketplaces (sell where your customers already are)

Enable **only** channels you list. Each has its own developer onboarding and approval lag.

| Channel | What to do | Docs |
|---------|------------|------|
| **Mercado Libre** | Create app in MelI Developers; OAuth; refresh tokens; link seller | [developers.mercadolibre.com](https://developers.mercadolibre.com/) |
| **Amazon** | Register as developer; SP-API app; roles; refresh token; marketplace IDs | [SP-API docs](https://developer-docs.amazon.com/sp-api/) · [Seller Central](https://sellercentral.amazon.com/) |
| **Walmart Marketplace** | Partner onboarding + API credentials | Walmart Seller Center / Partner API docs |
| **Mirakl-class** (e.g. regional retailers) | Shop ID + API key from retailer portal; CSV/XLSX offer feeds | Retailer-specific |
| **T1 / Sears / Sanborns** (MX aggregators) | Portal credentials + feed format | Operator portal |
| **Coppel / Liverpool / others** | Often extension-assisted or portal upload | Document gaps honestly |

### Typical keys (fill only what you use)

```text
MELI_APP_ID=
MELI_CLIENT_SECRET=
MELI_ACCESS_TOKEN=
MELI_REFRESH_TOKEN=
AMAZON_CLIENT_ID=
AMAZON_CLIENT_SECRET=
AMAZON_REFRESH_TOKEN=
AMAZON_MARKETPLACE_ID=
MARKETPLACE_API_BASE_URL=
MARKETPLACE_API_KEY=
MARKETPLACE_SHOP_ID=
```

**Agent behavior after keys exist:** recipes for listing publish, price propagate, order ingest — still with human approval for go-live.

---

## 5. Payments

| Provider | Setup | Docs |
|----------|-------|------|
| **Stripe** | Dashboard → Developers → API keys + webhook endpoint | [Stripe docs](https://docs.stripe.com/) |
| **Mercado Pago** | Create application; access token / public key | [MP Developers](https://www.mercadopago.com/developers) |

```text
STRIPE_SECRET_KEY=
STRIPE_PUBLISHABLE_KEY=
STRIPE_WEBHOOK_SECRET=
MERCADOPAGO_ACCESS_TOKEN=
MERCADOPAGO_PUBLIC_KEY=
```

---

## 6. Chat commerce (WhatsApp / ManyChat)

| Path | Setup | Docs |
|------|-------|------|
| **ManyChat** | Pro account; API key; field mapping for prices / “Is Client” | [ManyChat API](https://github.com/ManyChat/API_Docs) / account settings |
| **WhatsApp Cloud API** | Meta Business + WhatsApp product; phone number ID; token | [Cloud API](https://developers.facebook.com/docs/whatsapp/cloud-api) |
| **wa.me CTAs** | No API — still use consistent green CTA patterns in pages | — |

```text
MANYCHAT_API_KEY=
WHATSAPP_PHONE_E164=
WHATSAPP_CLOUD_TOKEN=
WHATSAPP_PHONE_NUMBER_ID=
```

---

## 7. Email / SMTP

| Step | Done? |
|------|-------|
| Choose SMTP or ESP (SendGrid, Postmark, …) | ☐ |
| Verify sending domain / SPF / DKIM | ☐ |
| Put host/user/password or API token in `creds.env` | ☐ |
| Never send live customer mail from agent tests without approval | ☐ |

---

## 8. AI image / LLM providers

| Provider | Setup | Note |
|----------|-------|------|
| **OpenAI** | [platform.openai.com](https://platform.openai.com/) API key | Cost gate before images/chat |
| **Anthropic** (optional) | Console API key | Optional second model |
| **Local Flux / Comfy** | Hardware + models | ~$0 after download |

---

## 9. Optional ops

| Tool | Why | Setup |
|------|-----|-------|
| **YOURLS** / Bitly | Short links for print QR | Self-host or SaaS API |
| **Telegram bot** | Operator alerts | [@BotFather](https://t.me/BotFather) |
| **Shipping APIs** | Labels / rates | Carrier or aggregator portal |
| **Postgres** | Operator dashboard / CRM | Local or managed DB URL |

---

## Suggested order for a new ecommerce brand

```text
Week 0  Cursor plugin + creds.env + onboarding interview
Week 1  WooCommerce REST + OpenAI (optional) + SMTP
Week 1  Meta app (organic IG/FB) if social is a week-1 module
Week 2  Google Cloud: Sheets + Search Console
Week 2–3  First marketplace (MelI or Amazon) — expect approval delay
Week 3+ Ads APIs, Maps, More marketplaces — only when recipes need them
```

---

## After keys are filled

1. Ask the agent: “Verify which integrations are configured (names only) and update `AI_Operator_Setup.md`.”  
2. Run the matching [task recipe](02_Task_Recipes.md).  
3. Keep [case study](06_CASE_STUDY_ANDAFACIL.md) as a North Star for multi-surface ecommerce — adapt, don’t copy private data.
