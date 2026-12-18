# STAGE 3: Simulation run lifecycle (D1–D3)

Read `audit_prompts/COMMON.md` and `audit_results/00-inventory.md`. Audit ONLY run lifecycle; do not edit source.

Historical findings:

- **D1** `runs_resume.py` vs `simulation_run_start.py`: resuming a non-paused simulation may force `platform="parallel"`, drop `max_rounds`, `enable_graph_memory_update` or `graph_id`, and omit `manifest.json`. Check downstream replay/export compatibility.
- **D2** `runs_restart.py` vs `simulation_prepare.py`: prepare restart may reject session-auth providers (`codex_cli`), lose inherited credential scope, bypass `jobs.enqueue` / `_active_prepare_jobs`, and leave state stuck in `PREPARING` on failures.
- **D3** `runs_actions.py` vs `simulation_run_actions.py`: stop may diverge between `STOPPED` and `PAUSED`; pending cancel may report `cancelled` while registry says `failed` and worker cancellation is not requested.

Tasks:
1. Map route -> orchestration -> queue/thread -> state/registry -> persistence -> manifest for start, resume, restart, replay, stop and cancel. Keep it to a concise state-transition table.
2. Verify provider authentication, workspace scoping and idempotence of retries. Check status vs actual worker behavior, double launch and orphan recovery.
3. Locate known duplicate launch implementations and back-reference shims (`_runs_mod`, `_sim_mod`) only where they materially affect semantics.
4. Inspect available tests for race/partial failure; do not run worker processes, simulations, provider calls or network integration tests.
5. Recommend focused repairs first, then optional `RunLifecycle` abstraction only with measurable deletion of duplicated code and safe migration.

Output `audit_results/03-run-lifecycle.md`: D1–D3 status, call paths, state transition chart/table, new `D-NEW-#`, precise tests, and dependency-safe fix order. Stop.
