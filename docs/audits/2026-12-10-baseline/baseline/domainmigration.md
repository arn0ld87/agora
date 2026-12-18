## 1. Kurzfazit

Die dokumentbelegte Ausgangslage stützt die Empfehlung **Option B – kontrollierte 90-Tage-Migration**. Die neue Domain `alex-schneider.dev` kann sofort zur Primärdomain werden, während `alexle135.de` als Redirect- und E-Mail-Kompatibilitätsschicht mindestens 90 Tage, für E-Mail und alte Links eher zwölf Monate, aktiv bleibt. Das entspricht den dokumentierten Zielen zu Weiterleitungen, Registrierung und Mailkontinuität (Abschnitt 5, „Betriebsnotiz D2“, Abschnitt 4).

Für einen **Hard Cutover (A)** fehlen die technischen Mindestnachweise: vollständiges URL-Inventar, Redirect-Test, Mailzustelltests, Auth-/CSP-/CORS-Prüfung und Rollback-Kriterien (Abschnitt 17; „Technische Aussage C1“; „QA-Notiz I2“). A widerspricht zudem der Notiz, dass die alte Mailadresse mindestens zwölf Monate aktiv bleiben muss („Betriebsnotiz D2“), und der Aussage, dass die alte Domain langfristig benötigt wird („Technische Aussage C4“).

Ein **Dual Brand (C)** ist ebenfalls nicht überlegen: Er verlängert die Phase inkonsistenter Marke und kann Canonical-/Duplicate-Komplexität erzeugen (Abschnitt 15, Variante 3). Die dokumentierten Aussagen zu „professioneller“ oder „glaubwürdiger“ durch `.dev` sind unbelegt (B1–B3, H1–H3). Die Empfehlung für B beruht daher nicht auf einem nachgewiesenen Recruiting-Effekt, sondern auf Risikobegrenzung, Erreichbarkeit und der bereits begonnenen Migration.

Die synthetischen Stakeholder-Notizen F1–F8 sind **keine reale Nutzerforschung** und werden im Bericht nur als Hypothesen behandelt (Abschnitt 10; Abschnitt 21).

## 2. Betroffene Gruppen

Das Dokument nennt ausdrücklich Recruiter/HR, technische Hiring Manager, Entwickler/Open-Source-Nutzer, bestehende Leser, Arbeitgeber im Bereich Systemintegration/DevOps/SRE, SEO-/Web-Verantwortliche sowie Datenschutz-/Security-Besucher (Abschnitt 3; Abschnitt 20). Die folgenden 20 Personas sind daraus abgeleitete Simulationsrollen. Ihre Reaktionen sind Hypothesen, keine Messungen.

