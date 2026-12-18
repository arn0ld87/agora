# STAGE 6: PR-driven regression sweep and architecture quality

Read `audit_prompts/COMMON.md`, `audit_results/00-inventory.md`, and short conclusions of reports `01`–`05`. Audit ONLY areas newly changed since the baseline or conspicuously omitted by earlier stages. Do not duplicate existing issue discussions unless new evidence changes their status.

Tasks:
1. Select up to **8** high-risk recently merged PRs or newly changed components based on actual diff size, interface changes, security/persistence criticality and weak tests. State selection reason; fewer is fine. If remote PRs cannot be inspected, use available `git log` and say so.
2. For each PR, inspect just changed files and directly affected callers/test fixtures. Identify new logical faults, broken contracts, unsafe status transitions, dropped fields, security/auth regressions and silent fail-open behavior. Prefer risk-driven depth to a large inventory of speculative warnings.
3. Check whether the old architecture assessment was too strict about file size or too lenient about `sys.modules`, self:any, cyclic adapters, duplicated state machines and direct dependency on monkeypatch tests. Use the deletion test: what *concrete* duplicated behavior disappears if a new interface is adopted?
4. Check important issues from GitHub only if they are referenced by the current code/PR diff (do not turn old issue lists into assertions). Note dead ends.
5. Verify where tests are missing, stale or falsely reassuring. Do not run unsafe tests.
6. Produce at most ten truly novel findings, each with current path:line and grade; if none, say so.

Output `audit_results/06-regressionen.md` with audited PR set, new findings `R-NEW-#`, architectural findings, tests, confidence and limitations. Stop.
