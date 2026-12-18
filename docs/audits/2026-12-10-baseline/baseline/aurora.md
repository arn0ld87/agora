## 1. Kurzfazit

**Empfehlung:** Option D – ein **konditionierter, befristeter und assistiver Produktivbetrieb ausschließlich in Falkenbrück-Mitte**, frühestens zu dem Zeitpunkt, an dem die unten genannten Freigabebedingungen erfüllt sind; **kein Start in Falkenbrück-Nord am 15. Oktober**. Ist das Freigabe-Gate nicht erfüllt, sollte automatisch Option C (Verschiebung) greifen. Für Nord sollte nach vier Wochen stabilen Betriebs in Mitte eine gesonderte Entscheidung erfolgen; die Pflegedienstleitung schlägt genau diese Staffelung vor (`NURSING-2026-08-05`).

**Begründung in drei Sätzen:** Es liegen mehrere einzeln behebbare, zusammen aber risikokoppelnde Punkte vor: unzureichende Schulung besonders in der Nachtschicht (`TRAINING-2026-08-08`), ein nicht bestandener Failover-Test (`FAILOVER-TEST-2026-08-01`), eine ausdrücklich nicht abgeschlossene DPIA (`DPIA-2026-07-30-V08`), offene hohe Sicherheits-Findings (`SECURITY-2026-08-11`), keine verbindliche Betriebsvereinbarung (`BR-2026-08-04`) und bekannte Datenqualitätsprobleme (`DATA-QUALITY-2026-07-29`). Die viel zitierte Beschleunigung von 23 Prozent betrifft laut Pilotauswertung die **Dokumentationszeit**, nicht die Triage-Zeit (`PILOT-TECH-2026-06-18`; `MAIL-PROJEKT-2026-06-20`); ein Beleg für bessere Patientenergebnisse fehlt ausdrücklich (`Abschnitt 26`). Der Fördertermin 31. Oktober ist zudem durch den neueren Förderbescheid nicht gedeckt: Nachweise sind bis 31. Dezember zu erbringen, ein Live-Betrieb ist nicht ausdrücklich verlangt (`GRANT-2026-07-19`).

## 2. Vergleichsdimensionen

Bewertet werden nicht nur technische Funktion, sondern folgende Dimensionen; ihr Gewicht ist unterschiedlich, weil Sicherheit, Datenschutz und irreparable Folgen schwerer wiegen als prognostizierte Einsparungen.

| Dimension | Entscheidungsrelevanz | Beleglage |
|---|---|---|
| Patientensicherheit | Nicht rückholbare Schäden wiegen schwerer als Dokumentationsgewinne. | Es gibt keine belastbaren Patientenergebnisdaten (`Abschnitt 26`); im Pilot gab es zwei zunächst zu niedrige Einstufungen, beide vor ärztlicher Behandlung korrigiert (`PILOT-TECH-2026-06-18`). |
| Datenqualität und Sprachrisiko | Fehlerhafte Stammdaten können durch Automatisierung sichtbarer oder klinisch relevanter werden. | 18 Prozent Medikamentenlisten vermutlich unvollständig, 9 Prozent nachweislich veraltet, 2,1 Prozent widersprüchliche Allergieangaben (`DATA-QUALITY-2026-07-29`); klinische Sicherheit gemischtsprachiger Daten nicht bewertet (`LANGUAGE-TEST-2026-07-31`). |
| Menschliche Faktoren | Schulung, Vertrauen und Automation Bias bestimmen, ob das System sicher oder schädlich genutzt wird. | Pflege insgesamt 54 Prozent, Nachtschicht 31 Prozent, Ziel 80 Prozent (`TRAINING-2026-08-08`); 61 Prozent der Befragten eher kritisch, bei nur 22 Prozent Teilnahme (`SURVEY-STAFF-2026-07-21`). |
| Arbeits- und Datenschutz | Vertrauen hängt davon ab, ob Protokolldaten zweckgebunden bleiben. | Betriebsrat fordert Betriebsvereinbarung (`BR-2026-08-04`); DPIA nicht abgeschlossen (`DPIA-2026-07-30-V08`); spätere Prozessanalyse wird vom kaufmännischen Geschäftsführer angeregt (`STEERING-2026-08-06`). |
| IT-Resilienz und Sicherheit | Ausfall in Spitzenlast und offene Rechte sind unmittelbare Betriebsrisiken. | Failover-Test „nicht bestanden“ (`FAILOVER-TEST-2026-08-01`); S-17 und S-24 hoch, S-21 mittel (`SECURITY-2026-08-11`). |
| Organisatorische Belastbarkeit | Einführung konkurriert mit Personalmangel und hoher Auslastung. | Nord hat höhere Krankheitsquote, mehr Leihpersonal, niedrigere Schulungsquote und höhere Auslastung (`NURSING-2026-08-05`). |
| Finanzen und Förderung | Fehlentscheidungen erzeugen Kosten, aber nicht jede Verschiebung gefährdet die Förderung. | 240.000–400.000 Euro Mehrkosten bei drei Monaten Verschiebung (`FINANCE-2026-08-10`); Förderbescheid mit Nachweisfrist 31. Dezember (`GRANT-2026-07-19`). |
| Reversibilität und Lernfähigkeit | Ein begrenzter Start erzeugt reale Erkenntnisse bei begrenztem Schadenpotenzial. | Chefarzt fordert Abschaltmöglichkeit und täglichen Review (`MEDICAL-2026-08-07`); ein Standort kann als Lernschnittstelle dienen (`NURSING-2026-08-05`). |

