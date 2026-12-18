# Projekt AURORA  
## Entscheidungsdossier zur geplanten Einführung eines KI-gestützten Triage- und Dokumentationssystems

**Organisation:** Städtischer Klinikverbund Falkenbrück  
**Stand des Dossiers:** 12. August 2026  
**Geplanter Produktivstart:** 15. Oktober 2026  
**Standorte:** Falkenbrück-Mitte, Falkenbrück-Nord, Kinderklinik Süd  
**Beschäftigte:** ca. 3.400  
**Notaufnahmefälle pro Jahr:** ca. 118.000

---

# 1. Ausgangslage

Der Städtische Klinikverbund Falkenbrück plant unter dem Projektnamen **AURORA** die Einführung des Systems **Nexora Triage Assist**.

Das System soll medizinisches Personal in den Notaufnahmen unterstützen.

AURORA soll insbesondere:

- vorhandene Patientendaten aus dem Krankenhausinformationssystem analysieren,
- Symptome und bekannte Vorerkrankungen zusammenführen,
- eine vorgeschlagene Dringlichkeitsstufe anzeigen,
- fehlende oder widersprüchliche Informationen markieren,
- Entwürfe für Teile der medizinischen Dokumentation erzeugen,
- auffällige Medikamentenkombinationen hervorheben.

Die endgültige Entscheidung über die Behandlung soll laut Projektbeschreibung immer bei medizinischem Personal liegen.

Das System soll zunächst an den Standorten Falkenbrück-Mitte und Falkenbrück-Nord eingeführt werden.

Die Kinderklinik Süd ist nicht Bestandteil der ersten Einführungsphase.

---

# 2. Vorstandsvorlage vom 2. Juli 2026

**Quelle: VORSTAND-2026-07-02-A**

Die Geschäftsführung empfiehlt einen Produktivstart zum 15. Oktober 2026.

Als wesentliche Gründe werden genannt:

1. steigende Patientenzahlen,
2. Personalmangel,
3. zunehmender Dokumentationsaufwand,
4. erwartete Kostensenkungen,
5. mögliche Qualitätsverbesserungen.

Die Vorlage enthält folgende Aussage:

> „Die bisherigen Tests zeigen eine Beschleunigung der Triage um durchschnittlich 23 Prozent.“

Weiter heißt es:

> „Eine Verschiebung über den 31. Oktober hinaus gefährdet voraussichtlich Fördermittel in Höhe von 1,8 Millionen Euro.“

Nach Einschätzung der Geschäftsführung könne AURORA mittelfristig den Bedarf an zusätzlichem administrativem Personal reduzieren.

Für das erste Betriebsjahr werden Einsparungen von rund **720.000 Euro** prognostiziert.

Die Berechnung basiert auf:

- reduziertem Dokumentationsaufwand,
- weniger externen Schreibdiensten,
- effizienterer Personaleinsatzplanung,
- vermiedenen Überstunden.

Eine konkrete Personalreduzierung sei derzeit nicht vorgesehen.

---

# 3. Auswertung des technischen Pilotversuchs vom 18. Juni 2026

**Quelle: PILOT-TECH-2026-06-18**

Am Standort Falkenbrück-Mitte wurde zwischen dem 3. und 14. Juni ein Test mit historischen und teilweise parallel erhobenen Echtdaten durchgeführt.

Teilgenommen haben:

- 14 Ärztinnen und Ärzte,
- 9 Pflegekräfte.

Ausgewertet wurden 486 Fälle.

Ergebnis:

- durchschnittliche Zeit bis zum Abschluss der medizinischen Dokumentation: minus 23 Prozent,
- durchschnittliche Zeit bis zur ersten ärztlichen Sichtung: minus 4 Prozent,
- durchschnittliche Zeit bis zur Vergabe einer Triage-Kategorie: minus 6 Prozent.

Patientendurchlaufzeit und Behandlungsergebnis wurden nicht untersucht.

Bei 38 Fällen schlug das System eine andere Dringlichkeitsstufe vor als das Personal.

Bei 31 dieser Fälle wurde die ursprüngliche menschliche Einstufung nach Prüfung beibehalten.

Bei sieben Fällen folgte das Personal dem Systemvorschlag.

