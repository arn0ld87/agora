# Auftrag: Tragfähigkeitsprüfung Agora

Prüfe das Repository /Volumes/T7/Projekte/agora und gib mir eine belastbare
Entscheidungsgrundlage: weiterführen, in Teilen neu bauen, komplett neu aufbauen,
einfrieren oder einstellen. Ich bin Alex, alleiniger Entwickler. Ich will ein
ehrliches Urteil, keine Schonung und keine Aufmunterung.

## Ausgangslage

- Agora ist eine lokale Multi-Agent-Analyseplattform: Dokumente -> Graph -> Personas
  -> Simulation -> Bericht. Version 0.9.9, Ziel 1.0.0. Regeln und Vokabular stehen in
  AGENTS.md und CONTEXT.md.
- Zweck: in erster Linie Portfolio- und Referenzprojekt. Ein Produkt für Dritte ist
  höchstens eine spätere Möglichkeit, kein aktuelles Ziel.
- Seit März 2026 rund 2.400 Commits. backend/app hat ca. 135k Zeilen Python, die Tests
  ca. 200k Zeilen in 795 Dateien, das Frontend ca. 140k Zeilen, dazu über 200
  Doku-Dateien und 22 ADRs. Von den letzten 300 Commits sind 105 `fix` und 51 `feat`.
- Mein Problem: Trotz dieses Aufwands läuft die Pipeline bis heute nicht zuverlässig
  durch. Ich weiß nicht, ob das an behebbaren Einzeldefekten liegt, an der Architektur
  oder am Ansatz selbst.
- Betrieb: Agora lief nie auf diesem Mac. Es lief eine Zeit lang in Docker auf
  `armserver` (aarch64) und auf einem Server, den es nicht mehr gibt. Derzeit läuft
  keine Instanz.
- Ich arbeite allein und nebenher: Umschulung bis Juni 2027, ab Januar 2027
  Vollzeitpraktikum. KI-Agenten schreiben den Großteil des Codes. Meine Zeit und meine
  Aufmerksamkeit für Reviews sind die knappe Ressource, nicht die Tippgeschwindigkeit.

## Die vier Fragen

1. Warum ist Agora unzuverlässig? Benenne die Ursachen mit Belegen und ordne jede ein:
   Einzeldefekt, Strukturproblem (Architektur, Komplexität, Kopplung) oder
   Ansatzproblem (z. B. mehrstufige LLM-Pipeline, deren Fehlerraten sich
   multiplizieren, Abhängigkeit von OASIS/CAMEL, lokale Modelle). Unterscheide dabei
   zwei Arten von Unzuverlässigkeit: Der Lauf kommt nicht durch, und der Lauf kommt
   durch, aber der Bericht trägt nicht (kaum gebundene Belege, Simulation ohne
   Einfluss auf die Aussagen).
2. Ist es sinnvoll, das Projekt fortzuführen? Beurteile das zuerst als
   Portfolio-Projekt: Was muss ein Portfolio-Stück nachweisbar können (ein
   vorführbarer Lauf von der Quelle bis zum Bericht, eine klare Geschichte, ein
   Umfang, den ein Dritter in einer halben Stunde versteht), und wie weit ist Agora
   davon entfernt? Sag auch, ob der heutige Umfang dem Portfolio-Zweck nützt oder
   schadet. Die Produktperspektive nur kurz als Ausblick.
3. Was kostet jede Option? Schätze für Fortführen bis 1.0, Teilneubau, Neuaufbau und
   "Einfrieren und als Portfolio-Stück aufbereiten" jeweils den Aufwand als Spanne in
   Arbeitswochen unter meinen realen Bedingungen, mit Angabe, wie sicher die Schätzung
   ist und woran sie hängt.