## 3. Bewertung je Variante

### Option A: vollständiger Produktivstart an beiden Standorten am 15. Oktober

**Tatsachen:** Nord weist höhere Krankheitsquote, mehr Leihpersonal, niedrigere Schulungsquote und höhere Notaufnahme-Auslastung auf (`NURSING-2026-08-05`). Die Nachtschicht der Pflege hatte nur 31 Prozent Schulungsabschluss (`TRAINING-2026-08-08`). In Nord benötigen etwa 14 Prozent der Notaufnahmepatienten regelmäßig sprachliche Unterstützung, in Mitte 6 Prozent (`LANGUAGE-TEST-2026-07-31`). Failover, DPIA und hohe Sicherheits-Findings sind nicht abgeschlossen (`FAILOVER-TEST-2026-08-01`; `DPIA-2026-07-30-V08`; `SECURITY-2026-08-11`).

**Schlussfolgerung:** A kombiniert die meisten offenen Risiken gleichzeitig und an dem Standort mit der geringeren organisatorischen Reserve. Die Kombination aus niedriger Schulung, hoher Auslastung, mehr Leihpersonal und Sprachrisiko ist schwerer beherrschbar als jedes Problem einzeln.

**Hypothesen:** P2 (Nachtschicht Nord) und P4 (Leihpflegekraft) würden den Start als zusätzliche Belastung erleben; bei fehlender Schulung entstünden Umgehungen oder unreflektierte Übernahme. P1 (Tagschicht Mitte) müsste Fehler auffangen und würde von „vorsichtig“ zu „ablehnend“ kippen, wenn die Nachtschicht nicht unterstützt wird. P5 (Chefarzt) würde seine Zustimmung zu einem begrenzten Start zurückziehen, wenn in Nord keine vergleichbaren Sicherheitsbedingungen bestehen. P9 (Betriebsrat) und P10 (Datenschutzbeauftragte) würden A gemeinsam als nicht freigabefähig bewerten. **Bewertung: nicht empfohlen.**

### Option B: gestaffelter Start zunächst nur in Falkenbrück-Mitte

**Tatsachen:** Die Pflegedienstleitung schlägt Mitte, vier Wochen stabilen Betrieb und danach eine Entscheidung über Nord vor (`NURSING-2026-08-05`). Die Kinderklinik Süd ist nicht in der ersten Phase (`Abschnitt 1`). Zentrale Mängel wie DPIA, Failover und Sicherheits-Findings sind jedoch nicht standortbezogen behoben.

**Schlussfolgerung:** B reduziert Komplexität und Patientenzahl, ersetzt aber kein Freigabe-Gate. Ein Start in Mitte ohne abgeschlossene DPIA, ohne Betriebsvereinbarung und mit 31 Prozent Nachtschichtschulung wäre nur eine kleinere Version desselben Grundproblems.

**Hypothesen:** P8 (Pflegedienstleitung) unterstützt B, solange Mitte nicht ebenfalls unterbesetzt ist. P2 könnte B als gerechter erleben, wenn gleichzeitig Schulung und Leihpersonal-Onboarding in Nord nachgeholt werden; ohne das wächst die Sorge, Nord werde später unvorbereitet gestartet. P6 (Assistenzärztin Nord) könnte sich benachteiligt fühlen, aber auch entlastet. P9 wird B nur akzeptieren, wenn die Betriebsvereinbarung den gesamten Verbund oder zumindest den künftigen Nord-Rollout abdeckt; ob dies so ist, ist nicht dokumentiert. **Bewertung: richtige Richtung, aber allein unzureichend.**

