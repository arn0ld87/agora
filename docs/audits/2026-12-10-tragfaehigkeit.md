# Agora: Tragfähigkeitsprüfung

Stand: 10.12.2026. Code-Stand: `24d57a01` (inhaltlich `main` @ `dc288a88` plus ein Doku-Commit). Laufdaten: `armserver:/home/alex/agora/backend/uploads`, nur lesend ausgewertet.

Belegarten in diesem Bericht: **Messwert** (Skriptauswertung der armserver-Artefakte), **Code** (Datei:Zeile), **Commit**, **Issue**, **Quelle** (extern). Annahmen sind mit „Annahme:" markiert. Was nicht geprüft werden konnte, steht in Abschnitt 8. Der wichtigste blinde Fleck: Die ChatGPT-Reviews waren nicht lesbar.

## 1. Urteil

Agora einfrieren und in anderthalb bis drei Wochen als Portfolio-Stück aufbereiten, mit dem bisher nie durchgeführten Baseline-Vergleich (#765) als Kernstück; nicht bis 1.0 fortführen und nicht neu bauen. Die Unzuverlässigkeit ist überwiegend kein Einzeldefekt: Die meisten Abbrüche erzeugt Agora durch eigene Gates selbst, und der teuerste Teil der Pipeline, die Simulation, stützt nur 8,7 % der validierten Claims. Die Quote wurde über die Zeit schlechter, obwohl von August bis Oktober 305 `fix`-Commits gemergt wurden: 22 von 59 Berichtsversuchen `completed` im August, 0 von 32 danach. Ein Neuaufbau mit demselben Ansatz würde das Ansatzproblem mitnehmen; ob der Ansatz einen Mehrwert gegenüber einem Prompt mit statischen Personas hat, ist nach fünf Monaten offen und lässt sich mit einem Experiment von wenigen Tagen klären. Der heutige Umfang (rund 480.000 Zeilen Code und Tests, 143.000 Zeilen Doku) schadet dem Portfolio-Zweck, weil ihn kein Dritter in einer halben Stunde versteht und kein nachvollziehbar dokumentierter Lauf dahintersteht.

## 2. Gemessene Zuverlässigkeit

### Definition

- **Z1 „Lauf kommt durch":** Eine gestartete Simulation erreicht alle geplanten Runden, und ein Bericht darauf hat alle geplanten Abschnitte ohne fehlgeschlagenen Abschnitt. Die Definition ist bewusst statusunabhängig, weil sich die Bedeutung von `incomplete` am 08.09. geändert hat (`bc456b6e`, #1479).
- **Z1 streng:** wie Z1, zusätzlich meldet Agora selbst den Bericht als `completed`.
- **Z2 „Bericht trägt":** Z1, dazu mindestens 10 validierte Claims, verteilt auf mindestens die Hälfte der Abschnitte.
- **Z2 mit Simulationsbezug:** Z2, und mindestens 20 % der Claims tragen eine Agentenaktion als Beleg. Ohne diese Bedingung unterscheidet sich der Bericht nicht von einer Auswertung aus Seed-Dokumenten und Persona-Befragung.

### Zahlen

Grundgesamtheit (Messwert): 101 Simulationsordner (05.07. bis 09.10.2026), 94 Berichtsversuche (25.07. bis 09.10.), 594 Jobs in der Run-Registry (05.07. bis 25.09.), 258 Projekte.

Je Simulation:

| Stufe | Anzahl | Anteil an 67 gestarteten |
|---|---|---|
| Simulationsordner angelegt | 101 | |
| Simulation gestartet (`run_state.json` vorhanden) | 67 | 100 % |
| alle Runden erreicht | 38 | 57 % |
| Z1: Bericht mit allen Abschnitten | 22 | 33 % |
| Z1 streng: Bericht `completed` | 15 | 22 % |
| Z2: Bericht trägt (≥ 10 Claims, ≥ halbe Abschnitte) | 17 | 25 % |
| Z2 mit Simulationsbezug (≥ 20 % Claims mit Aktion) | 5 | 7 % |

Je Berichtsversuch (94): 35 mit allen Abschnitten (37 %), 23 `completed` (24 %), 29 erfüllen Z2 (31 %), 6 erfüllen Z2 mit Simulationsbezug (6 %).

Vorstufen laut Run-Registry (Messwert): `ontology_generate` 110 completed zu 134 failed, `graph_build` 102 zu 7, `simulation_prepare` 69 zu 19, `simulation_run` 19 completed von 72, `report_generate` 70 zu 11. Die Registry meldet 70 Report-Jobs als `completed`, obwohl nur 23 Berichte den Status `completed` tragen: Job-Status und Berichtsstatus fallen auseinander.

### Verlauf

| Zeitraum | Berichtsversuche | `completed` | alle Abschnitte | Z2 |
|---|---|---|---|---|
| Juli (ab 25.) | 3 | 1 | 1 | 1 |
| August, 1. Hälfte | 44 | } 22 | 17 | 14 |
| August, 2. Hälfte | 15 | | 10 | 9 |
| September, 1. Hälfte | 16 | 0 | 3 | 3 |
| September, 2. Hälfte | 9 | 0 | 1 | 0 |
| Oktober (bis 09.) | 7 | 0 | 3 | 2 |

