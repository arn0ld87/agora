# AGENTS.md

Verbindliche Regeln fuer Codex, Claude Code, MiniMax Code und jede andere Agent-Runtime in diesem
Repository. Diese Datei ist die kanonische Quelle: `CLAUDE.md` importiert sie und ergaenzt nichts.

## Projekt

Agora: lokale Multi-Agent-Analyseplattform fuer simulierte DACH-Stakeholder-Reaktionen. Flask/Python 3.14, Pydantic v2, Vue 3/TypeScript, Neo4j, Redis. Single User, `0.9.9` Stability Beta, naechster Schnitt `0.10.0-rc.1`, Ziel `1.0.0`. Produktversion verbindlich in `VERSION`, Release-Stand in `docs/STATUS.md`.

## Evidence-Gating (ADR-0002) — 5 Hartanker

**IMPORTANT: Diese Anker duerfen NIE ohne `docs/decisions/0002-supersedes.md` + User-Sign-off geschwaecht werden.**

1. `<evidence_gating priority="hard">`-Block in `backend/app/services/report_prompts/sections.py:31`
2. Hedge-Snapshot `backend/tests/eval/snapshots/evidence-gating-hedge-words.txt`
3. Enum `EvidenceSourceKind` in `backend/app/contracts/report_contract.py`
4. Validator `cross_stakeholder_for_high`
5. Validator `reject_inferred_in_high_confidence`

## Contracts-first

Jede Aenderung beginnt beim Vertrag (`backend/app/contracts/`), nie beim Consumer. Kein Dataclass, kein Inline-Schema, kein handgeschriebenes Dict fuer API-Grenzen.

## Arbeitsweise

1. Eigener Branch, atomarer PR. Nie direkt auf `main`.
2. Jeder Verhaltensfix bringt einen Regressionstest mit.
3. Vor Push: `bash scripts/pre-push-gate.sh [backend|frontend|schemas]`.
4. Changelog-Fragment in `changelog.d/<nr>-<slug>.md` — nie `CHANGELOG.md` direkt.
5. Istzustand in `docs/STATUS.md` synchronisieren (Test-Zaehler ausgenommen).
6. Aenderungen an Persistenz, Migrationen, Env-Defaults oder Compose-Stack ziehen `docs/runbooks/upgrade.md` im selben PR nach.

## Verboten

- Secrets in Code, Logs, Fixtures, Dokumentation
- `--no-verify` ohne explizite Freigabe
- Provider-Detection-Heuristiken neben `registry.py::detect_provider`
- `print()` statt strukturiertem Logging
- Abgeschwaechte Assertions / globale Skips um Tests gruen zu machen
- Neue Produktbereiche ausserhalb der aktuellen Roadmap-Stufe

## Issue-Orchestrierung

