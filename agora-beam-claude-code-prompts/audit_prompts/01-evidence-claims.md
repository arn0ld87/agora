# STAGE 1: Evidence integrity, provenance, consensus (A1–A5)

Read `audit_prompts/COMMON.md` and `audit_results/00-inventory.md`. Audit ONLY this subsystem. Do not edit source code.

Historical baseline (`b01f26a7`) reported five independent issues. Re-verify each with the current auditable SHA, preserving the IDs:

- **A1** `backend/app/services/report_agent/evidence_density.py`: `_supporting_entries` accepted ineligible provenance, could include manual/user-edited graph records in evidence density despite ADR-0022 and could allow inline LLM fields to override authoritative evidence-index fields. Check `supports_claim is True`, `counts_for_confidence`, inferred provenance, and precedence.
- **A2** `manager_claims.py` vs `confidence_calculator.py`: contradictory `_count_independent_sources` implementations. Two distinct chunks from same seed document incorrectly yielded two independent sources; two quotes from same persona with id/name could also diverge. Confirm deduplication on canonical document and voice identity.
- **A3** `claim_provenance.py`: `group:` fallback treated as independent persona alongside `agent:<id>`, which could inflate consensus. Distinguish group membership from unique persona identity.
- **A4** `evidence_claims.py` and `report_map_contract.py`: `has_agent_grounded_evidence` and quote/seed requirements could accept `CONTRADICTED`/`supports_claim=False` entries.
- **A5** Stakeholder-group counting might ignore `counts_for_confidence`; report-map verified gate might ignore >=2 independent qualified sources, even with match score >=0.85.

Tasks:
1. Locate **current functions/call sites**, not old lines, for evidence lookup, canonical identity, counting and verified gating.
2. Compare policy between `ReportV3`, evidence map, confidence calculation and density. Map whether common helper really controls all consumers and where divergence persists.
3. Seek existing tests; if safely executable, run only relevant isolated tests. Otherwise propose minimal table-driven cases including contradictory evidence, same-doc chunks, id/name/group variants and inline spoofing.
4. Find regressions introduced by recent PRs in this cluster; do not treat hypothetical issues as proven.
5. Assess whether a single `QualifiedClaimEvidence` service is still justified by actual duplication and deletion savings. Do NOT propose a huge refactor if a smaller fix suffices.

Write `audit_results/01-evidence.md` with A1–A5 status and evidence, new findings `A-NEW-#` if proven/suspected, tests, and proposed changes. Stop.