Simulationen, die alle Runden erreichten: Juli 0 von 13, August 26 von 51, September 10 von 31, Oktober 2 von 6.

Befund: Die Quote wurde nicht besser. Der letzte Bericht mit Status `completed` stammt vom 18.08.2026, 04:53 (`report_cc2ef45da5e9`). Danach folgten 33 Versuche ohne einen einzigen `completed`. Auch statusunabhängig fiel der Anteil vollständiger Berichte von 46 % (August) auf 22 % (September und Oktober zusammen, 7 von 32).

### Einschränkungen der Messung

- Entwicklungs- und ernst gemeinte Läufe lassen sich nicht sauber trennen: 242 von 258 Projekten heißen „Unnamed Project". Die Fragestellungen sind aber durchweg echte Szenarien (Klinikverbund Falkenbrück 25 Berichtsversuche, KI-Azubi-Match 13, Nordwerk/Helios 10). Annahme: Fast alle Läufe waren Verifikationsläufe auf einer Handvoll Szenarien, also ernst gemeinte Versuche, die Pipeline durchzubringen.
- Wiederholte Starts innerhalb von Minuten blähen die Versuchszahl auf (Beispiel: sechs Versuche in 17 Minuten am 11.08. gegen dieselbe Persona-Schwelle). Die Zählung je Simulation gleicht das aus.
- Nach dem 25.09. liegen Berichtsmetadaten nicht mehr als `meta.json` vor (Umzug nach PostgreSQL); der Status stammt dort aus `progress.json`.
- Seit dem 09.10. gibt es keine Laufdaten. Der Code-Stand danach (unter anderem #1818, #1838, #1778) ist an echten Läufen ungeprüft.

## 3. Ursachen, nach Gewicht

### 3.1 Die Simulation trägt den Bericht nicht (Ansatzproblem)

- Von 1.069 validierten Claims tragen 93 (8,7 %) eine Agentenaktion als Beleg, nur 2 stützen sich allein darauf. 666 (62 %) tragen ein Persona-Interview, 807 (75 %) ein Seed-Dokument (Messwert, alle `evidence_map.json`, ohne den Altbericht `report_…122ab2`).
- Auf Belegebene: 2.083 gebundene Interview-Belege, 2.565 Seed-Belege, 140 Aktionsbelege.
- Jeder Bericht bekommt genau 8 Simulationsaktionen und 4 Netzwerkmetriken in den Evidence-Pool, unabhängig davon, ob die Simulation 350 oder 1.900 Aktionen erzeugt hat (Messwert: 8 in jedem der 54 Evidence-Maps). Ursache: `sample_actions_timeseries(eligible_actions, k=8)`, [agent_evidence.py:221](../../backend/app/services/report_agent/agent_evidence.py), seit `d550cc82` vom 29.04.2026. Ausgewählt wird je Zeitabschnitt der längste Beitrag, nicht der thematisch passende ([sections.py:117-155](../../backend/app/services/report_agent/sections.py)).
- Die Report-Tools `insight_forge`, `panorama_search` und `quick_search` sehen keine Simulationsposts, weil die Graph-Aktualisierung aus der Simulation per Default aus ist ([simulation_run_start.py:373](../../backend/app/api/simulation_run_start.py)) und das Frontend sie fest auf `false` setzt ([useSimulationControl.ts:99](../../frontend/src/composables/run/simulation/useSimulationControl.ts)).
- Das Interview bekommt Profil, Fragestellung und die letzten 8 eigenen Aktionen mit je höchstens 240 Zeichen, aber keine gesehenen Posts und kein Memory ([interview_direct.py:178-226, 514-547](../../backend/app/services/sim/interview_direct.py)). Es ist damit sehr nah an „Prompt mit Persona".
- Die Kennzahl `simulation_share` in `report-v3.json` verdeckt das: Sie zählt ein Interview als Simulationsbeleg ([claim_qualification.py:64-68](../../backend/app/services/report_agent/claim_qualification.py), [evidence.py:88](../../backend/app/services/report_agent/evidence.py)). Über 21 Berichte: 365 validierte Claims, 203 „mit Simulationsbeleg", aber nur 10 mit Aktionsbeleg.
- Selbst im Bericht mit den meisten Aktions-Claims (`report_f096b6f959d5`, 21 von 33) hängt derselbe eine Kommentar („Republican CREATE_COMMENT … round 9") als Zusatzbeleg an mehreren Claims, die im Kern Seed-Aussagen wiederholen. Ein „validierter Claim" dort lautet: „Die Simulation erzeugt über die Plattform Agora eine Reihe synthetischer Personas".
- Der Suchpfad `search_simulation_actions` (#1778, `e6f00979`, 04.10.) sollte das ändern. Die vier Berichte vom 04.10. zeigen weiterhin 8 Aktionen im Index und 1 bis 6 Aktions-Claims von bis zu 69. Annahme: Entweder lief dort noch der ältere Stand, oder die Stichwortsuche fand nichts.

Einordnung: Das bestätigt die schärfste Hypothese aus den Laufbewertungen über alle Läufe, nicht nur im Einzelfall. Agora ist in seinem belegten Kernnutzen heute nah an „Seed-Dokumente plus Persona-Befragung".

### 3.2 Der Bericht trägt auch nach eigenem Maßstab nicht (Ansatzproblem, teils Struktur)

- Confidence aller Claims in `report-v3.json`: 631-mal `low`, 6-mal `medium`, nie `high` (Messwert). Die Hartanker aus ADR-0002 funktionieren als Bremse, aber das System hat in drei Monaten keinen einzigen Claim erzeugt, der sie besteht.
- Gate-Protokoll: 6.057-mal `no_supporting_evidence → moved_to_hypotheses`, dazu 537 weitere Verschiebungen zu Hypothesen. Auf einen validierten Claim kommen rund sechs herabgestufte Aussagen.
- Gleiche Simulation, gleicher Evidence-Pool, anderes Berichtsmodell: andere Hauptkonfliktlinie (Referenzlauf `agora-lauf-20260811-sim_54c1c2a6a875`, README: glm-5.2 nennt Honorarkräfte gegen Geschäftsführung, deepseek Geschäftsführung gegen Betriebsrat; beide 0 validierte Claims in Abschnitt 1).

Der Fließtext der Berichte liest sich flüssig; belegt ist davon ein kleiner Teil, und der stammt nicht aus der Simulation.

### 3.3 Selbst gesetzte Gates sind der häufigste Abbruchgrund (Strukturproblem)

Abbruchgründe der 70 laut `progress.json` nicht abgeschlossenen Berichtsversuche (Messwert, `progress.json` und `meta.error`; ein Versuch ist dort `completed`, in `meta.json` aber `incomplete`):

| Grund | Anzahl | Art |
|---|---|---|
| „Persona-Mindestanzahl nicht erreicht: N/M" | 25 | Gate |
| „N/M Sections erfolgreich. Fehlgeschlagen: …" (LLM-Aufrufe scheitern) | 13 | Laufzeitfehler |
| „Fehlende Pflichtabschnitte: Executive Summary, …" | 12 | Gate |
| „Inhaltliche Vollständigkeit unzureichend — fehlende Aspekte: …" | 7 | Gate |
| „Report generation incomplete" und Ähnliches | 6 | unklar |
| hängt in `generating`/`planning` | 5 | Abbruch, Restart |
| `EvidenceMapModel`-Validierungsfehler (`medium verlangt agent_quote und seed_corpus`) | 2 | Gate |

Mindestens 46 von 70 Abbrüchen (66 %) sind Gate-Entscheidungen, keine Abstürze.

- Der Persona-Floor ist eine harte Schwelle von 20 ([contract_constants.py:20](../../backend/app/services/report_agent/contract_constants.py)), per Env nicht konfigurierbar. Er wird erst nach der Simulation geprüft: Läufe mit 17 oder 18 von 20 Personas haben die komplette Simulation bezahlt und scheitern dann am Bericht. Die Vorabprüfung seit #1818 (`5ef6952d`, 10.10.) greift vor den Berichtskosten, aber weiterhin nach den Simulationskosten ([report_generation.py:334-367](../../backend/app/services/report_generation.py)).
- Der Requirement-Checker (`e68d532a`, 24.08., #1302) prüft das fertige Markdown per Regex auf Stichworte wie `fr[üu]hwarn` ([requirement_checker.py:144-158](../../backend/app/services/report_agent/requirement_checker.py)); jeder fehlende Aspekt ist blockierend. Seit seiner Einführung hat kein Bericht bestanden; bei 7 ansonsten vollständigen Berichten ist er der dokumentierte Grund. Dass er die alleinige Ursache für die Null seit dem 18.08. wäre, ist nicht belegt.
- Im Berichtspfad gibt es aktuell 22 harte Gates; darunter setzt jeder einzelne Eintrag im `degradation_log` den Bericht auf `INCOMPLETE` ([output_contract.py:281-284](../../backend/app/services/report_agent/output_contract.py)).
- Zwei Gates wurden wieder entfernt, nachdem sie Läufe gekostet hatten: „Simulation-Floor 30" (eingeführt 17.05., entfernt 19.08., 7 Simulationen blockiert) und „Fehlende Pflichtabschnitte" (eingeführt 10.05., entfernt 10.10., 12 Berichte blockiert).

Einordnung: Jede Absicherung ist einzeln begründbar. Zusammen multiplizieren sie die Ausfallwahrscheinlichkeit einer ohnehin mehrstufigen LLM-Pipeline. Das Muster: Ein Lauf oder ein Review zeigt eine Schwäche, ein neues Gate macht sie sichtbar, die Quote sinkt.

### 3.4 Mehrstufige LLM-Pipeline mit sich multiplizierenden Fehlerraten (Ansatzproblem)

- Ontologie: 134 von 244 Jobs fehlgeschlagen, davon 73 mit „ontology generation could not be completed" und 60 durch Prozess-Neustart.
- Berichtsabschnitte: 13 Berichte mit fehlgeschlagenen Abschnitten, darunter fünf mit 0 von 7.
- Simulation: Provider-Fehler im Subprozess (Rate-Limit nach 3 Versuchen, `Function tools with reasoning_effort are not supported for gpt-5.6-luna`, `KeyError: 'mbti'`).
- Die Berichte liefen über mindestens 25 verschiedene Modelle (Registry: deepseek-v4-flash 16, gemini-3.6-flash 12, gpt-5.6-luna 7, glm, MiniMax, kimi, qwen …). Jedes Modell hat eigene Eigenheiten bei strukturierten Ausgaben; unterstützt werden 11 Provider über 3 Transportarten ([provider_types.py:69-84](../../backend/app/contracts/provider_types.py)).

Einordnung: Bei fünf Stufen mit je 80 bis 90 % Erfolgsquote kommt rechnerisch ein Drittel bis die Hälfte der Läufe durch. Das passt zur gemessenen Z1 von 33 %. Lokale Modelle sind nicht die Ursache: Nur 2 Report-Jobs liefen über ein Ollama-Modell.

### 3.5 Langläufer im Webprozess und OASIS-Subprozess (Strukturproblem, teils Umgebung)

- 14 Simulationen endeten mit `Process exit code: -9`, 14 mit „Server closed, simulation terminated", 8 mit „Prozess-Neustart während des Runs" (Messwert).
- Prepare, Report und Graph-Build laufen weiter als `threading.Thread(daemon=True)` im Webprozess ([jobs/__init__.py:162](../../backend/app/jobs/__init__.py)); die Reconciliation (#1476) markiert verwaiste Läufe seit 08.09. ehrlich als fehlgeschlagen, rettet sie aber nicht. Der Out-of-Process-Worker (#1551) ist offen.
- Annahme: Exit-Code −9 ist überwiegend Speicherlimit oder Container-Stopp auf `armserver` (es existiert `docker-compose.meinserver.yml.bak-memlimit-20260925`). Das ist Umgebung, trifft aber auf eine Architektur, die einen Neustart nicht übersteht. Deploys während laufender Jobs haben einen Teil der Abbrüche selbst verursacht.

### 3.6 Tests sichern Form, nicht Verhalten (Strukturproblem)

- 772 Testdateien, 201.834 Zeilen; 516 davon (67 %) arbeiten mit Mocks, Patches oder Fakes.
- Kein Test durchläuft die Pipeline real von Dokument bis Bericht, auch nicht mit aufgezeichneten LLM-Antworten. Der einzige mehrstufige Smoke läuft mit LLM-Stub, leerem Graphen und 50 von Hand angelegten Stub-Personas, ohne OASIS ([minimal-report.spec.ts:4-31](../../frontend/tests/e2e/minimal-report.spec.ts), [e2e-smokes.yml:84](../../.github/workflows/e2e-smokes.yml)).
- Integrationstests sind per Default ausgeschlossen ([pyproject.toml:167](../../backend/pyproject.toml)); genau ein Eval-Test ruft ein echtes Modell und läuft nur manuell.
- In einer Zufallsstichprobe von 28 Testdateien (Seed 20261210): 0 Integration, 0 End-to-End.

Einordnung: Deshalb konnten 705 `fix`-Commits grün gemergt werden, ohne dass sich die Laufquote verbesserte. Die Gates und Tests prüfen, ob der Code seinen Verträgen entspricht, nicht ob ein Lauf durchkommt.

### 3.7 Prozess erzeugt Umfang schneller als Nachweis (Strukturproblem)

- 2.215 Commits ohne Merges; meistreparierte Dateien sind Buchführung: `docs/STATUS.md` 204 `fix`-Commits, `CHANGELOG.md` 140. Dahinter `report_agent/workflow.py` 40, `run_parallel_simulation.py` 35, `oasis_profile_generator.py` 31; alle drei werden über fünf bis sechs Monate hinweg immer wieder repariert.
- Issues: 603 geöffnet, 565 geschlossen, Median der Durchlaufzeit 0,5 Tage; 328 am selben Tag geschlossen. PRs: 1.215 gemergt, Median 0,4 Stunden von Öffnung bis Merge. Bei dieser Taktung ist ein inhaltliches Review durch eine Person nicht möglich.
- Die offene Restliste wuchs von 1 (April) auf 38 (Oktober), in fünf von sieben Monaten netto positiv. Wichtiger als diese Zahl: Die 14 Freigabekriterien für 1.0.0 in `ROADMAP.md:179-193` sind alle offen, darunter Baseline-Vergleich, Ops-Nachweis und öffentlicher Referenzfall.
- Geschlossene Issues sind kein Wirksamkeitsnachweis: #1345, #1301, #1400 (Evidence-Kalibrierung), #1323 und #1236 (Simulationstreue) wurden im September geschlossen; die Läufe vom 04.10. zeigen weiterhin fast ausschließlich `low` und kaum Aktionsbelege.
- Seit dem 10.11. gibt es keinen Merge auf `main`, seit dem 29.10. kein neues Issue. CI auf `main` ist seit dem 10.11. rot (Schritt „Run frontend bun audit"), „CVE Monitor" und „CLI-Binaries anheben" scheitern seit Wochen jeden Lauf.

### 3.8 Was die fünf Refactoring-Kandidaten des Reviews vom 08.12. leisten

Maßgebliche Datei: `docs/audits/2026-12-08-architecture-review.html`. Die Kopie im Repo-Root unterscheidet sich nur in 16 Zeilen CSS; Annahme: Die `docs/audits`-Fassung ist die korrigierte.

| Kandidat | Befund am Code | Wirkung auf Zuverlässigkeit |
|---|---|---|
| 1 Beleg-Qualifikation an einer Stelle | teilweise richtig (doppelte Konstante in `claim_qualification.py:84` und `attribution_guard.py:46`) | Wartbarkeit |
| 2 Abschnitt als typisierter Zustand | richtig (`_pending_*`-Attribute an vielen Stellen) | Wartbarkeit, Testbarkeit |
| 3 Subprozess-Dispatcher für Budget | Dateien und Größen stimmen, Logik nicht geprüft | Wartbarkeit |
| 4 Frontend-Zustandsautomat | richtig | UI-Robustheit |
| 5 Eine Settings-Grenze | richtig | Wartbarkeit |

Keiner der fünf adressiert die Ursachen 3.1 bis 3.5. Nur zwei betreffen überhaupt den Berichtspfad.

### 3.9 Frühere Audits: behoben oder wiederkehrend?

- Wiederkehrend über mehrere Audits: Daemon-Threads und prozesslokale Registry (Code-Review 17.05., Audit 25.09., weiterhin offen, #1551), Simulationsbeitrag und Simulationstreue (Audit 25.09. BLOCKER-005, #1304, #1778; die Stichprobe von 8 besteht), Produktnachweis und Reproduzierbarkeit (#765 seit 18.07. offen, ältestes offenes Issue), verstreute Beleg-Qualifikation (Audit Ende Oktober, Review Dezember).
- Aus dem Mai-Audit weiterhin offen: doppelte `_MODEL_CONTEXT_HEURISTICS` ([llm/context.py:28](../../backend/app/llm/context.py), [scripts/agent_tools.py:1643](../../backend/scripts/agent_tools.py)), duplizierter Twitter/Reddit-Runner, 356 `except Exception`.
- Behoben: Alias-Auflösung (#1470), PG-Client in CI, ADR-0022-Bypass, Resume mit erzwungenem `parallel`.

Muster: Einzelbefunde werden zügig geschlossen. Die drei Strukturthemen, die über die Tragfähigkeit entscheiden, stehen seit Mai, Juli und September auf jeder Liste.

## 4. Optionen im Vergleich

Aufwand in Arbeitswochen zu je rund 8 Stunden. Annahme: So viel Zeit hast Du bis Ende Dezember; ab dem Vollzeitpraktikum im Januar eher die Hälfte, dann verdoppeln sich die Kalenderwochen. Die Schätzungen stützen sich auf die gemessene Historie: PRs entstehen in Stunden, aber die Laufquote hat sich in drei Monaten mit 305 `fix`-Commits nicht verbessert, und für ein Viertel der Zeit seit Juli lief keine Instanz.

| Option | Aufwand | Sicherheit | Größtes Risiko | Was am Ende funktioniert | Wert fürs Portfolio |
|---|---|---|---|---|---|
| Fortführen bis 1.0 | 25 bis 50 Wochen | niedrig | 1.0 wird erreicht, ohne dass der Bericht trägt; der Baseline-Vergleich fällt am Ende negativ aus | formale Kriterien, vielleicht ein stabiler Lauf | gering bis negativ: mehr Umfang, gleiche offene Kernfrage |
| Teilneubau | 8 bis 14 Wochen | niedrig bis mittel | Simulationsteil wird ersetzt, der Mehrwert bleibt trotzdem aus | schlankere Pipeline, deren Bericht tatsächlich aus den Agenteninteraktionen stammt | mittel, falls der Baseline-Vergleich vorher positiv war |
| Neuaufbau, reduziert | 5 bis 9 Wochen | mittel | Wiederholung desselben Ansatzproblems in kleinerem Code | ein Kommandozeilenwerkzeug: Dokumente → Personas → Debattenrunden → Bericht mit Zitaten | mittel: verständlich, aber ohne die Geschichte dahinter austauschbar |
| **Einfrieren und aufbereiten** | **1,5 bis 3 Wochen** | **mittel bis hoch** | die Fallstudie wird nicht fertig, weil ab Januar die Zeit fehlt | ein aus den vorhandenen Artefakten dokumentierter Lauf von Quelle bis Bericht, ein Baseline-Vergleich, eine Fallstudie; keine laufende Instanz | hoch: klare Geschichte, messbares Ergebnis, überschaubar |
| Einstellen | 0 bis 0,5 Wochen | hoch | fünf Monate Arbeit ohne vorzeigbares Ergebnis | nichts | keiner |

Woran die Schätzungen hängen:

- **Fortführen:** 14 offene 1.0-Kriterien; allein der RC verlangt sieben Tage ohne P0/P1, der Ops-Nachweis einen frischen Host. Die eigentliche Unsicherheit ist 3.1: Dafür gibt es kein Issue, das das Problem löst, nur Epics (#1843, #1844). Untergrenze nur, wenn der Baseline-Vergleich sofort positiv ausfällt.
- **Teilneubau:** Ersetzt würden OASIS/CAMEL-Subprozess, Twitter- und Reddit-Aktionsraum und der Aktions-Sampler durch eine direkte, rundenbasierte Persona-Debatte, deren sämtliche Beiträge durchsuchbar im Evidence-Pool liegen. Gates würden zu Warnungen, bis auf die fünf Hartanker. Übernommen: Verträge in `backend/app/contracts/`, Evidence-Modell, Claim-Extraktion und Binding, Prompts, Graph-Ingestion. Hängt daran, ob die Kopplung im `report_agent` (25 Lazy-Shims, 65 `_wf.*`-Zugriffe) das Herauslösen zulässt.
- **Neuaufbau:** Anders wäre nur der Umfang: ein Provider, kein Neo4j, kein Web-Frontend, keine Run-Registry, keine Budgets, ein Skript mit aufgezeichneten LLM-Antworten als echtem End-to-End-Test. Das beseitigt 3.3 bis 3.7. Es beseitigt 3.1 und 3.2 nicht, weil diese am Ansatz hängen. Deshalb lohnt er erst nach dem Baseline-Vergleich.
- **Einfrieren:** Braucht keinen neuen Agora-Lauf. Die Agora-Seite des Vergleichs sind die 23 vorhandenen `completed`-Berichte aus dem August samt Simulation und Evidence-Map; die Quelldokumente der dafür vorgesehenen Läufe liegen noch auf `armserver` (geprüft am 10.12., siehe Abschnitt 7). Neu erzeugt werden nur die Single-Prompt-Berichte. Die Agora-Instanz wieder in Betrieb zu nehmen wäre eine Fortsetzung der Reparaturarbeit und gehört nicht zu dieser Option.

Was ein Portfolio-Stück können muss, und der Abstand heute:

| Anforderung | Stand |
|---|---|
| ein nachvollziehbarer Lauf von Quelle bis Bericht | als Artefakte vorhanden (letzter `completed`-Bericht 18.08.), aber nicht aufbereitet; live vorführbar ist nichts, keine Instanz läuft |
| eine klare Geschichte | fehlt; README beschreibt ein Produkt, STATUS und ROADMAP eine Release-Abnahme |
| in 30 Minuten verständlich | nein; 135.000 Zeilen Backend, 141.000 Frontend, 202.000 Tests, 143.000 Doku, 22 ADRs |
| belegter Nutzen | fehlt; Baseline-Vergleich nie durchgeführt |

Der Umfang schadet. Ein Prüfer sieht entweder nur die Oberfläche oder er sieht 2.400 überwiegend von Agenten geschriebene Commits, 1.215 PRs mit einer Median-Liegezeit von 24 Minuten und eine rote CI. Für einen Fachinformatiker Systemintegration ist ohnehin der Betriebsteil das Stärkere: Compose-Stack, Backup und Restore-Drill, CI, Cutover auf PostgreSQL.

Produktausblick: Ohne positiven Baseline-Vergleich gibt es kein Produkt. Kommerzielle Anbieter (Synthetic Users, Artificial Societies) besetzen die Nische bereits, und die Forschung zu synthetischen Befragten zeigt die Grenzen des Ansatzes (Abschnitt 5).

## 5. Ist Agora obsolet?

Kurz: als Werkzeug weitgehend ja, als Untersuchungsgegenstand nein.

- **Der härteste Test ist nicht bestanden, weil er nie stattfand.** #765 ist seit dem 18.07. offen und heute das älteste offene Issue; `docs/2026-10-13-v0.9.7-release-notes.md:75` und `docs/paper/agora-evidence-chain-audit.md:182` führen den fehlenden Vergleich selbst als Lücke. Der Ersatz #1662 ist ebenfalls offen.
- **Die Laufdaten sprechen gegen einen großen Vorsprung.** 91 % der validierten Claims kommen ohne Simulationsaktion aus; die Interviews sind Persona-Prompts mit acht kurzen Zeilen eigenem Verlauf. Annahme: Ein einzelner gut gebauter Prompt mit denselben Seed-Dokumenten und zwanzig statischen Personas liefert einen inhaltlich vergleichbaren Bericht. Belegt ist das nicht; es ist die Hypothese, die das Experiment in Abschnitt 7 prüft.
- **Upstream wurde unabhängig getestet.** Agora ist ein Fork von MiroFish (`NOTICE`: Commits bis 24.03.2026). WPP Research verglich MiroFish mit einem einzelnen Modellaufruf bei identischer Eingabe und fand keinen zusätzlichen Signalgewinn durch den Schwarm, dazu ein fragiles Setup ([Quelle](https://cms.research.wpp.com/?p=1700)). Der Test betraf Kursprognosen, nicht Stakeholder-Analysen; die Aussage ist ein Indiz, kein Beweis. Ein Überblick ([Quelle](https://pasqualepillitteri.it/en/news/21443/does-mirofish-really-work-agent-swarm-alternatives)) hält fest, dass weder MiroFish noch das OASIS-Paper eine Validierung gegen reale Ergebnisse vorlegen.
- **Die Forschung zu synthetischen Befragten** berichtet Homogenisierung zur Modalantwort, verzerrte Zusammenhänge zwischen Merkmalen und fehlende Konstruktvalidität ([Li et al., „Das Man"](https://arxiv.org/pdf/2507.02919), [„Plausible but Not Valid"](https://arxiv.org/pdf/2608.14606), [„When Synthetic Users Fail"](https://arxiv.org/pdf/2607.26348)). Die Preprints sind teils nicht begutachtet. Agora behauptet keine Vorhersage, aber „plausible Reaktionen sichtbar machen" unterliegt denselben Grenzen.
- **Geprüfte Alternativen:** einzelner Prompt mit statischen Personas (Stunden statt Monate, kein Betrieb), Persona-Interviews ohne Simulation (entspricht dem tragenden Teil von Agora), Deep-Research-Funktionen der großen Assistenten für die Dokumentauswertung, kommerzielle Dienste für synthetische Nutzer. Keine davon liefert Agoras Evidence-Gating mit Provenance; das ist der Teil mit Eigenwert.

Was nicht obsolet ist: das Evidence-Modell (Claim, Hypothese, Data Gap, Hartanker), die ehrliche Degradation und die Erkenntnis aus den Laufdaten. Eine Pipeline, die ihre eigenen Aussagen zu 85 % als unbelegt zurückstuft und nie `high` vergibt, ist als Messinstrument interessanter denn als Produkt.

## 6. Abbruchkriterien

Die Empfehlung kippt, wenn eines davon eintritt:

1. **Baseline-Vergleich positiv (prüfbar nach 1 bis 2 Wochen):** In mindestens zwei von drei Szenarien schneidet der Agora-Bericht nach der vorab festgeschriebenen Rubrik (Konfliktlinien, Gegensätze zwischen Gruppen, konkrete Bedingungen, Beleglage) um mindestens zwei Punkte besser ab als der Single-Prompt-Bericht, und er enthält mindestens einen Befund aus dem Simulationsverlauf, der im Single-Prompt-Bericht fehlt (Regel in `2026-12-10-baseline/README.md`). Dann ist der Teilneubau die richtige Option, nicht das Einfrieren.
2. **Simulationsanteil steigt (nur mit einem neuen Agora-Lauf prüfbar, also optional und nur mit Deiner Freigabe):** Mit aktivem `search_simulation_actions` tragen mindestens 30 % der validierten Claims eine Agentenaktion, und mindestens ein Claim erreicht `medium` über Aktionsbelege. Dann ist 3.1 behebbar und kein Ansatzproblem.
3. **Zeit:** Ist die Aufbereitung nach sechs Kalenderwochen nicht fertig, Repository mit einer Seite Befund archivieren und einstellen.

Umgekehrt gilt: Fällt der Vergleich wie erwartet neutral oder negativ aus, ist das kein Grund zum Einstellen, sondern das Ergebnis der Fallstudie.

## 7. Die nächsten Schritte

Kein Schritt startet die Agora-Pipeline neu. Eine frühere Fassung dieses Berichts sah einen Vorführlauf mit drei Läufen hintereinander vor; das ist gestrichen, weil es Reparaturarbeit an einem System wäre, das eingefroren werden soll.

1. **Baseline-Experiment (#765) mit den vorhandenen Berichten, drei bis fünf Tage.** Die Agora-Seite existiert bereits; neu ist nur je Szenario ein Single-Prompt-Bericht aus demselben Quelldokument mit zwanzig statischen Personas, mit demselben Modell wie der Agora-Bericht. Bewertet wird nach einer vorab festgeschriebenen, zählenden Rubrik; eine Verblindung ist wegen Länge und Aufbau der Berichte nicht möglich. Kosten: drei Modellaufrufe; braucht Deine Freigabe. Vorgesehene Szenarien (Quelldokumente am 10.12. auf `armserver` unter `backend/uploads/projects/<id>/files/` vorgefunden):

   | Szenario | Agora-Bericht | Simulation | Projekt (Quelldokument) |
   |---|---|---|---|
   | Klinikverbund AURORA | `report_cc2ef45da5e9` | `sim_aeba43fc4665` | `proj_5624aa1422aa` (20,8 kB) |
   | KI-Azubi-Match Dortmund | `report_c14aaa8957a3` | `sim_27b7cdf207ab` | `proj_db171b3e6097` (7,8 kB) |
   | Domainmigration | `report_fb5dfaf69ffa` | `sim_e8afc73f0ad1` | `proj_41e4baaa551a` (25,7 kB) |

   Prompt, Rubrik und Entscheidungsregel sind in [`2026-12-10-baseline/`](2026-12-10-baseline/README.md) festgeschrieben. Ausgewählt sind Berichte mit vollständigen Abschnitten und validierten Claims (13, 35 und 46); das bevorzugt Agora. Einschränkung: Die Agora-Berichte stammen vom Code-Stand August; der Vergleich sagt nichts über spätere Stände.
2. **Fallstudie schreiben und Repository einfrieren, eine Woche.** README auf eine Seite: was Agora tut, ein Lauf zum Nachvollziehen aus den vorhandenen Artefakten (Quelldokument, Simulation, Bericht, Evidence-Map), die Messwerte aus Abschnitt 2 und 3, das Ergebnis des Baseline-Vergleichs, was Du anders machen würdest. `main` grün machen oder die roten Workflows abschalten, Dependabot-PRs schließen, Tag setzen, Repository archivieren. Für das FISI-Portfolio einen zweiten kurzen Text zum Betriebsteil.
3. **Optional, nur bei Lust: Evidence-Prüfung herauslösen.** Dokumente plus Text hinein, je Aussage „belegt / Hypothese / Lücke" mit Fundstelle heraus, ohne Simulation, Personas und Neo4j. Vorher an einer Stichprobe von Hand prüfen, ob die Herabstufungen stimmen: 631-mal `low`, 6-mal `medium` und nie `high` kann Strenge bedeuten oder einen Defekt. Vergleichbare Prüfer gibt es bereits; das wäre ein Lernstück, kein Produkt. Aufwand nicht geschätzt.

## 8. Nicht geprüft

| Lücke | Grund | Einfluss auf das Urteil |
|---|---|---|
| ChatGPT-Reviews (Projekt „AGORA" und Einzelchats), Zeitleiste der Noten | Claude-Erweiterung in Chrome nicht verbunden; im eingebauten Browser keine Anmeldung bei chatgpt.com | mittel: Die drei Prüffragen (wiederkehrende Kritik, steigende Codenoten bei stehenden Laufnoten, Absicherungsarbeit ohne bessere Läufe) sind nur über Deine drei Stichproben und die Laufdaten beantwortet. Die Laufdaten stützen die dritte Frage unabhängig: 305 `fix`-Commits von August bis Oktober, Quote gesunken. Das Urteil hängt nicht an den Reviews |
| Baseline-Vergleich selbst | hätte Modellaufrufe und eine Bewertung durch Dich gebraucht | hoch: einziger Befund, der die Empfehlung in Richtung Teilneubau kippen kann |
| Läufe mit dem Code-Stand nach dem 09.10. | keine Instanz, keine Laufdaten | mittel: #1818, #1838 und #1778 könnten Gate-Abbrüche und Simulationsanteil verbessert haben |
| `/srv/agora-backup-*`, `/srv/agora-cutover` | nur für root lesbar | gering |
| inhaltliche Qualität der Berichte über Stichproben hinaus | zwei Berichte und der Referenzlauf gelesen, der Rest nur über Kennzahlen | mittel |
| Trennung Entwicklungs- und Ernstläufe | keine Kennzeichnung in den Daten | gering bis mittel: betrifft die absolute Quote, nicht den Trend und nicht die Evidence-Herkunft |
| Ursache der Exit-Codes −9 | keine Kernel- oder Docker-Logs ausgewertet | gering |
| Wirksamkeit von `search_simulation_actions` | am Code gelesen, an Läufen nicht nachweisbar | mittel, siehe Abbruchkriterium 2 |
| Testklassifikation | Stichprobe per Signalsuche, nicht jede Datei vollständig gelesen; kein `pytest --collect-only` | gering |
| Zuordnung Kernpipeline zu Absicherung im Code | Regex-Heuristik, Spanne 33 bis 41 % Kern, 19 bis 31 % Absicherung | gering |
| Anteil KI-generierten Codes | aus Autorenzeilen nicht ableitbar | keiner |

Externe Recherche lief über die normale Websuche, weil SearXNG und die Firecrawl-Suche nicht antworteten.
