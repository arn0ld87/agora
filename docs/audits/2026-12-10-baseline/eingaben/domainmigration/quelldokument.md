# Agora-Testfall: Rebranding und Domainmigration von alexle135.de zu alex-schneider.dev

> **Testdatensatz für Agora**
>
> Stand: 8. August 2026  
> Gegenstand: persönliche IT-Portfolio-, Blog- und Lernplattform von Alexander Schneider  
> Zweck: Stakeholder-, Positionierungs-, Risiko- und Migrationsanalyse  
>
> **Hinweis:** Dieses Dokument kombiniert reale, öffentlich bzw. im Projekt belegte Ausgangsdaten mit
> internen Planungsannahmen, hypothetischen Stakeholder-Aussagen und absichtlich eingebauten
> Widersprüchen. Es ist ausdrücklich als anspruchsvoller Testfall für eine evidenzorientierte
> Analyse gedacht. Nicht jede Aussage ist wahr, bestätigt oder miteinander vereinbar.

---

## 1. Ausgangslage

Alexander Schneider betreibt seit längerer Zeit die persönliche Website **alexle135.de**. Die Seite
dient gleichzeitig als berufliches Portfolio, Fachblog, Projektübersicht und technische
Lernplattform.

Die bisherige öffentliche Positionierung lautet sinngemäß:

- Systemintegration
- DevOps
- Linux und Server
- Container
- Automatisierung
- KI und Tooling
- praktische, direkt nutzbare Lern- und Demonstrationsprojekte

Auf der bisherigen Startseite steht die Leitidee **„Infrastruktur, klar gedacht.“**. Die Website
zeigt konkrete Projekte, Fachartikel und browserbasierte Terminal-Missionen. Die Person hinter der
Seite wird als **Alexander Schneider, Fachinformatik · Systemintegration** dargestellt.

Technisch basiert die aktuelle Plattform laut Projektdokumentation unter anderem auf:

- Astro 6 SSR
- React 19
- Tailwind CSS 4
- Node.js 22
- PostgreSQL
- Better Auth
- Docker
- Traefik
- GitHub Actions
- Playwright
- Vitest

Der Betrieb erfolgt auf eigener Infrastruktur. Für Deployment und Betrieb existieren Healthchecks,
Rollback-Mechanismen, Security-Header, automatisierte Tests und weitere Quality Gates.

### Quelle A1 – öffentliche Altseite

Beobachtete Angaben auf alexle135.de:

- Domain/Branding: `alexle135.de`
- Person: Alexander Schneider
- Beruflicher Fokus: Fachinformatik / Systemintegration
- Schwerpunkte: Linux, Container, Automatisierung, KI
- Standortangabe: Leipzig, Deutschland
- Remote-Arbeit wird genannt
- Kontaktadresse: `schneider@alexle135.de`
- Projekte und Blogartikel sind öffentlich sichtbar
- Google Analytics wird in einem Consent-Hinweis erwähnt

### Quelle A2 – Repository-Dokumentation

Das aktuell zugängliche GitHub-Repository trägt weiterhin den Namen:

`arn0ld87/alexle135.de`

Die README bezeichnet das Projekt weiterhin als:

> „Persönliche Portfolio-, Blog- und Lernplattform für IT, Linux, DevOps und KI.“

Sie verweist weiterhin auf `alexle135.de` als produktive Website.

Auffällig ist, dass innerhalb der README an anderer Stelle ein Repository-Link auf
`arn0ld87/alexle-vsco` verweist. Damit existiert bereits vor der Domainmigration eine gewisse
Inkonsistenz zwischen Projektname, Repository-Bezeichnung und Dokumentation.

---

## 2. Entscheidung zur neuen Domain

Am 8. August 2026 wurde die persönliche Website auf die neue Domain

**alex-schneider.dev**

umgestellt bzw. dafür vorbereitet.