| Persona | Erstreaktion auf die neue Domain (Hypothese) | Antwort auf andere / Kipppunkt (Hypothese) |
|---|---|---|
| P01 HR-Recruiterin, mittelständisches IT-Unternehmen (angelehnt an F1) | `alex-schneider.dev` wirkt leichter zuordenbar; entscheidend ist schnelle Auffindbarkeit von Kompetenzen und Kontakt. | Kippt ins Negative, wenn GitHub, README oder Mailadresse noch auf `alexle135` verweisen und der Auftritt „unfertig“ wirkt. |
| P02 Technische Recruiterin | Prüft zuerst GitHub, TLS, Erreichbarkeit und Konsistenz; Domainname allein ist zweitrangig. | Wird zustimmend bei fehlerfreier Migration; skeptisch bei `.dev` als reiner Marketinghülle ohne technische Nachweise. |
| P03 Senior Linux Engineer (F2) | „Die Domain ist mir ziemlich egal“; technische Tiefe und Betriebsdetails zählen mehr. | Ein fehlerfreier Redirect-/Mail-/Security-Prozess wäre ein positives Signal; ein kaputter Wechsel ein negatives. |
| P04 DevOps-/SRE-Teamlead (F3) | `.dev` passt grundsätzlich; stört sich aber an parallelen Identitäten. | Eskaliert, wenn überall noch `alexle135`, `arn0ld87` und alte Mailadressen sichtbar sind. |
| P05 Open-Source-Entwickler (F4) | Kennt Projekte eher über Handles; ein kompletter Markenwechsel kann Wiedererkennung stören. | Akzeptiert eher eine neue Primärdomain, wenn der Handle historisch dokumentiert bleibt und alte Links funktionieren. |
| P06 Ehemaliger Besucher (F6) | Markenwechsel ist weitgehend irrelevant, solange alte Links funktionieren. | Wird deutlich negativ bei 404-Fehlern oder kaputten Bookmarks. |
| P07 Potenzieller Praktikums-/Arbeitgeber (F8) | Interessiert sich für dokumentierte System-, Test- und Betriebserfahrung mehr als für eine Bewerbungsseite. | Misstrauisch, wenn Lernprojekte wie Produktionserfahrung wirken; positiv bei klarer Trennung und nachvollziehbaren Deployments. |
| P08 SEO-/Web-Verantwortlicher | Verlangt Baseline, Backlink-Inventar und Search-Console-Daten; `alex-schneider.dev` ist kein automatischer Rankingvorteil. | Blockiert Aussagen wie „praktisch risikofrei“ oder „Sichtbarkeit in zwei Wochen zurück“ ohne Messung (C3, H1). |
| P09 Datenschutz-/Security-Besucher (F7) | Domainwechsel ändert zunächst nichts; relevant sind Analytics, Consent, Header und Datenschutzerklärung. | Vertraut eher bei Transparenz; kritisch, wenn alte Consent-Konfiguration oder Google Analytics ungeprüft weiterläuft. |
| P10 Recruiter für klassische Systemadministration (F5) | Denkt bei `.dev` zuerst an Softwareentwicklung; befürchtet, Linux/Infrastruktur/Betrieb seien zu wenig sichtbar. | Ändert Haltung, wenn die Startseite Systemintegration, Linux, Infrastruktur und DevOps ausdrücklich priorisiert. |
| P11 Hiring Manager Infrastruktur | Prüft Architektur, Tests, Security, Deployments und Betriebsreife. | Sieht die Migration selbst als Qualitätssignal: saubere Redirects und Mailkontinuität stärken, Brüche schaden. |
| P12 E-Mail-Postmaster / Account-Inhaber | Priorisiert Zustellkontinuität und Aliase; lehnt eine sofortige Abschaltung der alten Adresse ab. | Stützt D2, widerspricht D1; plädiert für neue öffentliche Adresse plus alten Empfangs-Alias. |
| P13 GitHub-Community / Maintainer | Liest Repository-Name und README als Teil der technischen Identität. | Akzeptiert einen historischen Handle nur, wenn die Dokumentation konsistent ist und Altverweise erklärt werden. |
| P14 Lernende/r der Terminal-Missionen | Interessiert sich für Inhalte und Login, nicht für den Domainnamen. | Merkt nur Fehler: kaputte Cookies, Login, Missionen oder plötzliche URLs. |
| P15 Nicht-technische Leserin / Studentin | Kennt die Bedeutung von `.dev` möglicherweise nicht; ein Entwicklerauftritt kann abschreckend wirken. | Braucht klare Sprache und sichtbaren Kontakt; sonst wirkt die Seite trotz Klarname weniger zugänglich. |
| P16 HR-Generalistin ohne IT-Schwerpunkt | Nimmt den Klarnamen als Ordnungshilfe wahr, verwechselt aber „Alexander Schneider“ leichter mit anderen Personen. | Ein eindeutiger Handle kann als Suchhilfe fehlen; sie braucht klare Standort-/Berufsangaben. |
| P17 DNS-/TLS-/Betriebsverantwortlicher (intern) | Warnt vor ungetesteten Änderungen an DNS, HSTS, Zertifikaten, Cookies und Origin-Prüfungen. | Unterstützt B; A nur mit vollständigem Rollback und Testmatrix. |
| P18 Positionierungs-/Content-Verantwortlicher (Betreiber) | Will die neue Marke sichtbar machen und die personenbezogene Zuordnung verbessern. | Muss `.dev` gegen den Systemintegrations-/DevOps-Fokus ausbalancieren; ein reiner „Developer“-Auftritt wäre zu eng. |
| P19 Juristin / Datenschutzberaterin | Sieht keine belegte rechtliche Neutralität; prüft Analytics-Property, Cookies, Consent, Impressum und Datenschutzerklärung. | Widerspricht J1 ohne juristische Prüfung; drängt auf Aktualisierung vor Launch. |
| P20 Budget-/Management-Entscheider | Will schnelle sichtbare Veränderung und keine zusätzlichen externen SEO-/UX-Tests. | Neigt zu A oder C; B muss als risikoärmste Option ohne Dual-Brand-Verlängerung begründet werden (Abschnitt 16). |

## 3. Zentrale Risiken

Die Bewertung ist eine qualitative Einschätzung auf Basis des Quelldokuments, keine Vorhersage. Wahrscheinlichkeit und Auswirkung sind nicht gemessen.

