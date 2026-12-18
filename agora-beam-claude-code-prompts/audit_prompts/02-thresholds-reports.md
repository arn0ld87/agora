# STAGE 2: Thresholds and report persistence (B1–B2, C1–C2)

Read `audit_prompts/COMMON.md` and `audit_results/00-inventory.md`. Audit ONLY threshold and report pipeline modules. Do not edit source.

Historical findings:

- **B1** `threshold_provenance.py`: prefilled `evidence_refs` / valid seed `evidence_id` could bypass `_text_carries_threshold` and numeric `coverage_ratio == 1.0` via early `continue`, leaving invented numeric thresholds verified.
- **B2** `threshold_deviation.py`: treating `deviates_from` links as undirected connected components could hide contradictions between siblings (e.g. 8 vs 12 weeks deviating from common 4-week baseline). Differentiate ancestry/linkage from numeric consistency and contextual compatibility.
- **C1** `section_pipeline_runner.py`, `section_pipeline_steps.py`, `agent_section_saving.py`, `workflow_finalization.py`: `SectionMetadata` `risks`, `timeline`, `next_steps` extracted from unchecked raw prose before claim gating could retain rejected facts. Check whether finalized metadata is independently validated against accepted claims.
- **C2** `section_pipeline_steps.py`, `workflow.py`: persisted-section restore allegedly forced `quote_validation_failed=False` and omitted stored `structured_metadata` / `section.metadata` during Resume.

Tasks:
1. Trace numeric-threshold extraction -> provenance binding -> finalization -> report serialization, and metadata section -> claim gating -> persisted form -> resume -> downstream consumer.
2. Inspect tests for unsupported numbers, units, siblings, contradictory evidence, unbound quotes, metadata reconstruction.
3. Identify PR changes that materially fixed or regressed these invariants; identify current file/line anchors.
4. Propose smallest fix per issue; for deeper refactoring, specify an explicit interface boundary and deletion test.
5. Document incomplete guarantees even where original bug seems fixed.

Output `audit_results/02-thresholds-reports.md` with B1, B2, C1, C2, new findings `BC-NEW-#`, evidence, regression tests, recommendations. Stop.
