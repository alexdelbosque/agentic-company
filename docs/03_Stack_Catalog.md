# Stack catalog — libraries & services (and what they’re for)

Generic catalog of tools used in a mature AI-operator ecommerce / content stack.  
Pick what you need; you do **not** need everything on day one.

---

## 1. Agent / IDE layer

| Tool | Use |
|------|-----|
| **Cursor** (Agent, rules, skills, hooks) | Coding + operator workflows; progressive rules/skills |
| **Cursor hooks** | Heartbeats / activity pings on prompt submit, agent stop |
| **Subagents / Task tool** | Parallel explore, shell, reviews |

---

## 2. Application & data

| Library / service | Use |
|-------------------|-----|
| **Flask** (+ Werkzeug, gunicorn) | Operator dashboard / internal OS |
| **SQLAlchemy** + **psycopg2** | ORM + Postgres |
| **pandas** / **openpyxl** / **xlsxwriter** | Spreadsheet import/export, reports |
| **python-dotenv** | Load secrets from env |
| **Plotly** | Dashboard charts |
| **requests** | HTTP to APIs |

---

## 3. Content, docs, PDFs

| Library | Use |
|---------|-----|
| **python-docx** | Branded Word manuals / docs |
| **reportlab** | PDF generation |
| **pdfplumber** / **PyMuPDF** | Extract text from supplier PDFs |
| **python-pptx** | Presentations / decks |
| **Pillow** | Image composite, flatten for channels that reject alpha, plate overlays |
| **qrcode** | QR modules (prefer branded helper + short URLs) |
| **pyzbar** | Read barcodes from label PDFs |
| **pytesseract** (+ Tesseract OS package) | OCR on scanned manuals / docs |

---

## 4. Image generation & video

| Tool | Use | Cost note |
|------|-----|-----------|
| **OpenAI Images (`gpt-image-1` / variants)** | Blog heroes, social plates, hybrid creatives | Paid per image — log spend |
| **FLUX.1-schnell via mflux** (local Apple Silicon) | Studio-style product plates; ~$0 after model download | Hardware + disk |
| **ComfyUI** + Diffusers stacks (Wan, CogVideoX, SVD, AnimateDiff, LTX, …) | Local video experimentation | Heavy downloads |
| **Envato / stock APIs** (optional) | Licensed stock when AI plate isn’t needed | License compliance |

---

## 5. Browser automation & crawling

| Library | Use |
|---------|-----|
| **Playwright** | Reliable modern browser automation, publishing helpers |
| **Selenium** + **webdriver-manager** | Legacy crawl / portal flows |
| **BeautifulSoup** | HTML parse |
| **googlesearch-python** | Lightweight discovery (use carefully / ToS) |

---

## 6. Maps, ads, Google workspace

| Library / API | Use |
|---------------|-----|
| **googlemaps** | Geocoding / Places enrichment |
| **google-api-python-client** + **google-auth-oauthlib** | Sheets, Drive, YouTube, Gmail-adjacent |
| **google-ads** | Paid search / demand gen ops |
| **Google Search Console / GA4** (via APIs or exports) | SEO weekly briefs |

---

## 7. Commerce & payments

| Integration | Use |
|-------------|-----|
| **WooCommerce REST / Store API** | Catalog, prices, orders |
| **Stripe** | Checkout sessions / payment links |
| **Mercado Pago** | Regional payments |
| **Mercado Libre / Amazon seller APIs** | Marketplace listings & orders |
| **ManyChat API** | WhatsApp / IG chat commerce fields |

---

## 8. Social publishing

| API | Use |
|-----|-----|
| **Meta Graph** (Facebook + Instagram) | Publish packs, comments, insights |
| **LinkedIn / TikTok / X OAuth helpers** | Organic posts from the same pack pipeline |
| **YouTube Data API** | Channel crawl + SKU association |

---

## 9. Messaging & ops alerts

| Tool | Use |
|------|-----|
| **WhatsApp** (`wa.me` / Cloud API / Kapso-class agents) | Customer chat, CTAs, agent knowledge bots |
| **Telegram notify** | Operator alerts for open tasks |
| **SMTP / WordPress `wp_mail`** | Transactional + marketing HTML |

---

## 10. SEO / static site

| Pattern | Use |
|---------|-----|
| **Programmatic HTML exporters** | Guías, hubs, city pages, catalogs |
| **JSON search indexes** | Client-side / static search |
| **Sitemaps** | New URL families registered same turn |
| **FTPS / deploy scripts** | Batch static upload (prefer queued EOD) |

---

## 11. Short links & print

| Tool | Use |
|------|-----|
| **YOURLS** (or Bitly) | Short URLs for QRs — change redirect without reprint |
| **Branded QR** (qrcode + logo badge) | Customer-facing print assets |

---

## 12. Translation / NLP (optional)

| Tool | Use |
|------|-----|
| **DeepL** (when available) | Clean supplier text → target language before rewriting |
| **Vision LLMs** (Claude Opus / GPT-4o class) | Manual layout understanding from PDF screenshots |

---

## Day-one minimal kit

If starting from zero:

1. Cursor + rules/skills folders  
2. Git + numbered docs folder  
3. One secrets file (gitignored) — start from [`templates/creds.env.example`](templates/creds.env.example) (empty keys only; fill locally)  
4. OpenAI (or local Flux) for images when needed  
5. `requests` + spreadsheet library  
6. Feedback JSON file for learning  

Add Postgres / Flask / marketplace APIs only when the operator needs an internal OS. Map every filled key to a recipe in [`02_Task_Recipes.md`](02_Task_Recipes.md); delete unused keys.