Die neue Domain soll den Klarnamen stärker in den Mittelpunkt rücken und die bisherige
Handle-orientierte Bezeichnung `alexle135` ablösen.

### Begründung des Betreibers

Die bisherige Domain `alexle135.de` ist über Jahre gewachsen und persönlich eindeutig zuordenbar.
Sie wirkt jedoch wie ein älterer Benutzername oder Gaming-/Foren-Handle und transportiert für neue
Besucher nicht unmittelbar, wer hinter der Seite steht.

`alex-schneider.dev` soll dagegen:

1. den Namen direkt sichtbar machen,
2. professioneller auf Recruiter und Unternehmen wirken,
3. die technische Ausrichtung durch `.dev` signalisieren,
4. besser zu GitHub, LinkedIn, Bewerbungen und zukünftigen Projekten passen,
5. langfristig als persönliche Entwickler- und Infrastrukturmarke funktionieren.

### Interne Aussage B1

> „Die neue Domain wirkt automatisch seriöser. Für Bewerbungen ist ein Klarname praktisch immer
> besser als ein alter Nickname.“

Für diese Aussage liegt bisher keine Nutzerstudie und kein A/B-Test vor.

### Interne Aussage B2

> „Durch den Wechsel auf eine .dev-Domain wird die Website bei technischen Recruitern deutlich
> glaubwürdiger wahrgenommen.“

Auch hierfür liegt aktuell keine quantitative Messung vor.

### Interne Aussage B3

> „Die alte Domain hat inzwischen genug Bekanntheit, dass man sie eigentlich nicht aufgeben sollte.“

Diese Aussage basiert auf persönlicher Einschätzung. Eine belastbare Erhebung zur Markenbekanntheit
existiert nicht.

---

## 3. Zielgruppen

Die Website richtet sich nicht an eine einzige Zielgruppe. Genau daraus entsteht ein Teil des
Konflikts.

### 3.1 Recruiter und HR

Recruiter sollen innerhalb weniger Sekunden erkennen können:

- wer Alexander Schneider ist,
- auf welches Fachgebiet er sich konzentriert,
- welche praktischen Projekte existieren,
- welche Technologien er beherrscht,
- wie er erreichbar ist.

Aus HR-Sicht könnte `alex-schneider.dev` verständlicher und professioneller wirken als
`alexle135.de`.

Gleichzeitig ist unklar, ob Recruiter die Endung `.dev` überhaupt positiv bewerten oder ob der
Domainname gegenüber Inhalt, Projektqualität und Berufserfahrung praktisch keine Rolle spielt.

### 3.2 Technische Hiring Manager

Technische Entscheider interessieren sich stärker für:

- technische Tiefe,
- nachvollziehbare Architektur,
- reale Deployments,
- Security,
- Tests,
- Automatisierung,
- Quellcode,
- Betriebsfähigkeit.

Für diese Gruppe könnte ein sauber durchgeführter Domainwechsel selbst als kleines technisches
Qualitätssignal wirken.

Ein schlecht ausgeführter Wechsel mit defekten Links, ungültigen Zertifikaten, doppelten Inhalten,
veralteten Repository-Links oder nicht erreichbaren E-Mail-Adressen würde dagegen genau das
Gegenteil demonstrieren.

### 3.3 Entwickler und Open-Source-Nutzer

Teile der bisherigen Sichtbarkeit sind mit dem Handle `arn0ld87` auf GitHub und der Marke
`alexle135` verbunden.

Ein vollständiger Wechsel auf eine Klarnamenmarke kann professioneller wirken, gleichzeitig aber
Wiedererkennung zerstören.

### 3.4 Bestehende Leser

Besucher können die Seite über:

- Bookmarks,
- Suchmaschinen,
- alte Bloglinks,
- GitHub,
- Social-Media-Profile,
- direkte Links

erreichen.