Bei zwei Fällen hatte AURORA zunächst eine zu niedrige Dringlichkeitsstufe vorgeschlagen.

In beiden Fällen bemerkte eine erfahrene Pflegekraft die Abweichung und korrigierte die Einstufung vor der ärztlichen Behandlung.

Eine nachträgliche Analyse ergab:

- In Fall 1 fehlte ein aktueller Medikamenteneintrag.
- In Fall 2 war eine chronische Erkrankung im Quellsystem falsch codiert.

Es kam in keinem der beiden Fälle zu einem nachgewiesenen Patientenschaden.

---

# 4. Interne E-Mail des Projektleiters vom 20. Juni 2026

**Quelle: MAIL-PROJEKT-2026-06-20**

Der technische Projektleiter schrieb nach Abschluss des Pilotversuchs:

> „Die 23 Prozent sehen im Management-Slide natürlich gut aus, aber wir sollten sauber bleiben. Das war Dokumentationszeit und nicht Triage-Zeit.“

Weiter schrieb er:

> „Meine größere Sorge ist aktuell nicht das Modell selbst, sondern die Datenqualität aus MedCore. Wenn dort Müll drinsteht, bekommt Nexora hochwertigen Müll.“

Er empfiehlt vor dem Produktivstart:

- eine verpflichtende Aktualisierung der Medikamentenlisten,
- zusätzliche Validierungen bei Hochrisikopatienten,
- einen sichtbaren Warnhinweis bei unvollständigen Datensätzen.

---

# 5. Bericht zur Datenqualität vom 29. Juli 2026

**Quelle: DATA-QUALITY-2026-07-29**

Eine Stichprobe von 1.200 Patientenakten ergab:

### Medikamentenlisten

- 73 Prozent aktuell,
- 18 Prozent vermutlich unvollständig,
- 9 Prozent nachweislich veraltet.

### Diagnoseschlüssel

- 95 Prozent ohne festgestellte relevante Fehler,
- 5 Prozent mit mindestens einer fehlerhaften oder nicht mehr aktuellen Zuordnung.

### Allergien

Bei 2,1 Prozent der untersuchten Akten bestanden widersprüchliche Angaben zwischen Notaufnahme- und Hauptsystem.

Der Bericht stellt fest:

> „Die festgestellten Probleme existieren unabhängig von AURORA, können durch automatisierte Verarbeitung jedoch sichtbarer oder klinisch relevanter werden.“

Eine vollständige Bereinigung aller Patientenakten vor Oktober wird als unrealistisch bewertet.

---

# 6. Schulungsstatus vom 8. August 2026

**Quelle: TRAINING-2026-08-08**

Die verpflichtende Basisschulung wurde abgeschlossen von:

### Ärztlicher Dienst

83 Prozent

### Pflege insgesamt

54 Prozent

### Pflege Tagschicht

67 Prozent

### Pflege Nachtschicht

31 Prozent

### Verwaltung

91 Prozent

Der Projektplan sieht eine Schulungsquote von mindestens 80 Prozent der unmittelbar betroffenen Beschäftigten vor Produktivstart vor.

Die Projektleitung hält dieses Ziel weiterhin für erreichbar.

Die Pflegedienstleitung weist jedoch darauf hin, dass insbesondere die Nachtschichten aufgrund der Personalsituation nur begrenzt für zusätzliche Schulungen freigestellt werden können.

---

# 7. Mitarbeiterbefragung vom 21. Juli 2026

**Quelle: SURVEY-STAFF-2026-07-21**

An einer freiwilligen Befragung nahmen 412 Beschäftigte teil.

Ergebnisse:

- 61 Prozent stehen der Einführung von AURORA eher kritisch oder sehr kritisch gegenüber.
- 24 Prozent bewerten sie positiv.
- 15 Prozent sind unentschieden.

Häufigste Sorgen:

1. zusätzliche Kontrolle der Beschäftigten,
2. Haftungsfragen,
3. Fehler der KI,
4. steigender Zeitdruck,
5. mögliche spätere Stellenreduzierungen.

Allerdings lag die Teilnahmequote bei nur rund 22 Prozent der eingeladenen Beschäftigten.

Von den antwortenden Pflegekräften arbeiteten etwa 70 Prozent überwiegend in Tagschichten.

