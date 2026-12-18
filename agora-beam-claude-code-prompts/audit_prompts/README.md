# Agora-Re-Audit mit Reflection Beam in Claude Code

**Ziel:** Den letzten Agora-Architekturaudit gegen den tatsächlichen aktuellen `main`-Stand und die neuesten PRs prüfen. Alte Probleme als behoben/teilweise/offen/regressiert/nicht prüfbar einstufen, neue Risiken finden und Antigravity ein umsetzbares Backlog übergeben. **Keine Codeänderung.**

## Warum mehrere kleine Aufträge?

Beam 501B A23B MoE ist auf agentisches Coding ausgelegt und unterstützt laut Ollama bis zu 1 Mio. Kontexttokens. Das heißt nicht, dass es sinnvoll ist, das gesamte Repository in einen einzigen Prompt zu kippen. Kleine Phasen mit persistierten Ergebnissen sind überprüfbarer und sparen Cloud-Nutzung.

## Voraussetzung

- Claude Code ist installiert und kann über Ollama `beam:cloud` erreichen.
- Im Agora-Repository bestehen Leserechte sowie Zugriff auf Git/GitHub (`git`, optional `gh`).
- Dieser Ordner `audit_prompts/` liegt im Root des Agora-Repositories. Der historische HTML-Audit liegt im ZIP bereits als `audit_reference/old_audit.html` bei. Das verändert ausschließlich neu angelegte Auditdateien, nicht den produktiven Sourcecode.

## Start in Claude Code

```bash
cd /pfad/zu/agora
ollama launch claude --model beam:cloud
```

Du kannst auch deine bereits konfigurierte Beam/Claude-Code-Sitzung verwenden. Zur Kontrolle in Claude Code `/status` aufrufen. Das Modell sollte Beam und die Verbindung zu Ollama anzeigen.

## Reihenfolge: jeweils EIN Auftrag

| Phase | Eingabe in Claude Code | Ergebnis |
| --- | --- | --- |
| 0 | `@audit_prompts/00-bestandsaufnahme.md` | `audit_results/00-inventory.md` |
| 1 | `@audit_prompts/01-evidence-claims.md` | `audit_results/01-evidence.md` |
| 2 | `@audit_prompts/02-thresholds-reports.md` | `audit_results/02-thresholds-reports.md` |
| 3 | `@audit_prompts/03-run-lifecycle.md` | `audit_results/03-run-lifecycle.md` |
| 4 | `@audit_prompts/04-personas.md` | `audit_results/04-personas.md` |
| 5 | `@audit_prompts/05-simulation-llm.md` | `audit_results/05-simulation-llm.md` |
| 6 | `@audit_prompts/06-regressionen.md` | `audit_results/06-regressionen.md` |
| 7 | `@audit_prompts/07-abschluss-antigravity.md` | `audit_results/07-final-report.md` und `audit_results/ANTIGRAVITY-TODO.md` |

Zum Beispiel kannst du als **erste Nachricht** schreiben:

```text
Read @audit_prompts/00-bestandsaufnahme.md and execute ONLY this stage. Read and comply with @audit_prompts/COMMON.md. Stop after saving the requested report.
```

Für jede weitere Phase dieselbe Form mit anderer Dateinummer. **Idealerweise pro Phase `/clear` und danach den nächsten Auftrag senden**, da die Ergebnisse in Dateien stehen. So müssen frühere Chat-Nachrichten nicht mitgeschleppt werden.

## Arbeitsgrenzen

Die Agenten dürfen `audit_results/` anlegen und schreiben, **nicht** Projektquellcode, Tests, Konfiguration, Git-Index oder Remote-Branches verändern. `git fetch` wird nur zur Aktualisierung von Git-Metadaten erlaubt, **nicht** `git pull`, `checkout`, `reset`, `rebase`, `commit` oder `push`. Falls die neueste `origin/main`-Version nicht im lokalen Arbeitsbaum vorliegt, muss der Agent die Einschränkung melden statt einen alten Checkout als aktuellen Stand auszugeben.

Für Code- oder Testausführung gelten die Einschränkungen in `COMMON.md`. **Keine** Produktions- oder kostenpflichtigen Provider-Aufrufe.

## Modelleinschätzung (Stand 29.10.2026)

- Hersteller: Reflection AI
- Ollama-Modell: `beam:cloud` (Ollama-Cloud-Inferenz, keine lokale Installation der 501B-Gewichte)
- Modellkarte: 501,3B Parameter gesamt, 23,4B aktiv, Text-only, 1M nomineller Kontext, Wissensstand 30.06.2026; vorwiegend englischsprachig trainiert
- Eignet sich für CLI-Tool-Nutzung und Coding-Agenten. Prompts deshalb technisch auf Englisch, Berichte auf Deutsch.
- Die kostenlose Bereitstellung kann zeitlich oder durch Quoten begrenzt sein. Lokale Verifikation ist wichtiger als Modellbehauptungen.

Quellen: https://ollama.com/blog/reflection-beam · https://ollama.com/library/beam · https://docs.ollama.com/integrations/claude-code
