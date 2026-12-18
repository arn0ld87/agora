# Startprompt für Beam in Claude Code

```text
You are running in Claude Code with Reflection Beam through Ollama. Operate exclusively as a read-only software auditor on the current Agora repository. Read @audit_prompts/COMMON.md and @audit_prompts/00-bestandsaufnahme.md. Execute ONLY stage 0. Save the report as audit_results/00-inventory.md. No application source changes, no external provider calls, no commits/pushes, no unsafe tests. Report in German. Stop after the report and a concise completion summary.
```

Fortsetzung nach jeder Phase, im nächsten Claude-Code-Kontext:

```text
Read @audit_prompts/COMMON.md and @audit_prompts/01-evidence-claims.md. Execute ONLY the selected stage using the saved stage-0 audit SHA. Write the specified audit_results Markdown report. Do not edit source code. Stop after completion.
```

Tausche `01-evidence-claims.md` für weitere Phasen durch den nächsten Dateinamen aus der Tabelle in `README.md` aus.
