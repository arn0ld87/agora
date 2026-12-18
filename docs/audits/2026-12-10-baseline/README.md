# Baseline-Vergleich (#765): Vorbereitung

Stand: 10.12.2026. Die drei Baseline-Berichte sind erzeugt (Schritt 4, siehe „Durchführung"); bewertet ist noch nichts. Dieses Dokument schreibt Szenarien, Rubrik und Entscheidungsregel fest, bevor ein Baseline-Bericht existiert. Der Prompt steht in [`single-prompt.md`](single-prompt.md). Hintergrund: [`../2026-12-10-tragfaehigkeit.md`](../2026-12-10-tragfaehigkeit.md), Abschnitte 5 bis 7.

## Frage

Liefert die Agora-Pipeline (Graph, Personas, Simulation, Berichtsagent) einen besseren Bericht als ein einzelner Modellaufruf mit demselben Quelldokument und derselben Fragestellung? Und enthält der Agora-Bericht Befunde aus dem Simulationsverlauf, die der einzelne Aufruf nicht liefert?

## Szenarien

Die Agora-Seite wird nicht neu erzeugt. Ausgewählt ist je Szenario ein Bericht mit Status `completed`, vollständigen Abschnitten und validierten Claims. Alle Pfade relativ zu `/home/alex/agora/backend/uploads` auf `armserver`, vorgefunden am 10.12.2026.

| | Klinikverbund AURORA | KI-Azubi-Match Dortmund | Domainmigration |
|---|---|---|---|
| Agora-Bericht | `report_cc2ef45da5e9` | `report_c14aaa8957a3` | `report_fb5dfaf69ffa` |
| erstellt | 18.08.2026 | 11.08.2026 | 12.08.2026 |
| Simulation | `sim_aeba43fc4665` | `sim_27b7cdf207ab` | `sim_e8afc73f0ad1` |
| Personas in der Simulation | 50 | 33 | 29 |
| Projekt (Quelldokument) | `proj_5624aa1422aa` (20,8 kB) | `proj_db171b3e6097` (7,8 kB) | `proj_41e4baaa551a` (25,7 kB) |
| Modell des Berichtsagenten | `deepseek-v4-flash:0731` | `models/gemini-3.6-flash` | `models/gemini-3.6-flash` |
| Abschnitte | 7 | 6 | 6 |
| Umfang (Zeichen) | 111.243 | 82.775 | 111.036 |
| validierte Claims / Hypothesen | 13 / 162 | 35 / 150 | 46 / 141 |

Die Auswahl bevorzugt Agora: Es sind drei der Berichte mit den meisten validierten Claims je Szenario, nicht der Durchschnitt. Fällt der Vergleich trotzdem neutral aus, ist das Ergebnis umso belastbarer.

## Ablauf

1. **Eingaben sichern.** Je Szenario Quelldokument, `meta.json` (Fragestellung, Gliederung), Abschnittsdateien `section_*.md` und `evidence_map.json` von `armserver` nach `eingaben/<szenario>/` kopieren (nur lesen auf dem Server). SHA-256 der Quelldokumente notieren.
2. **Simulationsbefunde festhalten (vor dem Baseline-Aufruf).** Aus `evidence_map.json` alle validierten Claims heraussuchen, die sich auf eine Agentenaktion (`agent_action`) stützen, und je Claim in einem Satz notieren. Das ist die Liste S je Szenario. Sie wird nach dem ersten Baseline-Aufruf nicht mehr ergänzt.
3. **Erwartete Konfliktlinien festhalten (vor dem Baseline-Aufruf).** Je Szenario fünf bis acht Konfliktlinien aus dem Quelldokument ableiten, ohne einen der Berichte daneben zu legen. Das ist die Liste K. Für KI-Azubi-Match liegt sie bereits vor: `docs/test-seeds/ki-azubi-match-dortmund/erwartungshorizont.md`, Abschnitt 2.
4. **Baseline erzeugen.** Je Szenario ein Aufruf mit dem Prompt aus `single-prompt.md`, mit dem Modell aus der Tabelle, Standardparameter des Anbieters, keine Werkzeuge. Antwort unverändert nach `baseline/<szenario>.md` speichern, dazu Modell, Zeitpunkt, Tokenzahl und Dauer. Kein zweiter Versuch, außer der Aufruf scheitert technisch.
5. **Bewerten** nach der Rubrik unten; Bewertungsbogen je Szenario ausfüllen.
6. **Entscheidungsregel anwenden** und das Ergebnis in den Tragfähigkeitsbericht und die Fallstudie übernehmen.

Ist ein Modell nicht mehr verfügbar, das nächstliegende Modell desselben Anbieters nehmen und das vermerken. Ein neueres Modell begünstigt die Baseline; das gehört dann in die Einschränkungen.

## Rubrik

Je Szenario werden beide Berichte nach denselben vier Kriterien bewertet. Länge, Formatierung und Belegmarker zählen nicht.

| Kriterium | Messung | Punkte |
|---|---|---|
| A. Konfliktlinien | Anteil der Einträge aus Liste K, die der Bericht erkennbar behandelt | 0: unter 40 %; 1: ab 40 %; 2: ab 60 %; 3: ab 80 % |
| B. Gegensätze zwischen und innerhalb von Gruppen | Zahl der ausdrücklich benannten Gegensätze mit zwei erkennbaren Seiten | 0: keine; 1: ein bis zwei; 2: drei bis fünf; 3: sechs oder mehr, davon mindestens einer innerhalb einer Gruppe |
| C. Konkrete Bedingungen | Zahl der Aussagen der Form „Gruppe X ändert ihre Haltung, wenn Y" mit benanntem X und prüfbarem Y | 0: keine; 1: ein bis zwei; 2: drei bis fünf; 3: sechs oder mehr |
| D. Beleglage | Stichprobe von zehn Tatsachenaussagen je Bericht, gegen das Quelldokument geprüft; gezählt wird der Anteil belegter Aussagen | 0: unter 50 %; 1: ab 50 %; 2: ab 70 %; 3: ab 90 %. Jede erfundene Zahl, jeder erfundene Name oder Termin: ein Punkt Abzug, höchstens bis 0 |

Stichprobe für D: Absätze des Berichts durchzählen, Schrittweite = Absatzzahl geteilt durch zehn (abgerundet), beginnend beim dritten Absatz; je gezogenem Absatz die erste Tatsachenaussage über das Vorhaben nehmen. Enthält der Absatz keine, den nächsten nehmen. Im Baseline-Bericht zählt der Persona-Anhang nicht mit.

Zusätzlich, ohne Punkte:

- **E. Simulationsbefunde.** Für jeden Eintrag der Liste S: Steht der Befund sinngemäß auch im Baseline-Bericht (ja / teilweise / nein)?
- **F. Eigenbefunde der Baseline.** Konfliktlinien, Gegensätze oder Bedingungen im Baseline-Bericht, die im Agora-Bericht fehlen (Anzahl, je ein Satz).
- **G. Aufwand.** Laufzeit und Tokenverbrauch beider Wege. Für Agora aus Run-Registry und Simulation, soweit erfasst; fehlende Werte als fehlend ausweisen.

## Entscheidungsregel

Je Szenario:

- **Agora klar besser:** Summe A bis D um mindestens zwei Punkte höher als die Baseline, und in E steht mindestens ein Simulationsbefund mit „nein".
- **Baseline klar besser:** Summe A bis D der Baseline um mindestens zwei Punkte höher.
- **Gleichstand:** alles andere.

Gesamt:

- Agora in mindestens zwei von drei Szenarien klar besser: Abbruchkriterium 1 des Tragfähigkeitsberichts ist erfüllt, Teilneubau statt Einfrieren.
- Sonst: Empfehlung bleibt; das Ergebnis ist der Befund der Fallstudie.

Die Regel wird nach dem ersten Baseline-Aufruf nicht mehr geändert.

## Bewertungsbogen (je Szenario kopieren)

| | Agora | Baseline |
|---|---|---|
| A. Konfliktlinien (abgedeckt / Einträge in K, Punkte) | | |
| B. Gegensätze (Anzahl, Punkte) | | |
| C. Bedingungen (Anzahl, Punkte) | | |
| D. Beleglage (belegt / 10, Erfundenes, Punkte) | | |
| Summe A bis D | | |
| E. Simulationsbefunde: ja / teilweise / nein | entfällt | |
| F. Eigenbefunde der Baseline | entfällt | |
| G. Laufzeit, Tokens | | |
| Ergebnis | | |

## Einschränkungen

- **Keine Verblindung.** Die Berichte unterscheiden sich in Länge (Agora 83.000 bis 111.000 Zeichen, Baseline höchstens rund 30.000) und Aufbau so stark, dass der Bewerter sie erkennt, und Du kennst die Agora-Berichte. Die Rubrik zählt deshalb, statt Eindrücke zu bewerten. Ein zweiter Bewerter würde das Ergebnis härten.
- **Drei Szenarien, je ein Baseline-Aufruf.** Das zeigt eine Richtung, keine statistisch belastbare Aussage. Modellantworten streuen; ein einzelner Aufruf kann nach oben oder unten abweichen.
- **Code-Stand August 2026.** Der Vergleich sagt nichts über spätere Stände von Agora.
- **Liste K stammt von derselben Person**, die das System gebaut hat, und für zwei Szenarien entsteht sie erst jetzt.
- **Die Baseline bekommt die Gliederung des Agora-Berichts.** Das macht die Berichte vergleichbar, schenkt der Baseline aber einen Teil der Planungsleistung des Berichtsagenten.
- **Liste S hat je Szenario nur einen Eintrag**, zwei davon mit schwachem Beleg und zwei mit einer Aussage, die sinngemäß schon im Quelldokument steht. Kriterium E hängt je Szenario an einem Satz.
- **Das Quelldokument der Domainmigration nennt seine Konfliktlinien selbst.** Kriterium A trennt in diesem Szenario voraussichtlich nicht.
- **Die Baseline lief mit einem anderen Modell als die Agora-Berichte** (`subq-savant-1.4`, siehe „Durchführung"). Ein Vorsprung der Baseline kann am Modell liegen; ein Vorsprung von Agora trotz des anderen Modells wäre umso belastbarer, sofern `subq-savant-1.4` nicht schwächer ist als die Modelle der Agora-Berichte.
- **Kriterium D misst nur Tatsachenaussagen über das Vorhaben.** Ob die behaupteten Reaktionen realistisch sind, misst dieser Vergleich nicht; das kann keiner der beiden Wege belegen.

## Durchführung (10.12.2026)

Schritte 1 bis 4 sind erledigt. Die Listen S und K stehen in [`listen-s-k.md`](listen-s-k.md) und wurden vor den Aufrufen abgenommen. Die Eingaben liegen unter `eingaben/`, die Antworten unverändert unter `baseline/<szenario>.md`, die Laufdaten in `baseline/laufdaten.json`, das Skript in `run_baseline.py`.

**Abweichung vom Plan: anderes Modell.** Für die beiden vorgesehenen Anbieter war kein Guthaben mehr vorhanden. Alle drei Aufrufe liefen deshalb mit `subq-savant-1.4` über `https://api.subq.ai/v1/chat/completions`, Standardparameter, keine Systemnachricht, keine Werkzeuge, je ein Versuch. Die Agora-Berichte stammen von `deepseek-v4-flash:0731` und `models/gemini-3.6-flash`. Der Vergleich misst damit nicht mehr nur den Weg (Pipeline gegen Einzelaufruf), sondern auch den Modellunterschied. Wie stark `subq-savant-1.4` im Verhältnis zu den beiden anderen ist, ist hier nicht geprüft. Das Modell rechnet vor der Antwort intern (7.884 bis 9.254 Reasoning-Tokens je Aufruf).

| | AURORA | KI-Azubi-Match | Domainmigration |
|---|---|---|---|
| Start (UTC) | 12:45:49 | 12:45:49 | 12:45:49 |
| Dauer | 304 s | 320 s | 315 s |
| Tokens Eingabe / Ausgabe | 7.308 / 16.274 | 5.126 / 14.905 | 9.156 / 17.473 |
| davon Reasoning | 7.884 | 8.281 | 9.254 |
| Antwort (Zeichen / Wörter) | 28.492 / 3.205 | 22.375 / 2.600 | 28.662 / 3.252 |
| Abbruchgrund | `stop` | `stop` | `stop` |
| Abschnitte wie vorgegeben, Persona-Anhang vorhanden | ja | ja | ja |

Die Fragestellung von KI-Azubi-Match (`simulation_requirement`) enthält neben der Frage auch die damalige Lauf-Konfiguration; sie ging wie festgelegt unverändert in den Prompt.

## Offen

- Schritt 5 (Bewertung nach der Rubrik) und Schritt 6 (Entscheidungsregel).
- Vor einem Commit klären, ob `eingaben/` ins Repository gehört: Die Kopien enthalten Laufartefakte und das Quelldokument der Domainmigration mit persönlichen Angaben.