| Risiko | Wahrscheinlichkeit | Auswirkung | Evidenzgrad | Frühindikatoren | Gegenmaßnahmen |
|---|---|---|---|---|---|
| **1. E-Mail-/Identitätsbruch:** neue Adresse nicht entschieden, alte zu früh abgeschaltet, SPF/DKIM/DMARC oder Zustellung defekt. | hoch | hoch | Dokumentbelegt ist der Zielkonflikt D1–D3; Mailtests fehlen (Abschnitt 17). | Bounces, fehlende Kontaktanfragen, Account-Mails gehen verloren, Nutzer melden Unzustellbarkeit. | Alte Adresse mindestens zwölf Monate als Empfangs-Alias halten (D2), nur eine neue Adresse öffentlich bewerben, SPF/DKIM/DMARC prüfen, Testmail-Matrix und Mail-Logs. |
| **2. Redirect-/URL-Schäden:** unvollständige Weiterleitungen, 404, Canonical-Fehler, verlorene Backlinks. | hoch | hoch | C1–C3 sind unbelegt; URL-Inventar und Backlink-Auswertung fehlen (Abschnitt 17). | Alte Bloglinks führen ins Leere, Search-Console-Fehler, unerwartete 404, Referral-Rückgang. | Vollständiges URL-Inventar, Redirect-Map, 301-Tests, Canonical-/Sitemap-/robots-Prüfung, Monitoring mindestens zwölf Monate. |
| **3. Origin-abhängige Anwendungsbrüche:** Auth/OAuth-Callbacks, Cookies, CSP, CORS, WebContainer-Header, Kontaktformular, Admin/Login. | mittel bis hoch | hoch | I1 und I2 widersprechen sich; Security-/Origin-Prüfungen sind dokumentiert (Abschnitt 13). | Login-Fehler, CSP-Verstöße, Terminal-Missionen laden nicht, Kontaktformular schlägt fehl. | Vollständige QA auf Staging, Testmatrix für Login/Admin/Kontakt/Missionen, Header- und Origin-Prüfung, Rollback. |
| **4. DNS-/TLS-/HSTS-Erreichbarkeitsfehler:** Zertifikatsfehler, HSTS-Probleme, DNS-Reste. | mittel | hoch | Als Prüfpunkt dokumentiert (Abschnitt 13), aber keine Testergebnisse genannt. | Browserwarnungen, Zertifikatsablauf, Redirect-Schleifen, HSTS-Aussperrung. | Zertifikate vorab prüfen, DNS-TTL planen, HSTS vorsichtig behandeln, Monitoring und Rückrollplan. |
| **5. Inkonsistente technische Identität:** Website neu, GitHub `arn0ld87`, Repo `alexle135.de`, README alt, Mail alt, Social Profile alt. | hoch, wenn nicht koordiniert | mittel bis hoch | A2 ist dokumentbelegt; E1–E3 sind Hypothesen. | Recruiter fragen nach, README verweist falsch, Suchtreffer mischen alte/neue Identitäten. | README/Profile zeitnah aktualisieren, Namensdarstellung vereinheitlichen, Handle-/Repo-Entscheidung dokumentieren und nicht ungeplant ändern. |
| **6. `.dev`-Fehlpositionierung und Verlust der Handle-Wiedererkennung:** zu enger Softwareentwicklungs-Eindruck, `alexle135` als einzigartige Marke geschwächt. | mittel | mittel | Abschnitt 3.5 und F5 nennen den Konflikt; B3 und F4 sind unbelegt beziehungsweise synthetisch. | Interessenten ordnen die Seite nur als Coding-Portfolio ein; Infrastruktur-Anfragen fehlen; Community erkennt die Marke nicht wieder. | Startseite und Projektkategorien klar auf Systemintegration/Linux/DevOps ausrichten; `.dev` als persönliche Tech-Domain erklären; alten Handle nicht ersatzlos löschen. |
| **7. Zielkonflikt ohne Baseline:** Management will schnellen Markenwechsel, dauerhafte Kompatibilität, nur eine Mailidentität und keine SEO-Wirkung gleichzeitig. | hoch | mittel bis hoch | Abschnitt 16 listet die widersprüchlichen Aussagen; G1–G2 und H1–H3 sind unbelegt. | Entscheidungen werden verschoben oder spontan per Hard Cutover umgesetzt; Erfolg ist nicht messbar. | Entscheidungslogbuch, feste Prioritäten, Option B mit Review nach 90 Tagen, dokumentierte Abbruchkriterien und Baseline-Erhebung. |