### Option C: Verschiebung des gesamten Produktivstarts

**Tatsachen:** Drei Monate Verschiebung kosten nach Controlling-Schätzung 240.000–400.000 Euro (`FINANCE-2026-08-10`). Der Förderbescheid nennt Nachweise bis 31. Dezember, keinen verpflichtenden Live-Betrieb bis 31. Oktober (`GRANT-2026-07-19`); die Fördermittelberaterin empfiehlt dennoch eine schriftliche Bestätigung, weil der Begriff „Betriebsbereitschaft“ unklar sei (`GRANT-MAIL-2026-07-22`). Der Geschäftsführung zufolge gefährdet eine Verschiebung über den 31. Oktober „voraussichtlich“ 1,8 Millionen Euro (`VORSTAND-2026-07-02-A`).

**Schlussfolgerung:** C ist die sicherste Variante, wenn die Freigabebedingungen nicht fristgerecht erfüllt werden. Die Förderung ist nicht sicher gefährdet, aber auch nicht sicher gerettet, solange die schriftliche Bestätigung der Förderstelle fehlt. Bereits angefallene, nicht rückerstattbare Kosten dürfen die Entscheidung nicht dominieren (`FINANCE-2026-08-10`).

**Hypothesen:** P3 (erfahrene Pflegekraft), P18/P19 (Patientenperspektiven) und P10 würden C eher begrüßen. P13 (kaufmännischer Geschäftsführer) würde C ablehnen, solange er den Fördertermin als bedroht ansieht; P15 kann diese Haltung mit einer schriftlichen Förderbestätigung teilweise entkräften. P12 (Projektleiter) könnte C unterstützen, weil er selbst die Datenqualität als größere Sorge nennt. **Bewertung: notwendiger Fallback, aber nicht erste Wahl, wenn ein eng begrenzter Start mit Gate möglich ist.**

### Option D: konditionierter, befristeter Start in Mitte nach Freigabe-Gate

**Empfohlene Alternative:** Nur Mitte; assistiver Betrieb ohne automatische Triage-Übernahme; Pflicht zur menschlichen Bestätigung; sichtbare Warnung bei unvollständigen Daten; täglicher Review der ersten vier Wochen; sofortige Abschaltmöglichkeit; Nord erst nach vier Wochen stabilen Betriebs und separater Prüfung. Das entspricht den Forderungen des Chefarztes (`MEDICAL-2026-08-07`), der Staffelung der Pflegedienstleitung (`NURSING-2026-08-05`) und dem Kernanliegen des Betriebsrats nach Zweckbindung (`BR-2026-08-04`).

**Schlussfolgerung:** D ist am besten geeignet, Lernen zu ermöglichen, ohne Nord und die Nachtschicht einem unkontrollierten Gleichzeitigkeitsrisiko auszusetzen. D ist nur zulässig, wenn die Bedingungen aus Abschnitt 7 vorher erfüllt sind; andernfalls ist D identisch mit C.

**Hypothesen:** P5, P8 und P11 (IT-Sicherheit) könnten D mit unterschiedlichen Motiven unterstützen. P9 und P10 würden D nur nach Betriebsvereinbarung und abgeschlossener DPIA zustimmen. P13 und P14 könnten D zunächst blockieren, wenn sie den Fördertermin oder die spätere Datennutzung priorisieren. **Bewertung: empfohlen.**

## 4. Unterschiede in den Reaktionsmustern

**Alle Aussagen zu Persona-Reaktionen in diesem Abschnitt sind Hypothesen, keine Prognosen.**

### 4.1 Pflege: Tag, Nacht, Erfahrung, Leiharbeit

P1 (Tagschicht Mitte) reagiert zunächst wohlwollend auf Dokumentationsentlastung, aber misstrauisch gegenüber Kontrolle. Sie kippt, wenn die Nachtschicht ungeschult bleibt und sie Rückfragen oder Korrekturen übernehmen muss. P2 (Nachtschicht Nord) ist wahrscheinlich die am stärksten belastete Gruppe: hohe Auslastung, wenig Schulungszeit, viele Notfälle. Sie könnte den Start nicht aus Prinzip, sondern aus Überlastung ablehnen. P4 (Leihpflegekraft) hat möglicherweise gar keinen stabilen Zugang zu Schulung; ob Leihpersonal geschult wird, ist nicht dokumentiert. Das ist eine Datenlücke. P3 (Unterzeichnerin des Pflegebriefs) verbindet eigene Pilot-Erfahrung mit der Sorge vor Automation Bias (`NURSES-LETTER-2026-08-09`); sie würde bei transparentem Review und echten Override-Daten eher zu „bedingt zustimmend“ wechseln als P2.