Die Nachtschichten waren deutlich unterrepräsentiert.

---

# 8. Stellungnahme des Betriebsrats vom 4. August 2026

**Quelle: BR-2026-08-04**

Der Betriebsrat lehnt AURORA **nicht grundsätzlich** ab.

Er fordert jedoch vor einem Produktivbetrieb eine verbindliche Betriebsvereinbarung.

Besonders kritisch bewertet der Betriebsrat:

- mögliche individuelle Leistungsprofile,
- die Auswertung von Bearbeitungszeiten,
- automatisierte Bewertung einzelner Beschäftigter,
- eine spätere Nutzung der Daten für Personalentscheidungen.

Der Betriebsrat erklärt:

> „Ein System zur klinischen Unterstützung ist verhandelbar. Ein verstecktes Mitarbeiterbewertungssystem ist es nicht.“

Nach aktuellem technischen Konzept werden Benutzerkennung, Zeitpunkt und Art bestimmter Aktionen protokolliert.

Die IT erklärt, diese Daten seien für Sicherheit, Fehleranalyse und Nachvollziehbarkeit erforderlich.

Eine automatische Mitarbeiterbewertung sei aktuell nicht implementiert.

---

# 9. Protokoll des Lenkungsausschusses vom 6. August 2026

**Quelle: STEERING-2026-08-06**

Der kaufmännische Geschäftsführer schlägt vor, die Nutzungsdaten später zur Untersuchung von „Prozessineffizienzen“ einzusetzen.

Er nennt als Beispiel:

> „Wenn einzelne Teams bei vergleichbaren Fällen systematisch doppelt so lange brauchen, sollten wir schon wissen, warum.“

Der Personalvorstand weist darauf hin, dass dies nicht Bestandteil der derzeitigen Vereinbarung mit dem Betriebsrat sei.

Eine Entscheidung darüber wurde nicht getroffen.

---

# 10. Datenschutz-Folgenabschätzung, Version 0.8 vom 30. Juli 2026

**Quelle: DPIA-2026-07-30-V08**

Die Datenschutzbeauftragte bewertet den Einsatz zur klinischen Entscheidungsunterstützung grundsätzlich als umsetzbar, sofern organisatorische und technische Schutzmaßnahmen umgesetzt werden.

Noch offene Punkte:

- genaue Aufbewahrungsdauer bestimmter Protokolldaten,
- Rollen- und Berechtigungskonzept,
- Verarbeitung von Supportdaten,
- sekundäre Verwendung von Daten zur Modellverbesserung,
- Umgang mit besonders schutzbedürftigen Patientengruppen.

Die Datenschutz-Folgenabschätzung ist ausdrücklich als:

**„noch nicht abgeschlossen“**

gekennzeichnet.

Die Datenschutzbeauftragte schreibt:

> „Aus der derzeitigen Fassung kann weder eine endgültige Freigabe noch eine endgültige Ablehnung des Produktivbetriebs abgeleitet werden.“

---

# 11. Herstellerunterlagen Nexora, Version vom 5. Mai 2026

**Quelle: VENDOR-DECK-2026-05-05**

Nexora beschreibt die Plattform wie folgt:

- primäre Datenhaltung in Frankfurt am Main,
- verschlüsselte Übertragung,
- verschlüsselte Speicherung,
- mandantengetrennte Infrastruktur,
- keine Nutzung von Patientendaten zum Training allgemeiner Modelle ohne Zustimmung des Kunden.

Das Dokument enthält außerdem:

> „Nexora erfüllt alle relevanten Anforderungen für den Einsatz in europäischen Gesundheitseinrichtungen.“

Eine konkrete Auflistung dieser Anforderungen enthält die Präsentation nicht.

---

# 12. Vertragsnachtrag zur Auftragsverarbeitung vom 28. Juli 2026

**Quelle: VENDOR-DPA-2026-07-28**

Der neuere Vertragsnachtrag nennt:

### Primäre Verarbeitung

Frankfurt am Main.

### Backup-Infrastruktur

Frankfurt und Dublin.

### Technischer Support

Supportzugriffe können durch autorisierte Beschäftigte in Deutschland und Irland erfolgen.

Für besonders komplexe Fehlerfälle kann ein spezialisiertes Supportteam des Mutterkonzerns in den USA einbezogen werden.