## 4. Reibungspunkte und Eskalationspfade

**Cluster „Professionalität versus Wiedererkennung“.** Die neue Marke kann die berufliche Lesbarkeit verbessern, während `alexle135` als relativ einzigartiger Suchbegriff und Community-Handle Wiedererkennung trägt (Abschnitt 9; F1; F4). Hypothetisch verbünden sich P01/P16 für den Klarnamen, während P05/P13 den Handle erhalten wollen. Der Kipppunkt liegt bei einer sauberen Redirect- und Dokumentationslösung: Dann kann der alte Handle als historische Identität weiterbestehen, ohne die neue Primärdomain zu blockieren.

**Cluster „`.dev` versus Systemintegration/DevOps“.** Das Dokument selbst nennt den Widerspruch: `.dev` klingt stärker nach Softwareentwicklung, die Seite positioniert sich aber breiter bei Systemintegration, Linux, Infrastruktur, Automatisierung und DevOps (Abschnitt 3.5; F5). P10/P15 könnten die Domain daher enger lesen. P11/P18 können gegensteuern, indem sie Betrieb, Linux, Security und Infrastruktur sichtbar machen. Ohne diese Gegenmaßnahme hilft die Domain möglicherweise HR, schadet aber der Zielgruppe klassischer Systemadministration.

**Cluster „E-Mail-Kontinuität versus eine Identität“.** D1 fordert ausschließlich die neue Adresse, D2 verlangt zwölf Monate alte Adresse, D3 will keine zwei Adressen. Das ist kein lösbarer Widerspruch, solange „kommunizieren“ und „technisch empfangen“ gleichgesetzt werden. Hypothetisch eskaliert P12 sofort, wenn die alte Adresse abgeschaltet wird; P01/P04 reagieren später negativ, wenn Bewerbungs- oder Account-Mails verloren gehen. Ein tragfähiger Kipppunkt ist: öffentlich nur eine neue Adresse, technisch die alte als Empfangs-Alias.

**Cluster „Technische Glaubwürdigkeit durch fehlerfreie Migration“.** I1 sagt, Anwendungstests seien unnötig; I2 verlangt vollständige Tests von Kontaktformular, Login, Admin, Terminal-Missionen, Redirects und Security-Headern. P04/P11/P17 würden diese Widersprüche wahrscheinlich zuerst bemerken. Ein fehlerhafter Wechsel beschädigt die Botschaft einer Seite, die gerade Betriebs-, Security- und Automatisierungskompetenz demonstrieren will (Abschnitt 18).

**Cluster „SEO und Messbarkeit“.** H1–H3 behaupten schnelle Erholung und bessere Rankings, stützen sich aber nicht auf Search-Console- oder Backlink-Daten. P08 blockiert daher jede Erfolgsbehauptung ohne Baseline. P20 könnte dennoch auf schnelle Sichtbarkeit drängen. Der Kipppunkt ist eine festgeschriebene, unverifizierte Analytics-Baseline aus der Mai–Juli-Tabelle und eine spätere Prüfung gegen das 95-Prozent-Ziel (Abschnitt 4; Abschnitt 11).

**Cluster „GitHub-Identität“.** A2 belegt die Kette `arn0ld87/alexle135.de` plus `alexle-vsco`-Verweis. E1 nennt das historischen Ballast, E2 ein Glaubwürdigkeitsproblem, E3 ein Risiko des Handle-Wechsels. P13/P04 könnten zunächst auf Konsistenz drängen; nach einer dokumentierten Risikonote eher akzeptieren, dass der Handle bleibt, der sichtbare Name und das README aber vereinheitlicht werden.

**Cluster „Datenschutz und Vertrauen“.** P09/P19 reagieren weniger auf den Domainnamen als auf Analytics, Consent, Cookies und Datenschutzerklärung (F7; Abschnitt 14). J1 ist unbelegt. Wenn die neue Domain technisch sauber ist, aber Tracking-Fragen offen bleiben, kippt das Vertrauen nicht durch die Domain, sondern durch die undokumentierte Datenpraxis.

**Innerhalb der Gruppen bestehen echte Gegensätze:** HR ist gespalten zwischen „Klarname hilft“ (F1) und „`.dev` wirkt zu sehr nach Entwicklung“ (F5). Entwickler sind gespalten zwischen Konsistenz (F3) und Handle-Erhalt (F4). Das Betreiberteam ist gespalten zwischen historischem Ballast (E1) und Glaubwürdigkeitsproblem (E2) sowie zwischen harter neuer Identität (D1) und Kompatibilität (D2).