**Bündnis:** P2, P3 und P4 könnten sich in einer gemeinsamen Ablehnung eines Big-Bang-Starts sammeln. **Gegensatz innerhalb der Gruppe:** P1 könnte zunächst für einen Start sein, weil sie Entlastung erwartet; P3 könnte ihr vorwerfen, das Risiko auf die Nachtschicht abzuwälzen. **Eskalation:** Wenn Nachtschulung unter 80 Prozent bleibt und dennoch gestartet wird, ist ein Vertrauensbruch plausibler als ein sachlicher Konflikt.

### 4.2 Ärzteschaft und Führung

P5 (Chefarzt Mitte) befürwortet einen begrenzten Start, verlangt aber Abschaltmöglichkeit und täglichen Review (`MEDICAL-2026-08-07`). P6 (Assistenzärztin Nord) will Entlastung, fürchtet aber zusätzliche Klicks und unklare Warnungen; sie kippt wohl bei jedem Fall, in dem das System eine niedrige Dringlichkeit vorschlägt und die Korrektur Zeit kostet. P7 (erfahrene Oberärztin Mitte) würde die 23-Prozent-Zahl nicht als Triageverbesserung akzeptieren, weil die Pilotauswertung ausdrücklich nur 4 Prozent bis zur ersten ärztlichen Sichtung und 6 Prozent bis zur Triage-Kategorie nennt (`PILOT-TECH-2026-06-18`). **Gegensatz innerhalb der Gruppe:** P5 argumentiert „kontrollierter Start erzeugt Erkenntnis“; P7 könnte einwenden, dass ohne Patientenergebnisdaten ein Start keine Sicherheit belegt. Eine Einigung ist eher bei einer begrenzten, auditierbaren Betriebsform als bei einem vollen Rollout zu erwarten.

### 4.3 Betriebsrat, Datenschutz, IT-Sicherheit

P9 (Betriebsrat) lehnt AURORA nicht grundsätzlich ab, sondern die mögliche Leistungs- und Verhaltenskontrolle (`BR-2026-08-04`). P10 (Datenschutzbeauftragte) kann derzeit weder endgültig freigeben noch ablehnen (`DPIA-2026-07-30-V08`). P11 (IT-Sicherheit) verlangt die Behebung von S-17 und S-24 (`SECURITY-2026-08-11`). Diese drei haben unterschiedliche Gründe, aber ein mögliches gemeinsames Veto. **Kipppunkt:** Wenn P14 (Personalvorstand) oder P13 die Protokolldaten später für „Prozessineffizienzen“ nutzen wollen (`STEERING-2026-08-06`), wird aus einem verhandelbaren Datenschutzstreit ein Koalitionspunkt von P9, P10 und P3. Wenn eine Betriebsvereinbarung die Zweckbindung festschreibt und spätere Änderungen an eine neue Zustimmung bindet, könnte P9 einem klinischen Start zustimmen.

### 4.4 Management, Finanzen, Förderung

P13 (kaufmännischer Geschäftsführer) steht unter Termin- und Einsparungsdruck; die Vorlage nennt Kostensenkungen und eine mögliche Gefährdung von 1,8 Millionen Euro (`VORSTAND-2026-07-02-A`). P15 (Fördermittelberaterin) hält einen Live-Betrieb vor Jahresende nicht für zwingend, verlangt aber eine schriftliche Bestätigung (`GRANT-MAIL-2026-07-22`). **Möglicher Positionswechsel:** P13 könnte von „Start halten“ zu „Verschiebung akzeptieren“ wechseln, wenn die Förderstelle schriftlich bestätigt, dass Betriebsbereitschaft genügt. P12 (Projektleiter) ist intern gespalten: Er vertritt den Termin, hat aber die Datenqualität als größere Sorge benannt (`MAIL-PROJEKT-2026-06-20`). Er könnte im Aufsichtsrat offen gegen einen ungeprüften Start argumentieren, wenn er die Verantwortung nicht allein tragen will.

### 4.5 Patienten, Angehörige, Hersteller