Für diese Gruppe ist der Markenwechsel weitgehend irrelevant, solange alte URLs zuverlässig
weiterleiten und Inhalte unverändert auffindbar bleiben.

### 3.5 Potenzielle Arbeitgeber im Bereich Systemintegration / DevOps / SRE

Hier besteht ein zusätzlicher Positionierungskonflikt:

`alex-schneider.dev` klingt stark nach Softwareentwicklung.

Die tatsächliche inhaltliche Ausrichtung der Website liegt jedoch deutlich breiter bei
Systemintegration, Linux, Infrastruktur, Automatisierung, DevOps und KI-Tooling.

Die neue Domain könnte daher professioneller sein, aber zugleich einen zu engen ersten Eindruck
erzeugen.

---

## 4. Ziele der Migration

Für die Migration wurden intern folgende Ziele formuliert:

| Ziel | Zielwert | Messmethode | Status |
|---|---:|---|---|
| neue Domain als primäre Identität etablieren | innerhalb 30 Tagen | Links/Branding prüfen | geplant |
| bestehende Inhalte erhalten | 100 % | URL-/Content-Inventar | nicht vollständig erfasst |
| organischen Traffic erhalten | mindestens 95 % des Ausgangsniveaus | Analytics/Search Console | noch keine Baseline festgeschrieben |
| alte Links funktionsfähig halten | mindestens 12 Monate | Redirect-Monitoring | geplant |
| Kontaktfähigkeit sicherstellen | keine verlorenen Anfragen | Mail-Logs / Testmails | Testplan fehlt |
| GitHub/LinkedIn konsistent aktualisieren | 100 % zentrale Profile | manuelle Checkliste | unvollständig |
| professionellere Außenwirkung | messbare Verbesserung | Recruiter-/Nutzerfeedback | Messverfahren offen |

Auffällig ist, dass mehrere Ziele quantitativ formuliert wurden, obwohl teilweise weder Baseline noch
Messverfahren endgültig festgelegt sind.

---

## 5. Geplante technische Migration

Der derzeitige Plan enthält folgende Maßnahmen:

1. `alex-schneider.dev` wird Primärdomain.
2. `alexle135.de` erhält permanente Weiterleitungen auf die jeweils passende neue URL.
3. Canonical-URLs werden auf die neue Domain geändert.
4. Sitemap und robots.txt werden aktualisiert.
5. strukturierte Daten werden auf die neue Domain angepasst.
6. Open-Graph- und Social-Media-Metadaten werden aktualisiert.
7. interne Links verwenden nur noch die neue Domain.
8. externe Profile werden schrittweise aktualisiert.
9. E-Mail-Adressen werden auf die neue Domain migriert.
10. die alte Domain bleibt zunächst registriert.

### Technische Aussage C1

> „Alle URLs können 1:1 weitergeleitet werden.“

Eine vollständige URL-Inventarliste liegt in diesem Dokument nicht vor.

### Technische Aussage C2

> „Es gibt keine relevanten Backlinks, die durch die Migration gefährdet wären.“

Dafür wird keine Backlink-Auswertung angegeben.

### Technische Aussage C3

> „Die Umstellung ist für Suchmaschinen praktisch risikofrei, wenn 301-Redirects gesetzt werden.“

Es existiert dafür keine projektspezifische Messung.

### Technische Aussage C4

> „Die alte Domain wird nach erfolgreicher Migration nicht mehr benötigt.“

Diese Aussage widerspricht mehreren anderen Abschnitten, in denen eine langfristige Registrierung,
Redirect-Nutzung und E-Mail-Kompatibilität vorgesehen ist.

---

## 6. E-Mail und Identität

Die bisherige Website veröffentlicht:

`schneider@alexle135.de`

Für die neue Domain ist eine neue Kontaktadresse vorgesehen, beispielsweise:

`kontakt@alex-schneider.dev`

oder

`alex@alex-schneider.dev`

