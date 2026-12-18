# Baseline-Prompt (festgeschrieben am 10.12.2026)

Dieser Prompt wird je Szenario genau einmal an das Modell geschickt, ohne Werkzeuge, ohne Nachfragen, ohne Nachbesserung. Nach dem ersten Baseline-Aufruf wird er nicht mehr geändert. Wird er doch geändert, sind alle drei Szenarien neu zu erzeugen und die Änderung ist in `README.md` zu vermerken.

Platzhalter:

| Platzhalter | Inhalt | Quelle |
|---|---|---|
| `{FRAGESTELLUNG}` | Feld `simulation_requirement`, unverändert | `reports/<report_id>/meta.json` |
| `{GLIEDERUNG}` | Abschnittstitel des Agora-Berichts, nummeriert | `reports/<report_id>/meta.json`, `outline.sections[].title` |
| `{QUELLDOKUMENT}` | Quelldokument, unverändert | `projects/<project_id>/files/*.md` |

Es gibt keine Systemnachricht. Der gesamte Text unterhalb der Linie ist die eine Benutzernachricht.

---

Du erstellst einen Analysebericht über die voraussichtlichen Reaktionen der betroffenen Gruppen auf ein Vorhaben. Grundlage ist ausschließlich das Quelldokument am Ende dieser Nachricht. Du sagst kein Verhalten vorher; Du arbeitest plausible Reaktionen, Konflikte, Bedingungen und Lücken heraus.

## Fragestellung

{FRAGESTELLUNG}

## Vorgehen

1. Lies das Quelldokument vollständig.
2. Lege zwanzig Personas an, die die im Dokument genannten oder erkennbar betroffenen Gruppen abdecken. Jede Persona bekommt Rolle, Interessenlage, Kenntnisstand und eine erwartete Grundhaltung zum Vorhaben. Verteile die Personas so, dass auch Minderheitenpositionen und Gruppen ohne eigene Stimme im Dokument vertreten sind. Organisationen, Orte und Konzepte sind keine Personas.
3. Durchdenke für jede Persona die erste Reaktion auf das Vorhaben und dann, wie sie auf die Reaktionen der anderen Personas antwortet. Achte auf Bündnisse, Gegensätze innerhalb einer Gruppe, Eskalationen und Punkte, an denen eine Haltung kippt.
4. Schreibe den Bericht mit genau diesen Abschnitten in dieser Reihenfolge:

{GLIEDERUNG}

## Regeln für den Bericht

- Jede Tatsachenaussage über das Vorhaben stützt sich auf das Quelldokument. Nenne die Fundstelle in Klammern (Abschnittsüberschrift oder ein kurzes wörtliches Zitat).
- Aussagen über Reaktionen der Personas sind Ergebnis Deiner Überlegung in Schritt 3 und keine Tatsachen. Kennzeichne sie als Hypothese und nenne die Persona oder Gruppe, von der sie ausgeht.
- Fehlt im Quelldokument eine Information, die für die Fragestellung nötig wäre, benenne das als Datenlücke. Erfinde keine Zahlen, Namen, Termine oder Zitate.
- Stelle Gegensätze zwischen Gruppen und innerhalb von Gruppen ausdrücklich dar, statt sie zu einer Durchschnittsmeinung zu glätten.
- Nenne Bedingungen konkret: unter welcher Voraussetzung welche Gruppe ihre Haltung ändert.
- Schreibe auf Deutsch, sachlich, ohne Einleitung und ohne Schlussformel. Umfang: so viel, wie die Fragestellung braucht, höchstens 4.000 Wörter.

Hänge nach dem letzten Abschnitt unter der Überschrift `## Anhang: Personas` die Liste der zwanzig Personas an (je eine Zeile).

## Quelldokument

{QUELLDOKUMENT}
