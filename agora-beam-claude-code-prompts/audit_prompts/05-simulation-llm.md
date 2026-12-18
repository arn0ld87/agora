# STAGE 5: Simulation runtime and LLM transport (F1–F2)

Read `audit_prompts/COMMON.md` and `audit_results/00-inventory.md`. Audit ONLY simulation runtime and provider resolution; do not edit source.

Historical findings:

- **F1** `backend/scripts/sim_runtime/platform_runner.py` vs `backend/scripts/run_parallel_simulation.py`: SinglePlatformRunner `_create_model` may pass raw Ollama endpoint without `/v1` and yield 404, pass cloud-incompatible `num_ctx`, misconfigure Gemini thought signatures / `GEMINI_API_KEY`, and prioritize `LLM_MODEL_NAME` env unexpectedly over explicit config.
- **F2** SinglePlatformRunner vs parallel path: omitted Redis live feed events, missing `post_id` for round-zero logs, missing `augment_profile_with_stance`, and stale text-based `create_tool_aware_loop` instead of native CAMEL `FunctionTool` attachments.

Tasks:
1. Compare effective provider parameters, tool wiring, event emissions and persistence on **single platform** (`twitter` or `reddit`) vs **parallel** simulation.
2. Verify base-URL normalization for local Ollama vs Ollama cloud, model-specific capability flags and environment precedence. No live provider requests.
3. Trace event schema and UI consumer of Redis feed, round-zero post linking and replay/export expectations.
4. Investigate any recent PRs touching these two code paths and verify resulting behavior.
5. Assess code-level sharing only where it eliminates duplicates without breaking scheduling/runner-specific behavior.

Write `audit_results/05-simulation-llm.md` with F1, F2 status, new `F-NEW-#`, exact current code references, regression tests and prioritized fixes. Stop.