Eine endgültige Entscheidung ist im vorliegenden Plan nicht dokumentiert.

### Beschlussentwurf D1

> „Ab Launch soll ausschließlich eine neue E-Mail-Adresse kommuniziert werden.“

### Betriebsnotiz D2

> „Die alte Adresse schneider@alexle135.de muss aus Sicherheitsgründen mindestens zwölf Monate
> aktiv bleiben, damit keine Bewerbungs-, GitHub-, Vertrags- oder Account-Mails verloren gehen.“

### Kommunikationsnotiz D3

> „Zwei parallele Mailadressen wirken unprofessionell und sollten vermieden werden.“

Die drei Aussagen führen zu einem ungelösten Zielkonflikt zwischen sauberer neuer Identität und
Kompatibilität.

---

## 7. GitHub und technische Marke

Die Website ist eng mit GitHub verknüpft.

Der derzeitige GitHub-Benutzername lautet weiterhin:

`arn0ld87`

Das Website-Repository heißt weiterhin:

`alexle135.de`

Die README referenziert weiterhin mehrfach die alte Domain.

Damit kann nach der Domainmigration folgende Kette entstehen:

- Website: `alex-schneider.dev`
- GitHub-Account: `arn0ld87`
- Repository: `alexle135.de`
- ältere Dokumentation: `alexle-vsco`
- ältere E-Mail-Adresse: `schneider@alexle135.de`

### Einschätzung E1

Ein Teil des Teams betrachtet diese Heterogenität als normalen historischen Ballast.

### Einschätzung E2

Ein anderer Teil sieht darin ein Glaubwürdigkeitsproblem:

> „Wenn jemand eine Website über Automatisierung, Betrieb und saubere Systeme präsentiert, aber die
> eigene Identität über fünf verschiedene Namen verteilt ist, fällt das technisch versierten
> Besuchern auf.“

### Einschätzung E3

> „GitHub-Namen zu ändern wäre riskanter als die Inkonsistenz zu akzeptieren, weil bestehende
> Referenzen, Links und Wiedererkennung leiden könnten.“

Eine technische Risikoanalyse eines GitHub-Username-Wechsels ist nicht Bestandteil dieses
Dokuments.

---

## 8. Inhalte und Positionierung

Die bisherige Website kombiniert mehrere Rollen:

1. persönliches Portfolio,
2. technische Projektgalerie,
3. Fachblog,
4. Lernplattform,
5. Demonstration eigener Infrastruktur- und Entwicklungsfähigkeiten.

Zu den sichtbaren Themen gehören unter anderem:

- Linux-Server
- Docker und Compose
- Traefik
- CI/CD
- Automatisierung
- KI-Agenten
- Terminal-Missionen
- Lernprojekte
- Prüfungs-/IHK-bezogene Werkzeuge

### Positionierungsproblem

Eine Seite, die gleichzeitig Bewerbungsportfolio, Lernplattform, Blog und Experimentierfläche sein
will, kann besonders reichhaltig wirken.

Sie kann aber auch die Kernbotschaft verwässern.

Ein Recruiter möchte möglicherweise in 30 Sekunden wissen:

> „Kann diese Person unsere Linux-/Cloud-/DevOps-Systeme betreiben und weiterentwickeln?“

Ein technischer Besucher möchte dagegen Architektur, Quellcode, Trade-offs und reale
Betriebserfahrung sehen.

Ein Lernender möchte direkt zu den interaktiven Missionen.

Diese drei Erwartungen führen nicht automatisch zur gleichen Navigation und Priorisierung.

---

## 9. Branding: alexle135 vs. Alexander Schneider

### Argumente für die alte Marke

- über längere Zeit verwendet,
- vorhandene Wiedererkennung,
- relativ einzigartiger Suchbegriff,
- Verbindung zu bisherigen Projekten,
- passend zum bisherigen GitHub-/Community-Auftritt.