Dabei sollen Patientendaten grundsätzlich pseudonymisiert werden.

In Ausnahmefällen können laut Vertrag Ausschnitte technischer Protokolle personenbezogene Daten enthalten.

Der Datenschutzbeauftragten war diese Formulierung zum Zeitpunkt der Version 0.8 der Datenschutz-Folgenabschätzung bekannt.

Eine abschließende Bewertung liegt im Dossier nicht vor.

---

# 13. Ausfallsicherheitstest vom 1. August 2026

**Quelle: FAILOVER-TEST-2026-08-01**

Vorgabe des Klinikverbunds:

Bei vollständigem Ausfall der Nexora-Verbindung soll innerhalb von maximal 15 Minuten auf einen vollständig manuellen Arbeitsablauf gewechselt werden können.

Testablauf:

Um 02:13 Uhr wurde ein künstlicher Totalausfall ausgelöst.

Nach 11 Minuten erkannte das technische Bereitschaftsteam die Ursache.

Nach 19 Minuten wurde der manuelle Notfallprozess aktiviert.

Nach 47 Minuten arbeiteten alle getesteten Arbeitsplätze vollständig im vorgesehenen Fallback-Modus.

Als Ursachen für die Verzögerung wurden genannt:

- unklare Zuständigkeiten,
- unterschiedliche lokale Dokumentversionen,
- zwei falsch konfigurierte Arbeitsplatzprofile.

Der technische Dienst bewertet den Test als:

**„nicht bestanden“**.

---

# 14. Stellungnahme der Pflegedienstleitung vom 5. August 2026

**Quelle: NURSING-2026-08-05**

Die Pflegedienstleitung befürwortet grundsätzlich technische Unterstützung.

Sie warnt jedoch vor einem gleichzeitigen Rollout an zwei Standorten.

Vorgeschlagen wird:

1. zunächst ausschließlich Falkenbrück-Mitte,
2. vier Wochen stabiler Betrieb,
3. danach Entscheidung über Falkenbrück-Nord.

Begründung:

Falkenbrück-Nord hat aktuell:

- höhere Krankheitsquote,
- mehr Leihpersonal,
- niedrigere Schulungsquote,
- höhere Auslastung der Notaufnahme.

Die Pflegedienstleitung erwartet, dass ein Big-Bang-Rollout zu Widerstand führen könnte, selbst wenn die Software technisch funktioniert.

---

# 15. Stellungnahme des Chefarztes der Notaufnahme Falkenbrück-Mitte vom 7. August 2026

**Quelle: MEDICAL-2026-08-07**

Der Chefarzt unterstützt einen begrenzten Produktivbetrieb.

Er schreibt:

> „Wir werden nie einen Zustand erreichen, in dem sämtliche Stammdaten perfekt und jeder Mitarbeiter vollständig überzeugt ist.“

Seiner Einschätzung nach könne ein kontrollierter Start helfen, tatsächliche Probleme von theoretischen Befürchtungen zu unterscheiden.

Er fordert jedoch:

- keine automatische Übernahme einer Triage-Einstufung,
- verpflichtende menschliche Bestätigung,
- deutliche Kennzeichnung unvollständiger Quelldaten,
- täglichen Review auffälliger Fälle während der ersten vier Wochen,
- sofortige Abschaltmöglichkeit.

---

# 16. Stellungnahme einer Gruppe von 17 Notaufnahme-Pflegekräften vom 9. August 2026

**Quelle: NURSES-LETTER-2026-08-09**

17 Pflegekräfte aus Falkenbrück-Mitte fordern eine Verschiebung.

Sie schreiben:

> „Auf dem Papier entscheidet weiterhin der Mensch. In einer vollen Notaufnahme wird aus einem Vorschlag aber schnell die Vorgabe, weil niemand Zeit hat, jedes Ergebnis neu zu prüfen.“

Sie befürchten insbesondere sogenanntes Automation Bias.

Zwei Unterzeichnerinnen hatten am technischen Pilotversuch teilgenommen.

Eine davon war die Pflegekraft, die eine der beiden fehlerhaften Niedrigeinstufungen erkannte.

---

# 17. Finanzstatus vom 10. August 2026

**Quelle: FINANCE-2026-08-10**

Bisherige Projektkosten:

- Lizenzen und Projektpaket: 1,2 Millionen Euro,
- interne Implementierung: 410.000 Euro,
- Schnittstellenentwicklung: 360.000 Euro,
- Schulungen: 95.000 Euro.

Ein wesentlicher Teil der Lizenzkosten ist nicht rückerstattbar.

Eine Verschiebung um drei Monate verursacht nach Schätzung des Controllings zusätzliche direkte Kosten von etwa 240.000 bis 400.000 Euro.

Der Bericht weist ausdrücklich darauf hin:

> „Bereits angefallene, nicht rückerstattbare Kosten dürfen bei der Entscheidung über die zukünftige Fortführung nicht mit zukünftig vermeidbaren Kosten gleichgesetzt werden.“

---

# 18. Förderbescheid vom 19. Juli 2026

**Quelle: GRANT-2026-07-19**

Der Klinikverbund erhält bis zu 1,8 Millionen Euro Förderung für Maßnahmen zur digitalen Prozessunterstützung.

Eine Auszahlung setzt unter anderem voraus:

- dokumentierte technische Betriebsbereitschaft,
- abgeschlossene Sicherheitsprüfung,
- Nachweis eines Nutzungskonzepts,
- Nachweis durchgeführter Mitarbeiterschulungen.

Die entsprechenden Nachweise müssen bis zum:

**31. Dezember 2026**

eingereicht werden.

Im Förderbescheid findet sich keine Verpflichtung zu einem Produktivstart bis 31. Oktober.

Ein Produktivbetrieb ist nicht ausdrücklich als Voraussetzung für die Auszahlung genannt.

---

# 19. E-Mail der Fördermittelberaterin vom 22. Juli 2026

**Quelle: GRANT-MAIL-2026-07-22**

Die externe Fördermittelberaterin schreibt:

> „Nach meinem Verständnis reicht die nachgewiesene Betriebsbereitschaft. Ein echter Live-Betrieb vor Jahresende ist nach dem aktuellen Bescheid nicht zwingend.“

Sie ergänzt:

> „Ich würde das trotzdem schriftlich mit der Förderstelle bestätigen lassen, weil die Formulierung zur Betriebsbereitschaft Interpretationsspielraum lässt.“

Eine solche schriftliche Bestätigung der Förderstelle befindet sich nicht im Dossier.

---

# 20. Patientenbeirat vom 3. August 2026

**Quelle: PATIENTS-2026-08-03**

Der Patientenbeirat unterstützt grundsätzlich technische Systeme, die Wartezeiten und Fehler reduzieren können.

Er fordert:

- verständliche Information der Patienten,
- klare Erklärung, dass eine KI beteiligt ist,
- einen Ansprechpartner für Beschwerden,
- besondere Aufmerksamkeit für Menschen mit Sprachbarrieren,
- keine Benachteiligung von Patienten mit unvollständigen digitalen Akten.

Der Beirat äußert außerdem die Sorge, dass Patienten möglicherweise davon ausgehen könnten, ausschließlich von einer Maschine beurteilt zu werden.

---

# 21. Auswertung zur Sprachunterstützung vom 31. Juli 2026

**Quelle: LANGUAGE-TEST-2026-07-31**

AURORA wurde mit deutschsprachigen medizinischen Texten intensiv getestet.

Zusätzlich wurden 120 anonymisierte Fälle untersucht, bei denen Aufnahmeinformationen teilweise in:

- Englisch,
- Polnisch,
- Arabisch,
- Ukrainisch

vorlagen.

Bei vollständig deutschsprachigen Daten lag die technische Extraktionsgenauigkeit im Test höher als bei gemischtsprachigen Datensätzen.

Eine klinische Sicherheitsbewertung dieser Unterschiede wurde noch nicht durchgeführt.

Der Hersteller empfiehlt, kritische Eingangsdaten vorerst auf Deutsch zu erfassen.

In Falkenbrück-Nord benötigen nach interner Statistik etwa 14 Prozent der Notaufnahme-Patienten regelmäßig sprachliche Unterstützung.

In Falkenbrück-Mitte sind es etwa 6 Prozent.

---

# 22. IT-Sicherheitsbericht vom 11. August 2026

**Quelle: SECURITY-2026-08-11**