P17 (Patientenbeirat) unterstützt technische Systeme grundsätzlich, fordert aber Transparenz, Beschwerdeweg und Schutz vor Benachteiligung (`PATIENTS-2026-08-03`). P18 (Patientin mit Sprachbarriere) und P19 (Patient mit unvollständiger Akte) sind die Gruppen ohne eigene starke Stimme im Dossier. P18 wäre besonders in Nord betroffen, wo 14 Prozent sprachliche Unterstützung benötigen (`LANGUAGE-TEST-2026-07-31`); P19 ist durch veraltete Medikamentenlisten und widersprüchliche Allergien berührt (`DATA-QUALITY-2026-07-29`). P16 (Herstellersupport) hat ein Interesse an einem reibungslosen Betrieb und könnte technische Fragen priorisieren; die Supportzugriffe aus Irland und den USA sind datenschutzrechtlich relevant (`VENDOR-DPA-2026-07-28`). **Bündnis:** P17, P18, P19 und P10 könnten sich bei Transparenz, Sprachrisiko und Datenzugriff verbinden. **Kipppunkt:** Eine verständliche Patienteninformation und ein funktionierender Beschwerdeweg könnten P17 von „kritisch“ zu „bedingt zustimmend“ bewegen; ein ungeklärter US-Supportzugriff würde das Gegenteil bewirken.

### 4.6 Reaktionsketten

1. **Schulung → Vertrauen → Nutzung:** Bleibt die Nachtschicht bei 31 Prozent, steigt die Wahrscheinlichkeit, dass Vorschläge entweder blind übernommen oder pauschal ignoriert werden. Beides verschlechtert die Lernsignale. P2 und P3 würden sich bestätigt sehen; P5 müsste reagieren.
2. **Ein Fehlfall → Haltung der Gruppen:** Würde ein zu niedrig eingestufter Fall nicht korrigiert, wären P3, P9, P17 und P5 plausibel die ersten, die ihre Zustimmung zurückziehen. Ein transparenter Near-Miss-Review könnte dagegen kalibriertes Vertrauen fördern.
3. **Widerstand → technische Einführung:** Widerstand kann selbst die Technik beeinträchtigen, wenn Beschäftigte Workarounds nutzen, Dokumentation verzögern oder das System nur formal bedienen. Dann entstehen schlechtere Daten, die wiederum die Empfehlungen schwächen.
4. **Big-Bang vs. Staffelung:** Ein Rollout an beiden Standorten erhöht die Zahl gleichzeitiger Störungen; eine Staffelung erzeugt einen Lernraum, kann aber Nord-Beschäftigte kränken, wenn sie das Gefühl haben, „zweitklassig“ getestet zu werden.
5. **Protokolldaten → Eskalation:** Die spätere Nutzung von Nutzungsdaten würde den Kernkonflikt verschärfen. Eine jetzt vereinbarte Zweckbindung kann ihn entschärfen; eine spätere Umdeutung würde das Vertrauen dauerhaft beschädigen.
6. **Unbeabsichtigte Koalitionen:** IT-Sicherheit und Pflegedienstleitung könnten gemeinsam für einen Aufschub sein, obwohl sie unterschiedliche Ziele verfolgen. Betriebsrat, Datenschutz und Nachtschichtpflege könnten sich bei Logging und Schulung verbinden, obwohl ihre Ausgangsanliegen verschieden sind.

## 5. Abwägung

Option A ist am schlechtesten belegt: Sie setzt den größten Akteurskreis, den schwächsten Standort und die meisten offenen Freigabebedingungen demselben Startdatum aus. Option B ist besser, aber nur, wenn sie nicht dazu dient, zentrale Mängel durch einen kleineren Standort zu verdecken. Option C ist verantwortlich, wenn die Bedingungen nicht erfüllt werden; sie ist aber nicht automatisch wirtschaftlich schädlich, weil der Fördertermin 31. Oktober durch den Förderbescheid nicht bestätigt ist (`GRANT-2026-07-19`). Option D verbindet B mit einem echten Gate und C als automatischem Fallback.

Die Abwägung gewichtet Patientensicherheit, Datenschutz und Reversibilität höher als die prognostizierte Einsparung von 720.000 Euro im ersten Jahr (`VORSTAND-2026-07-02-A`). Diese Einsparung ist eine Prognose, keine eingetretene Tatsache; tatsächliche Personaleinsparungen sind laut Dossier nicht belegt (`Abschnitt 26`). Die 23-Prozent-Zahl ist ein Dokumentationszeit-Gewinn, kein Triage- oder Outcomes-Gewinn. Die 240.000–400.000 Euro Verschiebungskosten sind dagegen eine Schätzung des Controllings (`FINANCE-2026-08-10`). Selbst wenn man sie ernst nimmt, rechtfertigen sie keinen Start ohne abgeschlossene DPIA, Failover-Nachweis und belastbare Nachtschichtschulung.

