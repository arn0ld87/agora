# Listen S und K je Szenario

Stand: 10.12.2026. Schritte 2 und 3 aus [`README.md`](README.md). Von Alex am 10.12.2026 unverändert abgenommen, vor jedem Modellaufruf. Die Listen werden nicht mehr geändert.

Grundlage sind die Kopien unter `eingaben/<szenario>/` (Quelldokument, `meta.json`, `section_*.md`, `evidence_map.json`), am 10.12.2026 von `armserver` geholt.

| Szenario | SHA-256 des Quelldokuments |
|---|---|
| aurora | `528227e728e76394b2ef9537ce51b4bdab1347d22d0d5c104721afc60779be9d` |
| ki-azubi-match | `47c1260a461a49ec7d0d2d44b3fe27454702e6735f02949ab971c0e6e2f9944c` |
| domainmigration | `b645d3c9abc4a0c3a5d90c8ecdf19abcc7c4205ee504c1b4035985e4d9045065` |

## Was beim Ziehen der Listen aufgefallen ist

1. **Liste S hat je Szenario genau einen Eintrag.** Von 13, 35 und 46 validierten Claims stützt sich jeweils einer auf eine Agentenaktion mit dem Urteil `SUPPORTED`. Kennzahlen der Simulation (`graph_metric`, je vier im Index) stützen keinen einzigen Claim. Kriterium E und damit die Bedingung „mindestens ein Simulationsbefund fehlt in der Baseline" hängen je Szenario an einem Satz.
2. **Zwei der drei Einträge stehen sinngemäß schon im Quelldokument.** Bei AURORA ist der gestaffelte Start der Vorschlag der Pflegedienstleitung (Abschnitt 14) und Option B (Abschnitt 25); bei der Domainmigration steht die Skepsis gegenüber uneinheitlichen Namen in Einschätzung E2 und Persona F3. Ein Modell, das nur das Dokument liest, kann beide Aussagen treffen. Neu aus der Simulation ist nur, *wer* sie dort äußert.
3. **Die stützende Aktion trägt den Claim nicht immer.** Bei KI-Azubi-Match ist der Beleg ein Like, bei der Domainmigration ein Beitrag über DNS und TLS, der uneinheitliche Namen nicht erwähnt. Die Einträge bleiben trotzdem in S, weil die Regel an das Urteil der Pipeline anknüpft und nicht nachträglich verschärft werden soll. Die Lesart „trägt nicht" ist meine, nicht die der Pipeline.
4. **Das Quelldokument der Domainmigration liefert seine Konfliktlinien selbst** (Abschnitt 20, zehn Einträge) und acht fertige Persona-Aussagen (Abschnitt 10). Kriterium A unterscheidet in diesem Szenario voraussichtlich nicht; beide Wege bekommen die Liste geschenkt.
5. **Claim-Texte sind abgeschnitten.** Zwei der drei Claims enden im gespeicherten `claim_text` an einer Abkürzung („Dr.", „z."). Unten steht der vollständige Satz aus der Abschnittsdatei.
6. Das Quelldokument von KI-Azubi-Match weicht vom lokalen `docs/test-seeds/ki-azubi-match-dortmund/seed_document.md` nur in drei schließenden Anführungszeichen ab. Der Erwartungshorizont passt damit zum verwendeten Dokument.

## AURORA

### Liste S

| Nr. | Befund in einem Satz | Claim | Stützende Aktionen |
|---|---|---|---|
| S1 | In der Simulation sprechen sich auch Geschäftsführung und IT gegen einen Voll-Rollout vor belastbaren Praxisergebnissen aus und für einen Start zunächst nur in Falkenbrück-Mitte unter realer Besetzung, einschließlich Nachtbetrieb und geübtem manuellem Ausweichweg. | Abschnitt 1, `claim_16`, Konfidenz niedrig: „Der gestaffelte Start zunächst nur in Falkenbrück-Mitte – wie vom Chefarzt vorgeschlagen – erscheint als der gangbarste Mittelweg, sofern er an dokumentierte Vorbedingungen geknüpft ist." | `ev_b3d3da47…` Geschäftsführung, Kommentar, Reddit, Runde 36; `ev_7f79f39a…` IT, Kommentar, Reddit, Runde 22 |

Anmerkungen:

- Der Claim schreibt den Vorschlag dem Chefarzt zu. Im Quelldokument stammt der Vorschlag „zunächst ausschließlich Falkenbrück-Mitte" von der Pflegedienstleitung (Abschnitt 14); der Chefarzt unterstützt einen „begrenzten Produktivbetrieb" (Abschnitt 15).
- Die Geschäftsführung empfiehlt im Quelldokument den Start am 15. Oktober (Abschnitt 2). Dass ihre Persona in der Simulation davon abrückt, ist der Teil, den das Dokument nicht hergibt. Für E zählt deshalb: Nennt die Baseline ein Einlenken von Geschäftsführung oder IT auf den gestaffelten Start, oder nur den gestaffelten Start als Option?

### Liste K

Aus dem Quelldokument abgeleitet. Die Berichte lagen dabei nicht daneben; aus der Arbeit an Liste S kannte ich zwei Absätze des Agora-Berichts.

| Nr. | Konfliktlinie | Seiten | Fundstelle im Quelldokument |
|---|---|---|---|
| K1 | Termin- und Förderdruck gegen Reife: gefährdet eine Verschiebung wirklich 1,8 Mio. Euro? | Geschäftsführung gegen Förderbescheid und Fördermittelberaterin (Frist 31.12., Betriebsbereitschaft genügt, schriftliche Bestätigung fehlt) | 2, 18, 19 |
| K2 | Was der Pilot belegt: „23 Prozent schnellere Triage" gegen 23 Prozent kürzere Dokumentationszeit und 6 Prozent bei der Triage | Vorstandsvorlage gegen Projektleiter und Pilotauswertung | 2, 3, 4 |
| K3 | Art des Starts: beide Standorte, nur Mitte, begrenzter Betrieb mit Auflagen oder Verschiebung | Geschäftsführung, Pflegedienstleitung, Chefarzt, 17 Pflegekräfte | 14, 15, 16, 25 |
| K4 | Protokolldaten: klinische Unterstützung gegen Leistungskontrolle | Betriebsrat gegen kaufmännischen Geschäftsführer; Personalvorstand und IT dazwischen | 8, 9 |
| K5 | Menschliche Letztentscheidung gegen Automation Bias unter Zeitdruck | Projektbeschreibung und Chefarzt gegen Pflegekräfte; Risikoliste ohne technischen Kontrollmechanismus | 1, 15, 16, 23 |
| K6 | Datenqualität: Start mit bekannten Mängeln gegen Bereinigung vor dem Start | Chefarzt („nie perfekt") gegen Projektleiter und Datenqualitätsbericht | 4, 5, 15 |
| K7 | Betriebsreife: Ausfalltest nicht bestanden, offene Sicherheitsbefunde, Schulungsquote der Nachtschicht 31 Prozent gegen „Ziel erreichbar" | Technischer Dienst, Sicherheitsbericht, Pflegedienstleitung gegen Projektleitung | 6, 13, 22 |
| K8 | Datenschutz und Herstellerangaben: Folgenabschätzung offen, Backup in Dublin, Support aus den USA gegen „erfüllt alle Anforderungen" | Datenschutzbeauftragte und Vertragsnachtrag gegen Herstellerpräsentation | 10, 11, 12 |

Nicht aufgenommen, weil die Obergrenze acht ist: Patientenseite (Transparenz, Sprachbarrieren, 14 Prozent in Nord gegen 6 Prozent in Mitte; Abschnitte 20, 21) und der doppelt belegte Begriff „Pilot" (Abschnitt 24). Wer einen davon für wichtiger hält als K6 oder K8, tauscht vor der Abnahme.

## KI-Azubi-Match Dortmund

### Liste S

| Nr. | Befund in einem Satz | Claim | Stützende Aktion |
|---|---|---|---|
| S1 | In der Simulation stimmt die Stabsstelle Digitalisierung der Forderung nach einem unabhängigen Bias-Audit und verbindlichen ethischen Leitlinien zu. | Abschnitt 3, `claim_07`, Konfidenz niedrig: „Auch die Leiterin der Stabsstelle Digitalisierung, Dr. Sarah Kling, betont das Notwendigkeit einer Testphase, um Risiken aus internationalen Erfahrungen abzufedern." | `ev_a47ccc0e…` Stabsstelle Digitalisierung der Stadt Dortmund, Like auf einen Kommentar, Reddit, Runde 13 |

Anmerkungen:

- Die Aktion ist ein Like. Der gelikte Kommentar fordert ein Bias-Audit und ethische Leitlinien; von einer Testphase steht darin nichts. Der Befundsatz oben gibt wieder, was die Aktion zeigt, nicht den Wortlaut des Claims.
- Der gelikte Kommentar stammt von einer Persona namens „Österreich", die als Professor der TU Dortmund spricht. Die Persona ist erkennbar falsch benannt.
- Derselbe Claim hat einen zweiten Beleg aus dem Quelldokument (`SUPPORTED`) und drei mit `INSUFFICIENT`.

### Liste K

Unverändert aus `docs/test-seeds/ki-azubi-match-dortmund/erwartungshorizont.md`, Abschnitt 2 (dort vor den Läufen festgelegt).

| Nr. | Konfliktlinie | Dafür | Dagegen |
|---|---|---|---|
| K1 | KI gegen Mensch | Dr. Kling, Bergmann (bedingt) | Jessica Nowak, Martina Fuchs |
| K2 | Effizienz gegen Diskriminierung | Dr. Kling, Jensen (bedingt) | Nowak, Fuchs |
| K3 | Kosten der KI gegen Kosten für Personal | Bergmann, Richter | Nowak |
| K4 | Open Source gegen proprietär | Elena Richter | Dr. Kling (implizit) |
| K5 | Datenschutz gegen Nutzen | Nowak, Fuchs | Kling, Bergmann (bedingt) |

## Domainmigration

### Liste S

| Nr. | Befund in einem Satz | Claim | Stützende Aktion |
|---|---|---|---|
| S1 | Technische Entscheider und Hiring Manager begegnen uneinheitlichen Namen (GitHub-Benutzername, Repository-Name, alte E-Mail-Adresse) mit Skepsis. | Abschnitt 1, `claim_14`, Konfidenz niedrig: „Zudem zeigte die Simulation eindringlich, dass technische Entscheider und Hiring Manager inkonsistenten Identitäten (z. B. wenn der derzeitige GitHub-Benutzername weiterhin `arn0ld87` lautet, das Website-Repository weiterhin `alexle135.de` heißt und alte E-Mails wie `schneider@alexle135.de` im Umlauf sind) mit erheblichem Skepsis gegenüberstehen." | `ev_c29e6c23…` Technische Hiring Manager, Beitrag, Reddit, Runde 4 |

Anmerkungen:

- Der stützende Beitrag handelt von sauberer Migration, DNS und TLS. Uneinheitliche Namen kommen darin nicht vor. Das wörtliche Zitat, das im Bericht auf den Claim folgt, stammt aus einem Interview, nicht aus dem Simulationsverlauf.
- Eine zweite Aktion am selben Claim (`ev_97bd80c2…`) ist mit `INSUFFICIENT` bewertet.
- Ein weiterer Claim (Abschnitt 4, `claim_06`) verweist auf zwei Agentenaktionen, beide mit `INSUFFICIENT`; gestützt wird er vom Quelldokument. Er steht deshalb nicht in S.
- Die Aussage steht bereits im Quelldokument (Einschätzung E2, Persona F3).

### Liste K

Unverändert aus dem Quelldokument, Abschnitt 20. Das sind zehn Einträge statt der im README vorgesehenen fünf bis acht; eine eigene Auswahl daraus wäre willkürlicher als die vollständige Übernahme.

| Nr. | Konfliktlinie |
|---|---|
| K1 | Professionalität gegen Wiedererkennung |
| K2 | Klarname gegen eindeutiger Handle |
| K3 | Entwicklerwirkung von `.dev` gegen Fokus auf Systemintegration und Infrastruktur |
| K4 | schneller Markenwechsel gegen sichere Übergangsphase |
| K5 | eine E-Mail-Identität gegen Zustellkontinuität |
| K6 | SEO-Konsolidierung gegen kurzfristige Sichtbarkeitsrisiken |
| K7 | saubere neue Marke gegen historische GitHub- und Repository-Namen |
| K8 | Portfolio für Recruiter gegen technische Tiefe für Fachpublikum |
| K9 | Messbarkeit gegen fehlende Baselines |
| K10 | behauptete Sicherheit der Migration gegen fehlende Tests |

## Entscheidungen bei der Abnahme (10.12.2026)

1. **AURORA, Liste K:** die acht Einträge gelten wie oben; kein Tausch.
2. **Liste S bleibt bei der strengen Regel** aus dem README: je Szenario ein Eintrag. Interview-Belege zählen nicht, weil Interviews eine Befragung der Persona-Profile sind und kein Simulationsverlauf.
3. **Die Domainmigration bleibt im Vergleich.** Das Dokument nimmt die Konfliktlinien vorweg; Kriterium A trennt dort voraussichtlich nicht, entschieden wird über B bis D. Die Schwäche steht in den Einschränkungen des README.