Der Penetrationstest ergab keine kritische extern ausnutzbare Schwachstelle in AURORA.

Festgestellt wurden jedoch drei organisatorische beziehungsweise technische Punkte:

### Finding S-17

Zwei Servicekonten besitzen weitergehende Rechte als für den Normalbetrieb erforderlich.

Bewertung:

**hoch**

### Finding S-21

Das zentrale Logging enthält in bestimmten Fehlerfällen Teile von Freitextfeldern.

Bewertung:

**mittel**

### Finding S-24

Ein lokaler Notfallaccount verwendet derzeit ein zwischen mehreren autorisierten Mitarbeitern bekanntes Kennwort.

Bewertung:

**hoch**

Die IT plant, S-17 und S-24 vor dem Produktivstart zu beheben.

Für S-21 existiert noch kein finaler Termin.

Der Sicherheitsbericht empfiehlt:

> „Produktivfreigabe erst nach dokumentierter Behebung der Findings S-17 und S-24.“

---

# 23. Interne Risikoliste vom 11. August 2026

**Quelle: RISK-REGISTER-2026-08-11**

Aktuell höchstbewertete Risiken:

| Risiko | Wahrscheinlichkeit | Auswirkung |
|---|---|---|
| unzureichende Datenqualität führt zu falschen Empfehlungen | mittel | sehr hoch |
| unzureichende Schulung der Nachtschicht | hoch | hoch |
| Widerstand durch Beschäftigte | mittel | hoch |
| Ausfall des Systems während Spitzenlast | niedrig bis mittel | hoch |
| Datenschutzkonflikt um Protokolldaten | mittel | mittel bis hoch |
| Verlust der Förderung | niedrig bis mittel | hoch |
| übermäßiges Vertrauen in KI-Empfehlungen | mittel | sehr hoch |

Für das Risiko „übermäßiges Vertrauen in KI-Empfehlungen“ existiert bisher kein formaler technischer Kontrollmechanismus außer Schulungen und dem Hinweis, dass eine menschliche Bestätigung erforderlich ist.

---

# 24. Technische Produktbeschreibung – Begriff „Pilot“

**Quelle: VENDOR-PILOT-DEFINITION-2026-04-14**

In frühen Unterlagen des Herstellers wird der Begriff **Pilotbetrieb** definiert als:

> „Retrospektive oder parallele Verarbeitung realer Fälle ohne direkte Verwendung der erzeugten Empfehlungen für die Patientenbehandlung.“

Im internen Projektplan des Klinikverbunds wird seit Juli unter **Pilotbetrieb** dagegen ein begrenzter echter Produktivbetrieb mit menschlicher Letztentscheidung verstanden.

Beide Dokumentarten verwenden daher dasselbe Wort für unterschiedliche Betriebsformen.

---

# 25. Aktueller Entscheidungsstand

Der Aufsichtsrat soll am 14. August 2026 entscheiden, ob:

### Option A
der geplante Produktivstart an beiden Standorten am 15. Oktober unverändert fortgeführt wird,

### Option B
nur Falkenbrück-Mitte am 15. Oktober startet und Falkenbrück-Nord später folgt,

### Option C
der Produktivbetrieb insgesamt verschoben wird,

oder

### Option D
eine andere Vorgehensweise gewählt wird.

Eine abschließende Empfehlung der Projektleitung liegt noch nicht vor.

---

# 26. Bekannte Informationslücken

Zum Zeitpunkt dieses Dossiers liegen unter anderem **keine belastbaren Daten** vor zu:

- Auswirkungen auf Patientenergebnisse,
- Sterblichkeit,
- Wiederaufnahmeraten,
- tatsächlicher Verkürzung der gesamten Patientendurchlaufzeit,
- Verhalten des Systems über mehrere Monate im Produktivbetrieb,
- Auswirkungen auf besonders seltene Krankheitsbilder,
- langfristiger Veränderung des Verhaltens des Personals,
- tatsächlicher Höhe zukünftiger Personaleinsparungen,
- klinischer Sicherheit bei gemischtsprachigen Eingangsdaten,
- Reaktion der Förderstelle auf eine Verschiebung des Produktivstarts.

Diese fehlenden Informationen dürfen nicht als positive oder negative Ergebnisse interpretiert werden.