4. Ist das Projekt obsolet? Prüfe, ob es inzwischen Werkzeuge oder einfachere
   Verfahren gibt, die denselben Nutzen mit einem Bruchteil des Aufwands liefern.
   Der härteste Test: Liefert ein einzelner gut gebauter Prompt mit statischen
   Personas einen vergleichbar brauchbaren Bericht? (Im Repo als offener
   Produktnachweis geführt, Issue #765.)

## Quellen im Repo

- `Agora · Architecture Review · 2026-12-08.html` im Repo-Root (eine leicht
  abweichende Kopie liegt unter docs/audits/2026-12-08-architecture-review.html;
  kläre kurz, welche maßgeblich ist). Das Review betrachtet nur den Bericht-Pfad und
  schlägt fünf Refactoring-Kandidaten vor. Es setzt die Fortführung voraus und
  beantwortet meine Fragen nicht. Behandle seine Befunde als Hypothesen: prüfe sie am
  Code und beurteile, ob diese fünf Kandidaten die Unzuverlässigkeit überhaupt
  adressieren oder nur die Wartbarkeit.
- Frühere Audits: docs/audits/2026-09-25-technical-audit.md,
  docs/AUDIT_REPORT_MAY_2026.md, docs/audit-followup-issues.md und der ungetrackte
  Ordner agora-beam-claude-code-prompts/ (Audit-Prompts 00 bis 07 und old_audit.html).
  Wurden deren Befunde behoben, oder kehren dieselben Themen wieder?
- docs/STATUS.md, ROADMAP.md, docs/agents/release-priority.md, docs/decisions/.
- Der Code selbst. Nutze zuerst den code-review-graph (Architektur, Hubs, große
  Funktionen, Communities), dann gezielte Reads.
- Die Git-Historie: Welche Dateien und Bereiche werden immer wieder repariert? Wie
  lange haben vergleichbare Issues vom Öffnen bis zum Merge tatsächlich gebraucht?
- GitHub-Issues über `gh` (Repo arn0ld87/agora): offene Menge, Alter, Verhältnis
  geöffnet zu geschlossen über die Zeit, wiederkehrende Themen.

## Quellen auf armserver (`ssh armserver`, nur lesend)

Hier liegen die einzigen echten Laufdaten. Sie sind die wichtigste Quelle für Frage 1.

- /home/alex/agora/backend/uploads: 94 Berichte (25.07. bis 09.10.2026),
  101 Simulationen, 258 Projekte. Je Bericht u. a. meta.json, progress.json,
  outline.json, agent_log.jsonl, console_log.txt, section_NN.md, evidence_map.json,
  teils run_events.json und report-v3.json. Je Simulation u. a. run_state.json,
  simulation.log, budget_config.json und die SQLite-Datenbanken.
- Rohzählung vom 10.12.2026: von 80 Berichten mit meta.json sind 23 completed,
  51 incomplete, 4 planning, 2 failed. Simulationen: 30 running (obwohl nichts mehr
  läuft), 15 paused, 14 failed, 12 stopped, 11 ready, 3 cancelled_partial, 3 created.
  Das ist ein Startsignal, kein Befund: Trenne Entwicklungs- und Testläufe von
  ernst gemeinten Läufen, ordne jeden Lauf dem Code-Stand seines Datums zu und
  beachte, dass sich die Statusbedeutung geändert hat (INCOMPLETE als sichtbare
  Degradation erst seit #1479). Ermittle je Lauf die Stufe und den Grund des
  Scheiterns und zeige, ob die Quote über die Zeit besser, gleich oder schlechter
  wurde.
- Logs: /home/alex/agora/backend/log (OASIS, Twitter, Agent, Table) und
  /home/alex/agora/backend/logs (Tageslogs).
- Referenzlauf /home/alex/agora/agora-lauf-20260811-sim_54c1c2a6a875 mit zwei
  Berichten (deepseek, glm-5.2) und README: geeignet für die inhaltliche
  Qualitätsprüfung und den Vergleich mit der Single-Prompt-Baseline aus Frage 4.
- Übergabe-Notizen: ~/agora-uebergabe-2026-08-23.md, ~/agora-worker-*.md,
  ~/agora-local-20260930.patch. Der Checkout /home/alex/agora steht auf c7d085cd
  mit uncommitteten Änderungen; prüfe, was dort lokal abweicht und warum.
- /srv/agora-backup-20260925 und -nachher (Uploads, Postgres-Dump, Neo4j),
  /srv/agora-cutover (Baselines, Run-Registry-Archiv) und
  /srv/agora-cutover-20260925.log. Nur für root lesbar: nicht mit sudo öffnen,
  sondern bei Bedarf nachfragen.
- Docker: Images bis ghcr.io/arn0ld87/agora:sha-c7d085c und die Volumes agora_*,
  agora-demo_* und agora-supabase_* existieren noch, Container nicht.

## ChatGPT-Reviews

Ich habe mir zur Arbeit an Agora regelmäßig Bewertungen in ChatGPT geholt.

- Zugang: chatgpt.com in Chrome über die Claude-Erweiterung (dort bin ich angemeldet).
  Nur lesen, keine Nachrichten senden, nichts löschen.
- Projekt "AGORA"
  (https://chatgpt.com/g/g-p-6a70709667c4819186cdb338b6366e4d-agora/project): rund
  30 Chats vom 20.09. bis 30.10.2026, davon etwa 20 Bewertungen. Wiederkehrende Titel:
  "Agora neu bewerten" (neunmal), "Agora erneut bewerten", "Agora 1.0 Bewertung",
  "Agora Repo bewerten", "Agora Codequalität Bewerten", "Agora Lauf bewerten",
  "Agora Lauf bewerten vergleichen", "Laufbewertung im Vergleich",
  "Agora Benchmark bewerten", "Agora Eignung Prüfen", "PR Änderungen zusammenfassen".
  Das Projekt hat zusätzlich einen Reiter "Sources".
- Außerhalb des Projekts (Suche nach "Agora"): "Bewertung aktualisieren" und
  "Neue Bewertung erstellen" (29.10.), "GitHub-Stand analysieren" (27.10.),
  "Ehrliche Selbstanalyse" (14.10.), "Berichtseinstieg bewerten" und
  "Benchmarkstreitfrage erstellen" (11.10.), "Projekt Audit Bewertung" (09.10.),
  "Prompt verbessern Audit" (08.10.). Dazu die Dokumente
  Agora-Re-Audit-2026-10-29-main-94f4d02d.md und
  Agora-Antigravity-P0-Aufgaben-2026-10-29.md. Die Suche zeigt höchstens 50 Treffer;
  ältere Chats außerhalb des Projekts können fehlen.
- Drei Stichproben vom 10.12.2026 als Ausgangspunkt, nicht als Ergebnis:
  - 20.09., "Agora neu bewerten": Teilnoten Architektur 9,0/10, Job-/Failure-Architektur
    7,5/10, Simulationstreue 6,8/10 ("weiterhin problematisch").
  - 06.10., "Laufbewertung im Vergleich": Bericht report_a8fa9ff9fad0 mit 6/10
    bewertet. Die beiden Läufe davor endeten nach 8 bzw. 9 von 24 Simulationsrunden.
    Im vollständigen Lauf wurden 5 Claims validiert, alle mit Confidence low; keine
    Agentenaktion stützt einen Claim; vier Abschnitte ohne validierten Claim. Offen
    blieb, ob die Erkenntnisse aus dem Simulationsverlauf stammen oder überwiegend
    aus den nachträglichen Persona-Interviews.
  - 30.10., "PR Änderungen zusammenfassen": "Der Code ist deutlich weiter als die
    Release-Abnahme", nicht bereit für 0.10.0-rc.1, Betriebs- und Qualitätsnachweise
    fehlen, CI auf main rot.
- Behandle die Reviews als Fremdmeinungen zu Momentaufnahmen, nicht als Belege.
  Erstelle eine Zeitleiste aus Datum, Gesamt- oder Teilnote, Hauptkritik und
  empfohlenem nächstem Schritt. Prüfe daran drei Dinge: Welche Kritikpunkte tauchen
  über Wochen wiederholt auf? Steigen die Code- und Architekturnoten, während die
  Laufbewertungen stehen bleiben? Und hat jede Bewertung weitere Absicherungsarbeit
  ausgelöst, ohne dass die Laufdaten auf armserver besser wurden?

## Wo das Urteil schwierig wird

- "Zuverlässig" ist nicht definiert. Lege zu Beginn eine messbare Definition fest
  (z. B. Anteil der Läufe, die ohne Eingriff bis zu einem vollständigen Bericht mit
  gebundenen Belegen kommen) und miss sie an den armserver-Daten.
- Die schärfste Hypothese aus den Laufbewertungen: Die Simulation ist der teuerste und
  fragilste Teil der Pipeline, trägt aber kaum einen belegten Claim; der brauchbare
  Inhalt stammt aus den Persona-Interviews. Wenn das über die Läufe hinweg stimmt,
  ist Agora in seinem Kernnutzen nah an "Prompt mit Personas", und das entscheidet
  die Fragen 1 und 4. Prüfe das an den evidence_map.json und report-v3.json der
  abgeschlossenen Läufe, nicht an einem Einzelfall.
- Grüne Tests sind hier kein Qualitätsbeleg. 200k Zeilen Tests bei anhaltender
  Unzuverlässigkeit sind selbst ein Befund: Prüfe stichprobenartig, ob die Tests reales
  Pipeline-Verhalten absichern oder überwiegend Mocks und Vertragsformen.
- Der Umfang ist für ein Single-User-Portfolio-Projekt ungewöhnlich groß. Prüfe, wie
  viel davon der Kernnutzen braucht und wie viel Absicherung, Governance und
  Agenten-Prozess ist, der weitere Komplexität erzeugt hat.
- Die Laufumgebung ist Teil der Frage: aarch64, lokale Modelle über Ollama, ein
  verlorener zweiter Server. Trenne Fehler der Software von Fehlern der Umgebung und
  der Modellwahl.
- Zwei Verzerrungen ziehen in entgegengesetzte Richtungen: versunkene Kosten
  (viel Arbeit, also weitermachen) und der Reiz des sauberen Neuanfangs. Ein Neuaufbau
  mit denselben Mitteln, demselben Ansatz und denselben Abhängigkeiten reproduziert
  meist dieselben Probleme. Begründe ausdrücklich, was ein Neuaufbau anders machen
  würde und warum das die Ursachen aus Frage 1 beseitigt. Benenne, welche Teile
  übernommen würden (Verträge, Evidence-Modell, Prompts, Erkenntnisse aus den ADRs)
  und welche nicht.
- Schätze Aufwand aus der gemessenen bisherigen Geschwindigkeit dieses Projekts,
  nicht aus dem Gefühl. Wenn die Historie zeigt, dass die Restliste schneller wächst,
  als sie abgearbeitet wird, ist das die wichtigste Zahl des Berichts.

## Grenzen

- Nur lesen, lokal, auf armserver und in ChatGPT. Keine Code-Änderungen, keine
  Branches, keine Commits, keine Issues. Auf armserver nichts starten, löschen oder
  verschieben und kein sudo.
- Testläufe und Prüfbefehle im lokalen Repo sind erlaubt. Keine Pipeline-Läufe, die
  LLM-Kosten verursachen, ohne Rückfrage.
- Keine .env-Dateien, keine env.bak-Dateien und keine Secrets lesen.
- Jede zentrale Aussage braucht einen Beleg (Datei:Zeile, Commit, Issue-Nummer,
  Lauf-ID, Chat-Titel mit Datum, Messwert, Quelle). Trenne Verifiziertes klar von
  Annahmen und markiere Annahmen mit "Annahme:".

## Ergebnis

Schreibe den Bericht auf Deutsch nach docs/audits/2026-12-10-tragfaehigkeit.md und
gib mir im Chat nur die Kurzfassung. Aufbau:

1. Urteil in höchstens fünf Sätzen: eine Empfehlung, kein Sowohl-als-auch.
2. Die gemessene Zuverlässigkeit: Definition, Zahl, Verlauf über die Zeit, getrennt
   nach "Lauf kommt durch" und "Bericht trägt".
3. Ursachen der Unzuverlässigkeit, nach Gewicht sortiert, je mit Einordnung und Beleg.
4. Die Optionen im Vergleich: Fortführen bis 1.0, Teilneubau (welche Teile),
   Neuaufbau (mit welchem reduzierten Umfang), Einfrieren als Portfolio-Stück,
   Einstellen. Je Option Aufwand als Spanne, größtes Risiko, was am Ende funktioniert
   und was es fürs Portfolio bringt.
5. Antwort auf die Obsoleszenz-Frage mit den geprüften Alternativen.
6. Abbruchkriterien: Welche messbaren Ergebnisse nach welchem Zeitraum würden die
   Empfehlung kippen?
7. Die nächsten drei konkreten Schritte für die empfohlene Option.
8. Was du nicht prüfen konntest und wie stark das Urteil davon abhängt.