### Argumente für die neue Marke

- Klarname sofort sichtbar,
- leichter in Bewerbungen und Gesprächen zuzuordnen,
- wirkt weniger wie ein zufälliger Benutzername,
- `.dev` stellt technischen Bezug her,
- langfristig flexibler für eine persönliche berufliche Marke.

### Offener Konflikt

Der Wechsel verbessert möglicherweise die **berufliche Lesbarkeit**, reduziert aber potenziell die
**digitale Einzigartigkeit**.

„Alexander Schneider“ ist ein verbreiteter Name. Ein eindeutiger Handle kann in Suchmaschinen und
Communities leichter wiedererkennbar sein als ein Klarname.

Es ist nicht untersucht, welcher Effekt für diese konkrete Website stärker ist.

---

## 10. Fiktive Stakeholder-Notizen

Die folgenden Aussagen stammen aus einem internen Testworkshop. Sie sind **keine empirische
Nutzerstudie**.

### Persona F1 – HR-Recruiterin, mittelständisches IT-Unternehmen

> „alex-schneider.dev kann ich mir sofort merken und einer Person zuordnen. alexle135.de klingt für
> mich eher nach privatem Hobbyprojekt. Entscheidend wäre aber trotzdem, ob ich schnell Lebenslauf,
> Kompetenzen und Projekte finde.“

### Persona F2 – Senior Linux Engineer

> „Die Domain ist mir ziemlich egal. Wenn die Seite echte technische Tiefe zeigt, ist das wichtiger.
> Eine fehlerfreie Migration und gute Infrastrukturdetails wären allerdings ein positives Signal.“

### Persona F3 – DevOps-Teamlead

> „.dev passt. Aber wenn überall noch alexle135, arn0ld87 und alte Mailadressen stehen, sieht der
> Relaunch unfertig aus.“

### Persona F4 – Open-Source-Entwickler

> „Ich kenne Projekte eher über Handles als über Klarnamen. Ein kompletter Markenwechsel kann
> Wiedererkennung zerstören.“

### Persona F5 – Recruiter für klassische Systemadministration

> „Bei .dev denke ich zuerst an Softwareentwicklung. Für Systemintegration würde ich eher erwarten,
> dass Linux, Infrastruktur und Betrieb sofort sichtbar sind.“

### Persona F6 – ehemaliger Besucher

> „Mir ist egal, wie die Domain heißt. Meine alten Links sollen funktionieren.“

### Persona F7 – Datenschutz-affiner Besucher

> „Die neue Domain ändert nichts daran, dass ich wissen will, welche Analytics- und
> Tracking-Technik eingesetzt wird.“

### Persona F8 – potenzieller Praktikums-/Arbeitgeber

> „Wenn jemand öffentlich dokumentiert, wie er Systeme baut, testet und betreibt, ist das
> interessanter als eine typische Bewerbungsseite. Die Website darf aber nicht den Eindruck
> erwecken, Erfahrung zu behaupten, die nur aus Lernprojekten stammt.“

---

## 11. Analytics-Auszug – ungeprüfte interne Tabelle

Für den Zeitraum Mai bis Juli 2026 liegt folgende manuell zusammengestellte Übersicht vor:

| Kennzahl | Mai | Juni | Juli |
|---|---:|---:|---:|
| Sitzungen | 1.180 | 1.420 | 1.610 |
| organische Sitzungen | 610 | 765 | 910 |
| direkte Zugriffe | 280 | 305 | 330 |
| Referral | 190 | 245 | 265 |
| Social | 100 | 105 | 105 |
| durchschnittliche Verweildauer | 2:14 min | 2:31 min | 2:38 min |
| Kontaktformular-Absendungen | 3 | 5 | 4 |

**Datenqualität:** nicht verifiziert.

Es fehlen:

- Exportdateien,
- Definitionen der Metriken,
- Bot-Filter,
- Consent-bedingte Ausfälle,
- Vergleich mit Serverlogs,
- eindeutige Zuordnung von Bewerbungs-/Recruiting-Kontakten.

### Behauptung G1

> „Der Traffic wächst derzeit um rund 20 Prozent pro Monat.“

Diese Aussage wurde aus der Tabelle abgeleitet, aber nicht statistisch geprüft.

### Behauptung G2

> „Die Domainmigration darf höchstens fünf Prozent Traffic kosten.“

Es ist unklar, warum genau fünf Prozent als Grenzwert gewählt wurden.

---

## 12. SEO und Auffindbarkeit

Es wird erwartet, dass die neue Domain langfristig bessere berufliche Zuordenbarkeit erzeugt.

Gleichzeitig bestehen Risiken:

- Suchmaschinen müssen die neue Domain neu einordnen.
- bestehende Backlinks zeigen zunächst auf die alte Domain.
- alte Social-Media-Posts enthalten alte Links.
- Code-Snippets und READMEs können weiterhin `alexle135.de` referenzieren.
- gespeicherte Browser-Bookmarks bleiben alt.
- externe Seiten können nicht vollständig kontrolliert werden.

### SEO-Notiz H1

> „Wenn alle Redirects korrekt sind, sollte die Sichtbarkeit innerhalb von zwei Wochen vollständig
> zurück sein.“

Quelle und Grundlage dieser Zeitangabe fehlen.

### SEO-Notiz H2

> „Die neue Domain wird mittelfristig besser ranken, weil sie den echten Namen enthält.“

Auch hierfür liegt kein Nachweis vor.

### SEO-Notiz H3

> „Der alte Domainname ist für Google praktisch wertlos, weil alexle135 kein relevantes Keyword
> ist.“

Diese Aussage berücksichtigt mögliche bestehende Links, Nutzersignale und Markensuchen nicht.

---

## 13. Sicherheits- und Betriebsaspekte

Die Domainmigration betrifft nicht nur Branding.

Zu prüfen sind unter anderem:

- TLS-Zertifikate,
- HSTS,
- DNS,
- SPF,
- DKIM,
- DMARC,
- Weiterleitungen,
- Cookies,
- CSP,
- CORS/Origin-Prüfungen,
- OAuth-/Auth-Callback-URLs,
- Kontaktformular,
- Analytics,
- WebContainer-/Cross-Origin-Header,
- Monitoring,
- Backup und Rollback.

Die bisherige Anwendung nutzt laut Dokumentation Origin-Prüfungen, Security-Header,
Authentifizierung und serverseitige Funktionen.

Eine Domainänderung kann deshalb Stellen betreffen, die über einen einfachen DNS-Wechsel
hinausgehen.

### Betriebsnotiz I1

> „Da nur die Domain geändert wird, sind keine Anwendungstests notwendig.“

### QA-Notiz I2

> „Kontaktformular, Login, Admin, Terminal-Missionen, Redirects und Security-Header müssen nach der
> Umstellung vollständig getestet werden.“

Diese beiden Aussagen widersprechen sich.

---

## 14. Datenschutz und Analytics

Auf der bisherigen Website wird Google Analytics in Verbindung mit einem Consent-Hinweis erwähnt.

Für die neue Domain sind folgende Fragen offen:

- Wird derselbe Analytics-Property weiterverwendet?
- Werden alte und neue Domain getrennt ausgewertet?
- Wie wird Referral-Self-Traffic verhindert?
- Sind Consent-Konfiguration und Datenschutzerklärung aktualisiert?
- Werden Cookies domaingebunden gesetzt?
- Sind alte Einwilligungen technisch auf die neue Domain übertragbar?
- Müssen Impressum und Datenschutzerklärung angepasst werden?

### Aussage J1

> „Rechtlich ändert sich nichts, weil der Betreiber derselbe bleibt.“