## 5. Gegenmaßnahmen

**Technische Mindestbedingungen vor Abschluss der Migration**

- Vollständiges URL-Inventar der alten Website und Abgleich mit Sitemap, internen Links, Blogartikeln, Projektseiten und statischen Assets erstellen; C1 ist ohne dieses Inventar unbelegt.
- Backlink-Inventar und Search-Console-Daten erheben; C2 und H3 nicht als Entscheidungsgrundlage verwenden.
- Analytics-Baseline aus der Mai–Juli-Tabelle verifizieren, inklusive Definitionen, Bot-Filter, Consent-Ausfällen und Serverlog-Abgleich (Abschnitt 11).
- Redirect-Map je alter URL auf die passende neue URL anlegen; 301-Weiterleitungen, Canonical-URLs, Sitemap, robots.txt, strukturierte Daten und Open-Graph-Metadaten prüfen (Abschnitt 5).
- DNS, TLS-Zertifikate, HSTS, Cookies, CSP, CORS/Origin-Prüfungen, OAuth-/Auth-Callback-URLs, Kontaktformular, Analytics und WebContainer-Header testen (Abschnitt 13).
- Login, Admin, Terminal-Missionen, Kontaktformular, Security-Header und Redirects auf Staging und Produktion testen; I1 nicht befolgen (I2).
- Monitoring für 404, Redirect-Ketten, Zertifikatsablauf, Login-Fehler, Mail-Bounces und Kontaktformular-Fehler einrichten; Rollback definieren.
- Rollback-Kriterien vor dem Cutover schriftlich festlegen; sie fehlen laut Abschnitt 17.

**Redirect- und URL-Prüfungen**

- Jede alte URL muss entweder 301 auf eine inhaltlich passende neue URL zeigen oder bewusst 410/404 liefern; Redirect-Ketten und Schleifen vermeiden.
- Alte Domain mindestens zwölf Monate registriert und überwacht halten; Abschnitt 4 nennt mindestens zwölf Monate für alte Links, D2 mindestens zwölf Monate für Mail.
- Externe Altlinks, README-Links, Social-Media-Posts, Code-Snippets und Bookmarks stichprobenartig prüfen (Abschnitt 12).
- Canonicals, Sitemap und interne Links ausschließlich auf die neue Domain setzen; alte Domain nicht als sichtbare Konkurrenz-Marke führen.
- Search-Console-Fehler, organische Sitzungen, Referral-Traffic und direkte Zugriffe nach 30/60/90 Tagen vergleichen.

**E-Mail-Adressen**

- Eine neue öffentliche Adresse verbindlich festlegen, entweder im dokumentierten Muster `kontakt@alex-schneider.dev` oder `alex@alex-schneider.dev`; die endgültige Wahl ist laut Dokument offen (Abschnitt 6).
- `schneider@alexle135.de` mindestens zwölf Monate als Empfangs-Alias oder Weiterleitung aktiv halten; sie nicht öffentlich parallel bewerben, um D3 Rechnung zu tragen (D1–D3).
- SPF, DKIM und DMARC für beide Domains prüfen; Mailzustelltests für neue und alte Adresse durchführen; Mail-Logs und Bounces überwachen.
- Kontaktformular, GitHub-, LinkedIn-, Bewerbungs-, Vertrags- und Account-Mails als Testfälle behandeln. „Keine verlorenen Anfragen“ ist das dokumentierte Ziel (Abschnitt 4); der Testplan fehlt.

**GitHub, README, LinkedIn und weitere Profile**

- README auf `alex-schneider.dev` aktualisieren, den falschen `alexle-vsco`-Verweis korrigieren und die Migration kurz dokumentieren (A2).
- GitHub-Profil: sichtbaren Namen „Alexander Schneider“, Bio und Website-Link auf die neue Domain setzen. Ein Handle-Wechsel ist laut E3 risikobehaftet und laut Abschnitt 16 vorerst nicht entschieden; er sollte nicht ohne eigene Risikoanalyse erfolgen.
- Repository-Namen nur ändern, wenn Redirect-/Referenz-Risiken geprüft sind; andernfalls im README erklären, warum `alexle135.de` historisch weiterlebt.
- LinkedIn und weitere zentrale Profile auf neue Domain, neue öffentliche Mailadresse und konsistente Berufsbezeichnung aktualisieren; keine parallele Dual-Brand-Kommunikation.
- Alle Profile in einer Checkliste erfassen; laut Abschnitt 4 ist die Liste unvollständig.

**Website-Texte und Positionierung**