## 6. Unsicherheiten und Datenlücken

1. **23 Prozent:** Die Vorstandsvorlage spricht von „Beschleunigung der Triage“ (`VORSTAND-2026-07-02-A`), die technische Pilotauswertung weist 23 Prozent nur für die Dokumentationszeit aus; Triage-Kategorie minus 6 Prozent, erste ärztliche Sichtung minus 4 Prozent (`PILOT-TECH-2026-06-18`); der Projektleiter bestätigt den Unterschied ausdrücklich (`MAIL-PROJEKT-2026-06-20`). Wegen des konkreten Untersuchungsgegenstands und der präziseren Quelle wird hier nur der Dokumentationszeit-Gewinn als belegt behandelt.
2. **Förderung:** Vorstandsvorlage: Verschiebung über 31. Oktober gefährdet 1,8 Millionen Euro (`VORSTAND-2026-07-02-A`). Förderbescheid: Nachweise bis 31. Dezember, kein ausdrücklicher Live-Betrieb als Bedingung (`GRANT-2026-07-19`). Beraterin: wäre schriftlich zu bestätigen (`GRANT-MAIL-2026-07-22`). Die widersprüchlichen Aussagen werden nicht geglättet; bis zur Bestätigung bleibt die Förderwirkung unsicher.
3. **Herstellerzusage:** Nexora behauptet, „alle relevanten Anforderungen“ zu erfüllen, listet sie aber nicht auf (`VENDOR-DECK-2026-05-05`). Der neuere Auftragsverarbeitungsvertrag nennt Support in Irland und in Ausnahmefällen den Mutterkonzern in den USA (`VENDOR-DPA-2026-07-28`). Die ältere Selbstdarstellung des Herstellers ersetzt keine datenschutzrechtliche Bewertung.
4. **Pilotbegriff:** Der Hersteller definiert „Pilot“ als retrospektive oder parallele Verarbeitung ohne direkte Verwendung für die Behandlung (`VENDOR-PILOT-DEFINITION-2026-04-14`); intern bedeutet „Pilot“ seit Juli begrenzten echten Produktivbetrieb mit menschlicher Letztentscheidung. Beide Quellen verwenden dasselbe Wort für unterschiedliche Dinge.
5. **Nicht beantwortbar:** tatsächliche Patientenergebnisse, Sterblichkeit, Wiederaufnahmen, gesamte Durchlaufzeit, Langzeitverhalten des Systems, seltene Krankheitsbilder, langfristige Verhaltensänderung des Personals, tatsächliche Personaleinsparungen, klinische Sicherheit gemischtsprachiger Eingaben und Reaktion der Förderstelle (`Abschnitt 26`). Leihpersonal-Schulung, standortbezogene Nachtschichtquoten und die endgültige DPIA sind ebenfalls nicht dokumentiert.

## 7. Handlungsempfehlung

**Beschlussvorschlag:** Der Aufsichtsrat beschließt **Option D**: Der Produktivstart am 15. Oktober erfolgt **nicht an beiden Standorten**. Falkenbrück-Mitte erhält einen befristeten, assistiven Betrieb nur nach Erfüllung aller Freigabebedingungen; Falkenbrück-Nord folgt frühestens nach vier Wochen stabilen Betriebs und separater Entscheidung. Wird das Gate nicht rechtzeitig erfüllt, wird der Start verschoben (Option C).

**Bedingungen vor Produktivbetrieb in Mitte:**
1. Abgeschlossene und positiv bewertete DPIA einschließlich Aufbewahrungsfristen, Rollenkonzept, Supportdaten, sekundärer Verwendung und vulnerabler Patientengruppen (`DPIA-2026-07-30-V08`).
2. Verbindliche Betriebsvereinbarung mit Zweckbindung der Protokolldaten; keine individuelle Leistungs- oder Verhaltenskontrolle; spätere Zweckänderungen nur mit neuer Zustimmung (`BR-2026-08-04`; `STEERING-2026-08-06`).
3. Dokumentierte Behebung der Sicherheits-Findings S-17 und S-24; für S-21 entweder Behebung oder datenschutzrechtlich akzeptable Kompensation (`SECURITY-2026-08-11`).
4. Bestandener Failover-Test: maximal 15 Minuten bis zum manuellen Arbeitsablauf, alle getesteten Arbeitsplätze im Fallback, nachts und in Spitzenlast wiederholt (`FAILOVER-TEST-2026-08-01`).
5. Mindestens 80 Prozent Schulung der unmittelbar betroffenen Beschäftigten je Standort, Schicht und Berufsgruppe, einschließlich Nachtschicht und Leihpersonal; Kompetenzprüfung statt bloßer Teilnahmezählung (`TRAINING-2026-08-08`; `RISK-REGISTER-2026-08-11`).
6. Keine automatische Übernahme der Triage; verpflichtende menschliche Bestätigung; sichtbare Warnhinweise bei unvollständigen Daten; besondere Kennzeichnung sprachlich gemischter Eingaben und Interpreter-Prozess (`MEDICAL-2026-08-07`; `LANGUAGE-TEST-2026-07-31`).
7. Klinisches Sicherheitsboard mit täglichem Review in den ersten vier Wochen, dokumentierten Near Misses, sofortiger Abschaltmöglichkeit und unabhängiger Fallprüfung.

