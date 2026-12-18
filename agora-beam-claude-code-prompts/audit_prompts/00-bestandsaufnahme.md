# STAGE 0: Inventory, PR deltas, baseline integrity

First read `audit_prompts/COMMON.md`. Only execute THIS stage, no further phases.

Goal: establish a verifiable *current* code reference before any audits. Repo: `arn0ld87/agora`. Historical baseline `b01f26a7`, historic changes `#1884`, `#1888`, `#1885`, `f7b73ffc`.

Procedure (execute in small steps, report errors):
1. Determine repository root, `git status --short`, exact HEAD SHA, branch, remotes, `git rev-parse b01f26a7`, and remote main SHA via safe Git/GitHub reads (`git ls-remote origin refs/heads/main` and optionally `gh` authenticated). Never silently presume checked-out HEAD == remote main.
2. If local working tree is dirty or not at latest main, do not checkout or modify it. Decide whether analysis can safely inspect current remote revision using `git show`/GitHub read-only; otherwise clearly label analysis as historical/local, and request no automatic code migration.
3. Enumerate *relevant* merged PRs since baseline using available Git or GitHub metadata, ordered by merge time. Distinguish `MERGED`, `CLOSED_UNMERGED`, and `OPEN`. PR titles are hints, not fixes. Identify linked commit(s), changed areas and expected effect.
4. Identify only the root directories and execution/test configuration necessary for the remaining stages; list likely paths and test directories. Check which CLI tools are actually available (`gh`, `git`, `rg`, `pytest`) without installing anything.
5. If `audit_reference/old_audit.html` exists, skim headings and confirm it contains six clusters and 17 historical findings; otherwise use stage checklists and explicitly mark reference unavailable.
6. Summarize risk areas and PRs requiring extra scrutiny. Record exact baseline SHA and audit SHA. Avoid reading whole repository.

Output `audit_results/00-inventory.md`:
- SHA + time + source availability + dirty-tree flag
- merged PR table with known evidence (only relevant newest PRs; do not invent counts)
- `b01f26a7..HEAD` major changes summarized per subsystem
- running/testing constraints
- unverified assumptions / offline blockers
- exact instructions to next stages on what revision is auditable

Stop after saving the file.