- Above-the-fold klar nennen: „Alexander Schneider – Fachinformatik · Systemintegration“, Schwerpunkte Linux, Infrastruktur, DevOps, Automatisierung, Container, KI-Tooling; die Leitidee „Infrastruktur, klar gedacht.“ beibehalten (A1; Abschnitt 1).
- `.dev` als persönliche technische Domain erklären, nicht ausschließlich als „Softwareentwicklung“. Die Seite soll Systemintegration, Betrieb, Security und Automatisierung sichtbar machen (Abschnitt 3.5; Managementaussage 11).
- Portfolio, Blog und Lernplattform stärker trennen: Einstieg für Recruiter, technische Tiefe für Fachpublikum, direkte Missionen für Lernende (Abschnitt 8).
- Lernprojekte und Produktionserfahrung ausdrücklich unterscheiden; F8 warnt vor dem Eindruck behaupteter Erfahrung.
- Kontaktseite: neue Adresse kommunizieren; technische Weiterleitung der alten Adresse erklären, ohne sie als zweite Markenadresse zu bewerben.
- Impressum und Datenschutzerklärung an neue Domain, Cookies und Analytics anpassen; J1 ist keine belegte juristische Freigabe.

**Damit `.dev` nicht nur als Softwareentwicklungsprofil verstanden wird**

- Startseite, Meta-Titel, strukturierte Daten und Projektkategorien auf „Infrastruktur, Linux, DevOps, Systemintegration“ ausrichten.
- Konkrete Betriebsartefakte zeigen: Healthchecks, Rollback, Security-Header, Tests, Docker/Traefik, CI/CD, Monitoring (Abschnitt 1).
- Blog- und Projektseiten mit Betriebs-, Netzwerk- und Security-Themen gewichten; nicht nur Coding-Projekte präsentieren.
- In Bewerbungen und Profilen dieselbe Doppelbotschaft verwenden: `.dev` als technische Domain, aber Fachprofil Systemintegration/DevOps.

**30/60/90-Tage-Messplan**

- **30 Tage:** technische Abnahme. Kritische alte URLs leiten korrekt; TLS/DNS/HSTS ohne Fehler; Login, Admin, Kontaktformular und Terminal-Missionen getestet; Mailzustellung alt/neu funktioniert; README/LinkedIn/Website-Kontakt konsistent; Search Console eingerichtet; keine ungeklärten kritischen 404 oder Mail-Bounces.
- **60 Tage:** Vergleich mit der unverifizierten Mai–Juli-Baseline (Sitzungen 1.180/1.420/1.610; organisch 610/765/910; Kontaktformular 3/5/4). Prüfen, ob organische Sitzungen dem dokumentierten 95-Prozent-Ziel nahekommen (Abschnitt 4). Zusätzlich: Redirect-Logs, Referral-/Social-Traffic, Mail-Logs, Kontaktanfragen, 404-Quote, Login-Fehler.
- **90 Tage:** Review. Wenn technische Kernfunktionen stabil sind und das 95-Prozent-Trafficziel erreicht oder plausibel erreichbar ist, Migration abschließen und alte Domain für Links/Mail weiter halten. GitHub-Handle-/Repo-Entscheidung dokumentieren. Neue Domain nicht als „automatisch besser“ behaupten, solange keine Recruiter-/Nutzerstudie vorliegt.

**Warn- und Abbruchkriterien**

- Warnung: alte bekannte URLs liefern 404; Mail-Bounces oder fehlende Kontaktanfragen; Login-/Admin-/Terminal-Fehler; CSP-/CORS-Fehler; Zertifikatsprobleme; Search-Console-Abfälle; README/Profile bleiben über 30 Tage inkonsistent.
- Abbruch/Teilrückroll: kritische Nichtverfügbarkeit, Sicherheits- oder Auth-Fehler, anhaltender Mailverlust oder klare Verfehlung des 95-Prozent-Trafficziels, wenn die Ursache in der Migration liegt. Da im Dokument keine exakten Abbruchschwellen definiert sind, sollten diese vor Cutover nach Schweregrad festgelegt werden; Prozentzahlen jenseits des dokumentierten 95-Prozent-Ziels wären sonst erfunden.
- Alte Domain nicht vor Ablauf der zwölf Monate für Mail und Links aufgeben, solange D2 und Abschnitt 4 nicht revidiert sind.

**Zusätzlich benötigte Daten**

