# Workflow: Invariant Check & Repair (`self-heal/workflows/invariant-check.md`)

1. Run `python -B scripts/self_heal.py` to verify Two-Tier boundaries, `.agents/skills.json`, all 9 skill folders, and Python AST integrity.
2. Run `python -B scripts/dev_mode.py release-check` to verify `DEV` mode is OFF, all 9 `VERSION` files align with `README.md` and `.claude-plugin/plugin.json`, and all 10 `LICENSE.md` files are byte-identical.
3. If any invariant fails, repair deterministically (never silently skip checks) and re-run until `Exit Code 0`.