- `/agora-next-task`: ein Issue, ein Worker (`isolation: worktree`), ein lokaler Commit, dann PR.
- `/agora-batch-issues`: maximal fuenf unabhaengige Issues parallel, je eigener Worktree und PR.
- Worker pushen nicht. Der Lead verifiziert Diff, Tests und Gate selbst.
- **Review-Gate:** Regressionstest + gruenes `pre-push-gate.sh` genuegen fuer die lokale Schnellpruefung. CI-Smoke-Gates bleiben erforderlich; fuer lokale Vollverifikation `GATE_FULL=1` setzen. Kein RED/GREEN-Protokoll, keine Mutationstests.
- **Review-Kommentare, auch von Bots (Codex, CodeRabbit):** Jeder Kommentar MUSS einzeln im Thread beantwortet werden: behoben (mit Commit-Hash) oder begründet zurückgewiesen. Danach den Thread auflösen ([`docs/runbooks/pr-workflow.md`](docs/runbooks/pr-workflow.md) §9). Stilles Übergehen ist nicht zulässig.
- **Reviewer-Subagent:** optional. Der Lead zieht einen hinzu wenn der Diff unklar ist (Schema-Migration, Rueckwaertskompatibilitaet). Ein ausbleibendes APPROVE blockiert nicht.
- **Ist-Zustand:** `/agora-next-task` ruft `agora-opus-reviewer` auf. Beide Varianten (mit/ohne `-m3`) existieren parallel bis [#803](https://github.com/arn0ld87/agora/issues/803) konsolidiert.

## Subagent-Routing

| Aufgabe | Modell | Subagent |
|---------|--------|----------|
| Architektur, Cross-Layer, ambige Specs | Lead | keiner |
| Abschlussreview (bei Lead-Trigger) | `opus` | `agora-opus-reviewer` |
| Backend-Refactor, Pydantic, Provider | `sonnet` | `agora-refactor-worker-m3` |
| Tests, FSM, E2E, Persona-Quoten | `sonnet` | `agora-test-worker-m3` |
| Vue, Pinia, Zod, A11y | `sonnet` | `agora-frontend-worker-m3` |
| Evidence/Wording-Audit | `sonnet` | `agora-evidence-auditor-m3` |
| Doku, CHANGELOG, ADR-Drafts | `sonnet` | `agora-doc-worker-m3` |

Lead-Trigger: Layer 0, Cross-Layer, Prompt-Semantik, Security, Auth, Secrets, Datenmigration, Provider-Routing, ambige Specs.

## Parallelitaet

Bis zu fuenf Issues parallel nur wenn: keine Abhaengigkeit, keine geteilten Dateien/Contracts, unabhaengig testbar. Bei Unsicherheit: eins nach dem anderen. Max fuenf schreibende Worker gleichzeitig.

## Pre-Commit-Gate

Scope-abhaengig, sequentiell mit Exit 0:

```bash
# Backend
cd backend && uv run pytest tests/contracts/ -x -q && uv run python -m app.contracts.dump_schemas --check && uv run ruff check . && uv run mypy app

# Schemas-only (kein Ruff/mypy)
cd backend && uv run pytest tests/contracts/ -x -q && uv run python -m app.contracts.dump_schemas --check

# Frontend
cd frontend && bun run test && bun run check

# Cross-Layer: beide Bloecke nacheinander
```

Bei Schema-Drift: `dump_schemas` ohne `--check` rendern, in denselben Commit aufnehmen.

## Pre-Push-Gate

```bash
bash scripts/pre-push-gate.sh [backend|frontend|schemas]
```

Ohne Scope = vollstaendig. Runbook: [`docs/runbooks/pre-push-gate.md`](docs/runbooks/pre-push-gate.md).

## Worktree-Pfad

Manuell angelegte Worktrees: `/Volumes/T7/Worktrees/agora/<slice-id>/`. T7-Mount pruefen (`test -d /Volumes/T7`). `/private/tmp` ist fuer neue Worktrees verboten (Runbook: [`docs/runbooks/worktree-strategy.md`](docs/runbooks/worktree-strategy.md)). Harness-isolierte Worker (`isolation: worktree`) nutzen `.claude/worktrees/agent-<id>/` — der Lead legt fuer sie keinen T7-Pfad an.

## Architektur-SSoT (Schnellreferenz)

| Konzept | Kanonischer Pfad |
|---------|-----------------|
| API-Vertraege | `backend/app/contracts/` (Pydantic v2) |
| Provider-Detection | `backend/app/llm/providers/registry.py::detect_provider` |
| Strukturierte LLM-Calls | `backend/app/llm/client.py::LLMClient.chat_json` mit Pydantic-Schema |
| Embedding-Config | `backend/app/services/embedding_configuration_store.py` → JSON in `AGORA_DATA_DIR` |
| Frontend-Spiegel | `frontend/src/contracts/` + generierte `schemas/` |

Roher `OpenAI`-Client fuer JSON-Outputs ist verboten (umgeht Provider-Detection, strict-mode, Repair-Logik).

## Dokumentationshierarchie

| Prio | Datei | Inhalt |
|------|-------|--------|
| 1 | [`README.md`](README.md) | Produkt, Setup, Release-Linie |
| 2 | [`docs/STATUS.md`](docs/STATUS.md) | verifizierter Istzustand |
| 3 | [`ROADMAP.md`](ROADMAP.md) | Release-Reihenfolge und Freigabekriterien |
| 4 | [GitHub Issues](https://github.com/arn0ld87/agora/issues) | ausfuehrbare Tasks |

Lade bei Bedarf (nicht staendig im Kontext):

- [`CONTEXT.md`](CONTEXT.md) — Laufzeit-Mechanik, Artefaktformen, Evidence-Modell. Laden bei: Run-Beobachtung, -Auswertung, -Debugging, Evidence-Arbeit.
- [`docs/agents/architecture-ssot.md`](docs/agents/architecture-ssot.md) — Single-Sources-of-Truth fuer Vertraege, Provider, Routing. Laden bei: Architektur- oder Vertragsfragen.
- [`docs/agents/commands.md`](docs/agents/commands.md) — Setup, Build, Pruefbefehle. Laden bei: Ersteinrichtung oder unbekanntem Befehl.
- [`docs/agents/release-priority.md`](docs/agents/release-priority.md) — aktuelle Milestone-Prioritaet. Laden bei: Priorisierungsfragen.
- [`docs/agents/tool-pipeline.md`](docs/agents/tool-pipeline.md) — Tool-Reihenfolge und Token-Effizienz. Laden bei: grossflaechiger Codebase-Analyse.
- [`docs/decisions/`](docs/decisions/) — ADRs. Laden wenn eine Architekturentscheidung beruehrt wird.
- [`docs/runbooks/`](docs/runbooks/) — Operative Anleitungen (PR-Workflow, Pre-Push-Gate, Worktree-Strategie, Subagent-Routing).

## Code-Review-Graph (CRG)

Dieses Projekt hat einen persistenten Knowledge Graph. Graph-Tools VOR Grep/Glob/Read verwenden.

| Aufgabe | Tool |
|---------|------|
| Code finden | `semantic_search_nodes` |
| Aenderungs-Impact | `get_impact_radius` |
| Code-Review | `detect_changes` + `get_review_context` |
| Abhaengigkeiten | `query_graph` (callers_of/callees_of/imports_of/tests_for) |
| Architektur | `get_architecture_overview` + `list_communities` |
| Refactoring planen | `refactor_tool` |

Grep/Glob/Read nur als Fallback wenn der Graph die Information nicht hat.

## Agent-Runtime-Konfiguration

Regeln, die nur fuer eine konkrete Runtime gelten:

- **Claude Code:** `.claude/settings.json` ist versioniert und bewusst gepflegt. Aenderungen nur auf Anweisung. `.claude/settings.local.json` ist maschinenspezifisch und nicht zu committen.
- **Gemeinsam:** Pre-Commit- und Pre-Push-Gates werden manuell ausgefuehrt, nicht per Hook.