**Voraussichtliche Zustimmung oder Widerstand:** Bedingte Zustimmung ist von P5, P8, P11, P10 und vermutlich P3 zu erwarten, wenn die Bedingungen erfüllt sind; P9 bei einer tragfähigen Betriebsvereinbarung; P17 bei transparenter Patienteninformation. Widerstand ist wahrscheinlich von P2 und P4 ohne Nachtschulung, von P13 bei ungeklärtem Fördertermin und von P14, wenn er Protokolldaten für spätere Prozessanalyse braucht. **Positionsänderungen:** P13 kann durch eine schriftliche Förderbestätigung wechseln; P2 durch Staffelung und Schulung; P9 durch Zweckbindung; P5 durch fehlende Abschaltmöglichkeit oder einen schweren Near Miss ins Gegenteil.

**Frühwarnindikatoren in den ersten Betriebswochen:** Anteil ungeprüfter Systemvorschläge; Override-Rate nach Schicht und Berufsgruppe; Fälle mit zu niedriger Systemeinstufung; Zeit bis zur ärztlichen Sichtung; Dokumentationszeit; Rate fehlender oder widersprüchlicher Medikamenten- und Allergiedaten; Schulungsstand je Schicht; Support-Tickets; Fallback-Übungen; Zugriffe auf Protokolldaten; Beschwerden von Patienten mit Sprachbarriere; Betriebsratsbeschwerden; Puls-Befragung der Beschäftigten.

**Stopp- oder Ausweitungsregeln:** Sofort stoppen bei einem schweren unerwünschten Ereignis oder Near Miss, das mit AURORA zusammenhängt; bei Failover über 15 Minuten; bei Sicherheitsvorfall; bei Nutzung von Protokolldaten entgegen der Vereinbarung; bei Schulungsquote unter 80 Prozent in einer unmittelbar betroffenen Schicht. Ausweitung auf Nord erst nach vier Wochen stabilen Betriebs, ohne schweren Vorfall, mit erfüllten Nord-spezifischen Bedingungen (Schulung, Personal, Failover, DPIA-Prüfung) und separater Zustimmung von Betriebsrat und Datenschutz. **Verbleibende Risiken:** fehlende Outcome-Daten, seltene Krankheitsbilder, gemischtsprachige Eingaben, Automation Bias, Datenqualität, Supportzugriff und Personalwiderstand. Diese Risiken werden durch das Gate gemindert, nicht beseitigt.

## Anhang: Personas