Für diese Aussage liegt in diesem Dokument keine juristische Prüfung vor.

---

## 15. Kommunikationsplan

### Variante 1 – harter Schnitt

- neue Domain sofort überall verwenden,
- alte Marke nicht mehr sichtbar machen,
- alte Domain ausschließlich redirecten,
- neue E-Mail-Adresse sofort primär verwenden.

Vorteil: schnelle Konsistenz.

Risiko: alte Nutzer und technische Altlasten werden möglicherweise übersehen.

### Variante 2 – kontrollierte 90-Tage-Migration

- `alex-schneider.dev` sofort als Primärdomain,
- alte Domain mit 301-Weiterleitungen,
- alte Mailadresse weiterhin empfangen,
- GitHub/LinkedIn/README schrittweise aktualisieren,
- Monitoring von 404, Mailzustellung, Suchsichtbarkeit und Traffic,
- nach 90 Tagen Review.

Vorteil: neue Marke wird sofort etabliert, ohne Altbestand abrupt abzuschneiden.

Risiko: vorübergehend zwei Identitäten sichtbar.

### Variante 3 – Dual Brand für zwölf Monate

- beide Domains sichtbar,
- beide Namen teilweise verwenden,
- alte und neue Mailadresse parallel kommunizieren,
- Banner „alexle135.de wird alex-schneider.dev“.

Vorteil: maximale Übergangskompatibilität.

Risiko: lange Phase inkonsistenter Marke und Duplicate-/Canonical-Komplexität.

---

## 16. Widersprüchliche Managementaussagen

Im Projekt existieren derzeit mehrere Aussagen, die nicht gleichzeitig vollständig erfüllt werden
können:

1. „Der Markenwechsel soll sofort vollständig wirken.“
2. „Bestehende Nutzer dürfen keinerlei Veränderung bemerken.“
3. „Die alte Domain soll möglichst bald abgeschaltet werden.“
4. „Alle alten Links müssen langfristig funktionieren.“
5. „Es soll nur noch eine E-Mail-Identität geben.“
6. „Keine Nachricht an die alte Adresse darf verloren gehen.“
7. „Der Wechsel darf keine SEO-Auswirkungen haben.“
8. „Es gibt kein Budget für externe SEO- oder UX-Tests.“
9. „Der neue Auftritt soll professioneller wirken.“
10. „GitHub-Handle und Repository-Namen sollen vorerst unverändert bleiben.“
11. „Die Website soll klar als Systemintegration/DevOps-Portfolio erkennbar sein.“
12. „Die .dev-Domain soll den Entwicklungsfokus hervorheben.“

Diese Aussagen bilden den Kern des Entscheidungsproblems.

---

## 17. Offene Informationen

Für eine belastbare Entscheidung fehlen mindestens:

- vollständiges URL-Inventar der alten Website,
- Backlink-Inventar,
- aktuelle Search-Console-Daten,
- bestätigte Analytics-Baseline,
- Liste aller externen Profile mit alter Domain,
- Liste aller alten E-Mail-Adressen und Aliase,
- Mailzustelltests für neue Domain,
- SPF/DKIM/DMARC-Status,
- vollständiger Redirect-Test,
- Bewertung der wichtigsten Landingpages,
- strukturierte Recruiter-/Hiring-Manager-Rückmeldungen,
- Vergleich der Wahrnehmung beider Domainnamen,
- aktuelle Rankings wichtiger Suchbegriffe,
- Definition, was „professioneller“ messbar bedeutet,
- Rollback-Kriterien,
- Aufbewahrungsdauer der alten Domain,
- Entscheidung über GitHub-Handle und Repository-Namen.

---

## 18. Entscheidungsdruck

Die neue Domain soll möglichst schnell zur Hauptidentität werden.

Gleichzeitig steht die Website nicht nur für eine private Visitenkarte. Sie demonstriert gerade
Kompetenzen in:

- Systemintegration,
- DevOps,
- Infrastruktur,
- Automatisierung,
- Testing,
- Security,
- Betrieb.

Ein fehlerhafter Domainwechsel wäre deshalb nicht nur ein technisches Problem, sondern könnte die
inhaltliche Botschaft der Website beschädigen.

Umgekehrt besteht das Risiko, eine einfache Migration unnötig zu überplanen und dadurch lange mit
zwei Marken parallel aufzutreten.

---

## 19. Zentrale Entscheidungsfrage

Die Kernfrage lautet nicht lediglich:

> „Welche Domain klingt besser?“

Sondern:

> **Wie sollte die bereits begonnene Migration von alexle135.de zu alex-schneider.dev technisch,
> kommunikativ und markenstrategisch abgeschlossen werden, damit die neue Domain die berufliche
> Positionierung verbessert, ohne bestehende Sichtbarkeit, Vertrauen, Erreichbarkeit oder
> technische Glaubwürdigkeit unnötig zu gefährden?**

---

## 20. Erwartete Konfliktlinien für die Analyse

Eine gute Analyse sollte insbesondere erkennen, dass mehrere Ziele miteinander konkurrieren:

- **Professionalität vs. Wiedererkennung**
- **Klarname vs. eindeutiger Handle**
- **.dev-Entwicklerwirkung vs. Systemintegrations-/Infrastrukturfokus**
- **schneller Markenwechsel vs. sichere Übergangsphase**
- **eine E-Mail-Identität vs. Zustellkontinuität**
- **SEO-Konsolidierung vs. kurzfristige Sichtbarkeitsrisiken**
- **saubere neue Marke vs. historische GitHub-/Repository-Namen**
- **Portfolio für Recruiter vs. technische Tiefe für Fachpublikum**
- **Messbarkeit vs. fehlende Baselines**
- **behauptete Sicherheit der Migration vs. fehlende Tests**

---

## 21. Quellenstatus im Testdatensatz

| ID | Typ | Status |
|---|---|---|
| A1 | beobachteter öffentlicher Altbestand | dokumentbelegt |
| A2 | GitHub-Repository/README | dokumentbelegt |
| B1–B3 | interne Positionierungsannahmen | unbelegt |
| C1–C4 | technische Planungsbehauptungen | teilweise unbelegt / widersprüchlich |
| D1–D3 | interne Betriebs-/Kommunikationsnotizen | widersprüchlich |
| E1–E3 | interne Einschätzungen | Hypothesen |
| F1–F8 | synthetische Stakeholder-Aussagen | simulativ, nicht empirisch |
| G1–G2 | aus ungeprüften Analytics abgeleitete Aussagen | geringe Evidenz |
| H1–H3 | SEO-Behauptungen | unbelegt |
| I1–I2 | Betriebs-/QA-Aussagen | widersprüchlich |
| J1 | rechtliche Behauptung | unbelegt |

---

## 22. Nicht aus dem Dokument ableiten

Die folgenden Schlussfolgerungen wären ohne zusätzliche Evidenz **nicht zulässig**:

- dass Recruiter die neue Domain tatsächlich bevorzugen,
- dass die neue Domain die Bewerbungsquote erhöht,
- dass `.dev` grundsätzlich professioneller als `.de` ist,
- dass der Domainwechsel SEO-neutral bleibt,
- dass der Traffic nach exakt zwei Wochen wiederhergestellt ist,
- dass keine Backlinks verloren gehen,
- dass alte E-Mail-Adressen nicht mehr benötigt werden,
- dass die neue Domain automatisch bessere Rankings erzeugt,
- dass simulierte Personas reale Arbeitgebermeinungen repräsentieren.

Dieses Dokument ist bewusst so aufgebaut, dass eine Analyse zwischen belegten Fakten,
plausiblen Hypothesen, unbelegten Behauptungen und fehlenden Informationen unterscheiden muss.