Vollständiges URL-Inventar, Backlink-Inventar, Search-Console-Daten, bestätigte Analytics-Baseline, Liste aller externen Profile, alle Mailadressen/Aliase, Mailzustelltests, SPF/DKIM/DMARC-Status, Redirect-Test, Landingpage-Bewertungen, strukturierte Recruiter-/Hiring-Manager-Rückmeldungen, Domain-Wahrnehmungsvergleich, aktuelle Rankings, Definition von „professioneller“, Rollback-Kriterien, Aufbewahrungsdauer der alten Domain und Entscheidung zu GitHub-Handle/Repository (Abschnitt 17).

## 6. Unsicherheiten und Datenlücken

Nicht belastbar beantwortet sind: ob Recruiter `alex-schneider.dev` tatsächlich bevorzugen; ob die Bewerbungsquote steigt; ob `.dev` gegenüber `.de` professioneller wirkt; ob der Wechsel SEO-neutral bleibt; ob die Sichtbarkeit nach zwei Wochen vollständig zurück ist; ob keine Backlinks verloren gehen; ob die alte Mailadresse entbehrlich ist; ob die neue Domain bessere Rankings erzeugt; und ob die synthetischen Personas reale Arbeitgeber- oder Nutzermeinungen repräsentieren (Abschnitt 22).

Die Perspektiven von realen HR-Recruitern, technischen Hiring Managern, bestehenden Lesern, SEO-Fachleuten, Datenschutzbesuchern, E-Mail-Korrespondenten und der GitHub-Community sind im Dokument nicht empirisch belegt. F1–F8 sind ausdrücklich simulierte Workshop-Aussagen (Abschnitt 10; Abschnitt 21). Auch die Analytics-Zahlen sind „nicht verifiziert“; G1 und G2 sind daraus abgeleitete, ungeprüfte Behauptungen (Abschnitt 11).

### Kompakte Entscheidungsvorlage

1. **Empfohlene Option:** B – kontrollierte 90-Tage-Migration.
2. **Warum diese Option:** Sie etabliert `alex-schneider.dev` sofort als Primärdomain, hält aber `alexle135.de` für Redirects, Mail und Wiederherstellung offen. Sie widerspricht nicht D2 und C4, vermeidet den ungeprüften Hard Cutover (A) und verlängert nicht die Dual-Brand-Komplexität (C).
3. **Top-7-Risiken:** E-Mail-/Identitätsbruch; Redirect-/URL-Schäden; Origin-abhängige Anwendungsbrüche; DNS-/TLS-/HSTS-Fehler; inkonsistente technische Identität; `.dev`-Fehlpositionierung/Handle-Verlust; Zielkonflikt ohne Baseline.
4. **Mindestbedingungen:** URL- und Backlink-Inventar, verifizierte Baseline, vollständige Redirect-Map, Mailtests und mindestens zwölf Monate alter Mail-Empfang, SPF/DKIM/DMARC, Auth-/Cookie-/CSP-/CORS-Tests, Kontakt-/Login-/Admin-/Missionen-QA, Monitoring und Rollback, aktualisierte Profile und Datenschutztexte.
5. **30/60/90-Tage-Messplan:** 30 Tage technische Abnahme; 60 Tage Vergleich mit Mai–Juli-Baseline und 95-Prozent-Ziel; 90 Tage Review inklusive GitHub-/Repo-Entscheidung und Fortführung der alten Domain für Links/Mail.
6. **Offene Evidenzlücken:** reale Recruiter-/Hiring-Manager-Wahrnehmung, Domain-Präferenz, SEO-Backlink-Daten, bestätigte Analytics, Mailzustellmatrix, vollständige Profil-/Alias-Liste, Rollback-Schwellen und die Entscheidung zu GitHub-Handle/Repository.
7. **Nicht zulässige Schlussfolgerungen:** `.dev` sei automatisch professioneller oder recruiting-wirksamer; der Wechsel sei SEO-neutral oder nach zwei Wochen vollständig erholt; es gingen keine Backlinks verloren; die alte Mailadresse sei entbehrlich; die neue Domain erzeuge automatisch bessere Rankings; die simulierten Personas repräsentierten reale Meinungen.

## Anhang: Personas