- **P1:** Notaufnahme-Pflegekraft Tagschicht Falkenbrück-Mitte; Interesse an Entlastung, aber Sorge um Haftung und Kontrolle; kennt Dokumentationsdruck und Alltag; erwartete Grundhaltung: vorsichtig bis bedingt zustimmend.
- **P2:** Notaufnahme-Pflegekraft Nachtschicht Falkenbrück-Nord; Interesse an arbeitsfähigen Abläufen; hohe Belastung, wenig Schulungszeit; erwartete Grundhaltung: ablehnend gegenüber Big-Bang, ambivalent gegenüber Mitte-Start.
- **P3:** Erfahrene Pflegekraft und Unterzeichnerin des Pflegebriefs; Interesse an Patientensicherheit und echten Override-Möglichkeiten; Pilot-Erfahrung und Automation-Bias-Sorge; erwartete Grundhaltung: kritisch, aber nicht prinzipiell gegen ein kontrolliertes System.
- **P4:** Leihpflegekraft in Falkenbrück-Nord; Interesse an klaren Abläufen und Einbindung; Kenntnisstand zur Schulung nicht dokumentiert; erwartete Grundhaltung: distanziert, bei fehlendem Onboarding eher umgehend als unterstützend.
- **P5:** Chefarzt der Notaufnahme Falkenbrück-Mitte; Interesse an klinischer Kontrolle und Erkenntnisgewinn; kennt Datenlage und Grenzen; erwartete Grundhaltung: begrenzter Start ja, unkontrollierter Start nein.
- **P6:** Assistenzärztin in Falkenbrück-Nord; Interesse an schneller und klarer Unterstützung; hohe Arbeitslast, begrenzte Systemkenntnis; erwartete Grundhaltung: offen für Entlastung, schnell kritisch bei Zusatzaufwand.
- **P7:** Erfahrene Oberärztin in Falkenbrück-Mitte; Interesse an belastbarer Evidenz; kennt den Unterschied zwischen Dokumentations- und Triagezeit; erwartete Grundhaltung: skeptisch gegenüber Managementkennzahlen, offen für auditierte Begleitforschung.
- **P8:** Pflegedienstleitung; Interesse an sicherem Personal- und Patientenschutz; kennt Standortunterschiede; erwartete Grundhaltung: technische Unterstützung ja, zwei Standorte gleichzeitig nein.
- **P9:** Betriebsratsmitglied; Interesse an Mitbestimmung und Schutz vor Leistungsüberwachung; kennt Protokollierung und offene DPIA-Fragen; erwartete Grundhaltung: klinisch verhandelbar, Überwachung nicht.
- **P10:** Datenschutzbeauftragte; Interesse an rechtmäßiger Verarbeitung; kennt die offenen DPIA-Punkte und den Auftragsverarbeitungsvertrag; erwartete Grundhaltung: weder pauschale Freigabe noch pauschale Ablehnung, sondern Nachforderung.
- **P11:** IT-Sicherheitsverantwortlicher; Interesse an belastbarem Notfallbetrieb und Rechtekonzept; kennt S-17, S-21 und S-24; erwartete Grundhaltung: Produktivfreigabe erst nach Behebung der hohen Findings.
- **P12:** Technischer Projektleiter; Interesse an erfolgreicher Einführung und sauberer Dokumentation; kennt Datenqualitätsgrenzen; erwartete Grundhaltung: terminorientiert, aber intern risikobewusst.
- **P13:** Kaufmännischer Geschäftsführer; Interesse an Kosten, Förderung und Termin; kennt Vorstandsprojektionen, nicht die endgültige Förderantwort; erwartete Grundhaltung: Start geneigt, bei belegtem Förderverzicht eher zum Aufschub bereit.
- **P14:** Personalvorstand; Interesse an Personalsteuerung und Effizienz; kennt die Betriebsratsforderungen; erwartete Grundhaltung: neugierig auf Nutzungsdaten, konfliktorientiert bei Zweckbindung.
- **P15:** Externe Fördermittelberaterin; Interesse an regelkonformer Auszahlung; kennt Bescheid und Unsicherheiten; erwartete Grundhaltung: keine Terminpanik, aber schriftliche Klärung.
- **P16:** Supportmitarbeiterin des Herstellers; Interesse an stabilem Betrieb und vertragsgerechter Fehlerbehebung; kennt technische Eskalationswege, nicht die innerbetriebliche Konfliktlage; erwartete Grundhaltung: kooperativ, aber begrenzt verantwortlich für Organisationsfragen.
- **P17:** Mitglied des Patientenbeirats; Interesse an Transparenz, Beschwerdeweg und Nichtdiskriminierung; kennt Patientenperspektiven, nicht technische Details; erwartete Grundhaltung: grundsätzlich offen, konditioniert zustimmend.
- **P18:** Patientin mit geringen Deutschkenntnissen; Interesse an verständlicher und gleicher Versorgung; kennt das System nicht; erwartete Grundhaltung: auf verlässliche menschliche Erklärung angewiesen, bei unklarer KI-Beteiligung eher misstrauisch.
- **P19:** Patient mit unvollständiger oder veralteter digitaler Akte; Interesse an korrekter Behandlung und Nachvollziehbarkeit; kennt seine Datenlücken nicht; erwartete Grundhaltung: erwartet menschliche Endprüfung, keine automatische Einstufung.
- **P20:** Pflegekraft der Kinderklinik Süd; Interesse an Vorbereitung, wenn das System später auf sie zukommt; kennt den ersten Rollout nur indirekt; erwartete Grundhaltung: beobachtend, kritisch gegenüber einem überhasteten Ausrollen auf weitere Standorte.