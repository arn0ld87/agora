# STAGE 7: Consolidation and prioritized Antigravity handoff

Read `audit_prompts/COMMON.md`, `audit_results/00-inventory.md` and reports `01-evidence.md`, `02-thresholds-reports.md`, `03-run-lifecycle.md`, `04-personas.md`, `05-simulation-llm.md`, `06-regressionen.md` one by one. Do **NOT** run a full repository audit again, and do NOT change application source.

Goal: consolidate the reports into a current technically grounded evaluation, and produce a **copy/paste actionable task plan for Antigravity**.

Rules:
- All 17 historic findings A1..A5, B1..B2, C1..C2, D1..D3, E1..E3, F1..F2 must appear **exactly once** in a status matrix. If a stage report lacks evidence, state `NOT-VERIFIABLE` and do not guess.
- Distinguish fully fixed, partially fixed, still open, regression, not applicable and unverified. For current source path:line, use what stage audits actually verified.
- New findings are separate. Deduplicate overlapping root causes; retain cross-references.
- Never infer a test result, current SHA, PR merge or severity from memory. If inconsistent report SHAs, explicitly block consolidated conclusions until reconciled.
- Recommend minimal fixes before large refactors. Group tasks by dependencies and expected impact; no mandatory architecture rewrite based merely on line counts.

Create **two files**:

### 1. `audit_results/07-final-report.md`

Sections in German:
- Executive summary: audit SHA, remote SHA status, date, testing limits, key risks and overall assessment on 0–10 scale with transparent justification
- Latest PR table with only actually verified merges
- Matrix of **all 17 IDs**: previous claim, present status, evidence grade, current code location, corrective action
- Current novel errors and cross-component consequences
- Six architecture cluster decisions: KEEP / ADJUST / DROP with explicit benefits and risks
- Test gaps and factors preventing verification
- Realistic next sprint sequence (do not invent exact durations)

### 2. `audit_results/ANTIGRAVITY-TODO.md`

A standalone Antigravity prompt that begins:

`You are implementing fixes in Agora based on the attached independently audited findings. Do not assume any finding is still valid without rechecking current HEAD.`

Include for each prioritized issue/task:
- ID, P0–P3, scope and current file paths
- Precise observed defect and desired behavior
- Smallest implementation plan, dependencies and API compatibility concerns
- Tests to create/run and definition of done
- Suggested separate PR scope and sequencing

Important guardrails for Antigravity:
- Work in a new branch and do one logical PR at a time **after explicit authorization**; no direct push to main, no secrets, no destructive commands, no unreviewed migrations.
- Implement only technically verified and still-open issues; suspected findings require a reproduction/test first.
- Preserve backward compatibility where possible; require regression tests and readable changelog for behavior changes.
- Treat technical-debt refactoring as separate from urgent fixes unless the fix truly requires it.
- If a reported issue was already repaired by a newer PR, skip it and report why.

At the end print names of the two saved files and a <=8-line summary. STOP.
