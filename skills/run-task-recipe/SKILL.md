---
name: run-task-recipe
description: >-
  Execute a standard Agentic Company task recipe (SEO weekly, blog pipeline,
  social from reviews, price propagate, local demo→deploy, backups, etc.).
  Use when the operator asks to run a playbook recipe or a recurring job.
---

# Run a task recipe

1. Open `docs/02_Task_Recipes.md` and match intent to a recipe.
2. Load the project roster / setup from `docs/AI_Operator_Setup.md` if present.
3. Walk the **prerequisites checklist** — stop and ask for missing access.
4. Execute steps; attribute to the correct teammate category (see `agentic-team` rule).
5. Stop at the **approval gate** until the operator confirms.
6. Persist learning tags when the surface has a review UI or learning store.
7. Log cost if any paid API was used (after cost-gate approval).

Prefer one focused recipe per turn over boiling the ocean.
