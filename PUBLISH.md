# Publish to Cursor Marketplace

Follow [Cursor Plugins](https://cursor.com/docs/plugins) and [Publish](https://cursor.com/marketplace/publish).

## Preflight (this pack)

```bash
python3 scripts/validate_plugin.py
```

Must print `OK`.

## 1. Standalone public GitHub repo

Marketplace plugins must be **open source** and manually reviewed. Do **not** submit the whole Andafacil monorepo.

```bash
# Example — create an empty public repo, then:
cd 15_Agentic_Company
# Optional: drop the monorepo-only "Related (internal)" section from README.md
git init
git add .
git commit -m "Initial Agentic Company Cursor plugin v1.0.0"
# Create github.com/<you>/agentic-company (public), then:
git remote add origin git@github.com:<you>/agentic-company.git
git push -u origin main
```

Update `.cursor-plugin/plugin.json` → `homepage` / `repository` if the URL differs from the placeholder (`alexdelbosque/agentic-company`).

## 2. Local install smoke test

```bash
ln -sfn "$(pwd)" ~/.cursor/plugins/local/agentic-company
# Cursor → Developer: Reload Window
```

Checklist:

- [ ] Plugin appears in Customize  
- [ ] Rules load (cost gate, human approval, agentic team, …)  
- [ ] Skills discoverable: `ai-operator-onboarding`, `run-task-recipe`, `staged-feedback`  
- [ ] Onboarding wizard opens locally  
- [ ] Fresh project: “Onboard me with Agentic Company” completes Stage A stubs without asking for API key *values*  

## 3. Submit

1. Sign in at [cursor.com/marketplace/publish](https://cursor.com/marketplace/publish)  
2. Submit the **public repository URL**  
3. Wait for manual review (security, quality, data handling)  

Every update is re-reviewed. Keep the repo lean — no secrets, no customer data, no large private media.

## 4. After listing

- Tag releases (`v1.0.0`, …) matching `plugin.json` `version`  
- Keep `CHANGELOG.md` in sync  
- Prefer Auto Refresh / GitHub App if using a Team Marketplace later  

## Privacy note for reviewers

Optional Day-0/2/3/7 feedback may be emailed/WhatsApp’d to the author **only if the operator opts in**. Reports exclude customer PII and credentials. Destinations are documented in `docs/04_Feedback_Loop.md` and overridable via env.