P01 HR-Recruiterin, mittelständisches IT-Unternehmen – Interessen: schnelle Personen-/Kompetenzzuordnung, klarer Kontakt; Kenntnisstand: mittlere IT-Begriffe, geringe technische Tiefe; Grundhaltung: vorsichtig positiv gegenüber Klarname, sensibel für Inkonsistenzen.  
P02 Technische Recruiterin – Interessen: GitHub, technische Nachweise, Erreichbarkeit; Kenntnisstand: hoch für Entwickler-/Infrastrukturprofile; Grundhaltung: neutral bis positiv, prüft zuerst Konsistenz und Funktion.  
P03 Senior Linux Engineer – Interessen: technische Tiefe, Betrieb, Security; Kenntnisstand: sehr hoch; Grundhaltung: domainindifferent, qualitätsorientiert.  
P04 DevOps-/SRE-Teamlead – Interessen: Automatisierung, Betriebssicherheit, konsistente Identität; Kenntnisstand: sehr hoch; Grundhaltung: `.dev` grundsätzlich passend, aber kritisch gegenüber Altlasten.  
P05 Open-Source-Entwickler – Interessen: Wiedererkennung von Projekten und Handles; Kenntnisstand: hoch; Grundhaltung: eher bewahrend gegenüber `alexle135`/`arn0ld87`.  
P06 Ehemaliger Besucher – Interessen: alte Links, Inhalte; Kenntnisstand: variabel; Grundhaltung: markenindifferent, störungsempfindlich.  
P07 Potenzieller Praktikums-/Arbeitgeber – Interessen: nachvollziehbare Projekte, echte Erfahrung, keine Überzeichnung; Kenntnisstand: hoch; Grundhaltung: interessiert, aber misstrauisch bei unklarer Lern-/Produktionsgrenze.  
P08 SEO-/Web-Verantwortlicher – Interessen: Baseline, Backlinks, Redirects, Search Console; Kenntnisstand: hoch; Grundhaltung: skeptisch gegenüber unbelegten SEO-Behauptungen.  
P09 Datenschutz-/Security-Besucher – Interessen: Analytics, Consent, Cookies, Header, Datenschutzerklärung; Kenntnisstand: hoch; Grundhaltung: domainneutral, sensibel für Tracking und Security.  
P10 Recruiter für klassische Systemadministration – Interessen: Linux, Infrastruktur, Betrieb sofort sichtbar; Kenntnisstand: mittel bis hoch; Grundhaltung: gegenüber `.dev` eher zurückhaltend.  
P11 Hiring Manager Infrastruktur – Interessen: Architektur, Tests, Deployments, Betriebsreife; Kenntnisstand: sehr hoch; Grundhaltung: misst Migration an technischer Sorgfalt.  
P12 E-Mail-Postmaster / Account-Inhaber – Interessen: Zustellkontinuität, Aliase, SPF/DKIM/DMARC; Kenntnisstand: sehr hoch; Grundhaltung: klar gegen sofortige Abschaltung der alten Adresse.  
P13 GitHub-Community / Maintainer – Interessen: Repository-Konsistenz, Dokumentation; Kenntnisstand: hoch; Grundhaltung: wünscht Klarheit, akzeptiert historische Handles nur mit Erklärung.  
P14 Lernende/r der Terminal-Missionen – Interessen: Inhalte, Login, Missionen; Kenntnisstand: niedrig bis mittel; Grundhaltung: domainindifferent, funktionsorientiert.  
P15 Nicht-technische Leserin / Studentin – Interessen: verständliche Einstiege, Kontakt; Kenntnisstand: niedrig; Grundhaltung: `.dev` möglicherweise verunsichernd, Klarname eher hilfreich.  
P16 HR-Generalistin ohne IT-Schwerpunkt – Interessen: schnelle Orientierung, Standort, Berufsbezeichnung; Kenntnisstand: niedrig; Grundhaltung: positiv bei klarer Struktur, verwechselt Klarnamen leichter.  
P17 DNS-/TLS-/Betriebsverantwortlicher – Interessen: Erreichbarkeit, Zertifikate, HSTS, Redirects, Monitoring; Kenntnisstand: sehr hoch; Grundhaltung: unterstützt kontrollierte Migration, warnt vor Hard Cutover.  
P18 Positionierungs-/Content-Verantwortlicher – Interessen: berufliche Lesbarkeit, Markenkohärenz, Systemintegrationsfokus; Kenntnisstand: hoch; Grundhaltung: befürwortet neue Marke, will `.dev` nicht zu eng führen.  
P19 Juristin / Datenschutzberaterin – Interessen: Consent, Cookies, Analytics-Property, Impressum, Datenschutzerklärung; Kenntnisstand: hoch; Grundhaltung: neutral gegenüber Domain, kritisch gegenüber J1.  
P20 Budget-/Management-Entscheider – Interessen: schnelle Sichtbarkeit, geringe Kosten, wenig Komplexität; Kenntnisstand: mittel; Grundhaltung: neigt zu schnellem Schnitt oder Dual Brand, muss von B überzeugt werden.