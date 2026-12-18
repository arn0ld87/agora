# STAGE 4: Persona preparation, quota, checkpoint (E1–E3)

Read `audit_prompts/COMMON.md` and `audit_results/00-inventory.md`. Audit ONLY persona preparation; do not edit source.

Historical findings:

- **E1** `prepare_service_helpers.py` / `prepare_service_orchestrator.py`: cooperative cancellation in phase 2 could clear `prepare_persona_checkpoint.json` BEFORE setting `CANCELLED_PARTIAL`, preventing Resume.
- **E2** `oasis_profile_batch.py` / `oasis_profile_batch_results.py` / `prepare_quota.py`: 3 exception fallback constructors may omit `segment`, causing a quota validation error; also check `generation_source` and `identity_binding` consistency.
- **E3** `prepare_service_helpers.py`, `prepare_skeptic_profiles.py`, `persona_prepare_service.py`, `oasis_profile_batch_results.py`: `persona_identity_bindings.json` may omit synthetic skeptic profiles or be absent for `prepare_from_personas`; backfilled profiles may skip `on_profile_saved` checkpoint callback.

Tasks:
1. Trace phase-by-phase state and atomicity boundaries: reserve quota, profile generation, fallback, skeptic supplementation, identity binding output, checkpoint and cancellation/resume.
2. Compare all constructors for `OasisAgentProfile` across error paths; do not assume caught errors are harmless.
3. Inspect safe unit tests for cancellation at every phase and for quota exactness. Never trigger paid LLM generation, web calls or real preparation workflows.
4. Evaluate whether a `PersonaPreparation` invariant boundary would simplify code or only add forwarding layers.
5. Distinguish lost state, malformed output and metadata inconsistency by impact and priority.

Write `audit_results/04-personas.md` with E1–E3 status, newly identified `E-NEW-#`, trace and regression tests. Stop.
