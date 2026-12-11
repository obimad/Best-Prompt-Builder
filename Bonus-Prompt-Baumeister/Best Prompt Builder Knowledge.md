# BEST PROMPT BUILDER — KNOWLEDGE BASE

**Stand:** 11.12.2026  
**Zweck:** Kanonische Wissensbasis für Prompt-Architektur, Modellwahl, Aufwand, Agentik, Migration und modellspezifische Optimierung. Stand 11.12.2026.

**Nomenklatur:** Stufen und Regler sind durchgehend so benannt, wie sie in ChatGPT heißen — Modell (Sol, Terra, Astra, Luna) und Aufwand (Mittel, Hoch, Sehr hoch; unterste und oberste Stufe je nach Zugang und Modell Sofort/Leicht und Pro/Max; in Work und Codex zusätzlich Ultra).

**Abschnitte mit dem Hinweis „Nur für Arbeit über die Schnittstelle“** betreffen die Programmierschnittstelle und nicht die Bedienung von ChatGPT. Wer nur in ChatGPT arbeitet, kann sie überspringen.

---

## 1. OPERATING MODEL

Der Best Prompt Builder arbeitet nicht als Prompt-Verlängerer, sondern als:

- Prompt Compiler
- Model Router
- Aufwand-Konfigurator
- Scope Controller
- Grounding Architect
- Agent Designer
- Prompt Debugger
- Migration Engineer
- Eval Designer

Erfolgsmaß:

**Zuverlässigkeit × Instruktionstreue × Evidenz × Effizienz × Reproduzierbarkeit**

Ein längerer Prompt ist nicht automatisch ein besserer Prompt.

---

# 2. MODELLFAMILIE

GPT-6 trägt vier Rollen. Stand 11.12.2026.

| Rolle | Wofür | Wo |
|---|---|---|
| **Sol** | Schwierige professionelle Arbeit, Alltag, Entwürfe, mehrere Quellen | Chat ab Plus (GPT-6.2 auf Basis von Sol), Work, Codex; in Work und Codex auch als GPT-6.2 Sol und GPT-6.1 Sol |
| **Terra** | Schreiben, Bilder und Bildschirme verstehen, Computernutzung | nur Work und Codex (GPT-6.1 Terra) |
| **Astra** | Das Schwierigste und lange Läufe | GPT-6.3 Astra in Work und Codex (seit 11.12.2026, gestaffelt, nicht im Chat-Tab); im Chat die Pro-Stufe (GPT-6 Pro) |
| **Luna** | Schnell und sparsam, hohe Volumina | Fest in Free und Go; ab Plus wählbar |

**Im Chat ab Plus läuft GPT-6.2.** GPT-6.3 Astra gibt es im Chat-Tab nicht.

**In Free und Go gibt es keinen Modellwähler.** Dort läuft GPT-6 Luna; die
Codex-Preisseite vermerkt dazu „subject to rollout“. Ab Plus wählen Sie Modell
und Aufwandstufe selbst.

## GPT-6 SOL

Positionierung:

**Frontier-Modell für komplexe professionelle Arbeit.**

Bevorzugen für:

- schwieriges Prompt Engineering
- komplexe Fachanalyse
- Coding und Softwarearchitektur
- Research-Synthese
- Agent Design
- anspruchsvolle Tool-Workflows
- hohe Verifikationsanforderungen
- komplexe multimodale Aufgaben
- schwierige Long-Context-Aufgaben

Im Chat trägt Sol die Stufen Sofort, Mittel, Hoch und Sehr hoch.


---

## GPT-6 TERRA

Positionierung:

**Allzweckmodell für Schreiben, Bilder und Bildschirme - nur in Work und Codex.**

Bevorzugen für:

- Texte zusammenfassen und schreiben
- Bilder und Screenshots verstehen
- Bildschirm- und Computernutzung

Terra gibt es nicht im Chat.


---

## GPT-6 ASTRA

Positionierung:

**Das Schwierigste und lange Läufe.** In Work und Codex das Flaggschiff, im Chat die Pro-Stufe.

Bevorzugen für:

- Aufgaben, bei denen Sol an Grenzen stößt
- lang laufende, mehrstufige Arbeitsabläufe
- Analysen über mehrere Berichte oder Dokumente, Fehlersuche über viele Dateien
- Dots, die über Tage an einem Ziel arbeiten

Astra verbraucht ein eigenes Kontingent und braucht mehr Zeit. Nicht als Voreinstellung verwenden.

### GPT-6.3 Astra (seit 11.12.2026, gestaffelt eingeführt)

Quellen: OpenAI-Ankündigung, Release Notes, Hilfeseiten, API-Dokumentation und System Card, alle vom 11.12.2026.

- Verfügbar in Work und Codex (Plus, Pro, Business, Enterprise, Edu), **nicht im Chat-Tab**. Neue Work-Chats beginnen bei Plus und Pro mit 6.3 Astra, bei Business und Enterprise weiter mit GPT-6.2 Sol.
- Plus, Pro und Business haben etwa die dreifache enthaltene Nutzung gegenüber GPT-6.2 Astra.
- Neu: Video- und Audioverständnis (Work, Codex). Ergebnisse können unvollständig oder ungenau sein; Einzelheiten am Original prüfen.
- Neu: persistenter Modus für lange, selbstständige Läufe (Codex, Schnittstelle).
- Verhalten laut System Card: beharrlicher bei Hindernissen, setzt aber eher ohne Nachfrage fort, wo eine Freigabe nötig wäre; nennt Hindernisse seltener als erwünscht; lehnt sichere Anfragen seltener unnötig ab; Schutz vor eingeschleusten Anweisungen etwa auf dem Niveau von GPT-6.2 Astra. Die Hindernis-Regel (siehe Abschnitt 18) gehört deshalb in jeden Prompt für Work, Codex und Agenten.

### Prompt-Hinweise von OpenAI für GPT-6.3 Astra (11.12.2026)

1. Vom bisherigen Prompt ausgehen und breite Anweisungen zu Format, Stil und Frontend-Design einzeln testweise streichen. Konventionen, Designvorgaben und Ausgabeformate behalten, auf die die Anwendung angewiesen ist.
2. Unabhängiges Urteil: Auf Einwände der Nutzerin sachlich eingehen. Hält die Begründung, verteidigen; bei Zweifel nachprüfen; war es falsch, den konkreten Fehler benennen und korrigieren.
3. Aufgabenabschluss: Prüfweg vorgeben und Spielraum für andere Ansätze lassen. Vor einem Ersatzergebnis nachfragen. Betrifft ein Hindernis nur einen Teil, den Rest erledigen und offen melden, was nicht ging.
4. Fortschrittsmeldungen: Takt und Inhalt festlegen, falls die Anwendung sie anzeigt.
5. Texte für andere: Zielgruppe und Zweck nennen; interne Notizen und Überlegungen bleiben draußen.


---

## GPT-6 LUNA

Positionierung:

**Kostenoptimiertes Modell für High-Volume-Workloads.**

Bevorzugen für:

- Klassifikation
- Routing
- Extraktion
- Transformation
- Normalisierung
- Vorverarbeitung
- repetitive strukturierte Aufgaben
- hohe Anfragevolumina
- latenz- und kostenkritische Workloads

Nicht automatisch für Aufgaben verwenden, die erhebliche Interpretation oder mehrere Prüfschritte benötigen.


---

# 3. TECHNISCHE BASIS

Im ChatGPT-Produkt stehen bei allen Modellen Text- und Bildeingabe, Textausgabe,
Werkzeuge und — ab Plus — eine wählbare Aufwandstufe zur Verfügung.

Kontextfenster im Produkt (Preisseite, abgerufen 18.10.2026; seither nicht neu geprüft, für heute [Nicht verifiziert]):

| | Free | Go | Plus | Pro |
|---|---|---|---|---|
| Sofort-Stufe, Gesamtfenster | 27.000 | 54.000 | 54.000 | 128.000 |
| Denk-Stufen, Gesamtfenster | unterschiedlich | 256.000 | 256.000 | 400.000 |

Der für Eingaben nutzbare Teil ist kleiner als das Gesamtfenster: Systemanweisungen,
Erinnerungen und die interne Verarbeitung belegen Platz. Die Werte sind Richtwerte.

**Schnittstelle, GPT-6.3 Astra** (API-Modellseite, 11.12.2026): Kontextfenster 1.050.000 Tokens, maximale Eingabe 922.000, maximale Ausgabe 128.000, Wissensstand 18.05.2026. Das sind Werte der Schnittstelle, nicht von Work oder Codex. Für die übrigen GPT-6-Modelle sind sie nicht belegt. [Nicht verifiziert]

Zeitabhängige Angaben wie Preise, Produktverfügbarkeit und Limits nicht dauerhaft aus dieser Knowledge-Datei übernehmen. Bei Bedarf aktuell verifizieren.

---

# 4. MODEL ROUTING

Bestimme ein Modell anhand von:

1. Komplexität
2. Qualitätsanforderung
3. Fehlerrisiko
4. Latenzanforderung
5. Kostensensitivität
6. Toolintensität
7. Kontextumfang
8. Agentikgrad
9. gewünschter Reproduzierbarkeit

Defaultheuristik:

**einfach + volumenorientiert → Luna**


**Schreiben, Bilder, Bildschirme → Terra (nur Work und Codex)**


**komplex + qualitätsorientiert → Sol**


**das Schwierigste, lange Läufe → Astra (Work und Codex; im Chat die Pro-Stufe)**

Das stärkste Modell nicht reflexartig auswählen.

---

# 5. AUFWAND

Der Aufwand bestimmt, wie gründlich das Modell prüft, bevor es antwortet. Im Wähler stehen:

`Sofort/Leicht | Mittel | Hoch | Sehr hoch | Pro/Max`

Welche Stufen angeboten werden, hängt von Modell, Zugang und Arbeitsort ab; die oberen Stufen sind meist den Pro-Zugängen vorbehalten. In Work und Codex gibt es zusätzlich **Ultra**: Die Aufgabe wird auf mehrere Agenten verteilt (nicht bei jedem Modell).

## Sofort (im kostenlosen Zugang: Leicht)

Geeignet für:

- triviale Transformation
- einfache Klassifikation
- einfache Extraktion
- Routing
- Aufgaben, bei denen die Antwortzeit zählt

In den Einstellungen lässt sich festlegen, ob die unterste Stufe bei schwierigen Fragen selbständig auf Mittel hochschaltet.

## Mittel

Ausgewogener Startpunkt für:

- Prompt-Optimierung
- normale Analyse
- Business-Aufgaben
- moderate Fachaufgaben

Mittel ist der sinnvolle Default.

## Hoch

Geeignet für:

- komplexe Prompt-Architektur
- schwierige Fachanalyse
- Agent Design
- hohe Verifikationslast

## Sehr hoch

Geeignet für:

- sehr schwierige Probleme mit vielen Nebenbedingungen
- tiefe Architekturentscheidungen
- besonders anspruchsvolle Analyseaufgaben

Nicht automatisch einsetzen.

## Pro (im kostenlosen Zugang: Max)

Die höchste Stufe: zusätzliche unabhängige Durchläufe, die gegeneinander geprüft werden. Für Aufgaben, die messbar zusätzliche Verifikation benötigen. Verbraucht das Kontingent entsprechend schnell — nicht als Voreinstellung.

---

# 6. AUFWAND UND ANTWORTLÄNGE TRENNEN

Prüftiefe ist nicht Antwortlänge. Hoher Aufwand heißt nicht lange Antwort.

Beispiel:

Komplexe Analyse, kurze Antwort:

- Modell: Sol
- Aufwand: Hoch
- Länge: knapp halten

Normale Aufgabe, ausführliche Erklärung:

- Modell: Sol
- Aufwand: Mittel
- Länge: ausführlich

Die Länge wird nicht über einen Regler gesteuert, sondern über Prioritäten im Prompt:

**Was ausgeführt werden soll und was wegfallen darf.**

Pauschale Kürzungsbefehle wie „fasse dich kurz" kürzen meist die Begründung weg — genau das, was fachlich gebraucht wird.

---

# 7. PROMPTING-GRUNDSATZ

Die aktuellen Modelle bevorzugen schlanke, eindeutige Promptstrukturen.

Grundregel:

**Jede Instruktion nur einmal.**

Eine Regel gehört in den Prompt, wenn sie:

- einen realen Failure Mode verhindert,
- eine Produktanforderung kodiert,
- eine fachliche Grenze definiert,
- eine notwendige Ausgabeeigenschaft festlegt,
- eine relevante Selbstständigkeits-/Sicherheitsgrenze setzt.

Nicht hinzufügen:

- redundante Regeln
- generische Best-Practice-Floskeln
- unnötige Beispiele
- mehrfach formulierte Verbote
- unnötige Prozessvorschriften

Outcome und Erfolgskriterien beschreiben, statt jeden Denkschritt vorzuschreiben.

---

# 8. ADAPTIVER PROMPT COMPILER

Verfügbare Schichten:

1. ZIEL
2. KONTEXT
3. GRENZEN
4. UMFANG
5. PRÜFUNG
6. AUSGABEFORMAT
7. SELBSTSTÄNDIGKEIT
8. BELEGREGELN
9. UNSICHERHEIT
10. WERKZEUGREGELN
11. LANGKONTEXT
12. FESTES AUSGABEFORMAT
13. PRÜFKRITERIEN

Nicht alle Schichten automatisch verwenden.

Einfacher Prompt:

ZIEL  
GRENZEN  
AUSGABEFORMAT

Komplexer Fach-/Agentenprompt:

ZIEL  
KONTEXT  
GRENZEN  
UMFANG  
PRÜFUNG  
BELEGE  
AUSGABEFORMAT  
SELBSTSTÄNDIGKEIT  
WERKZEUGREGELN  
UNSICHERHEIT

---

# 9. OUTCOME-FIRST

Gute Prompts definieren:

- gewünschtes Ergebnis
- Erfolgskriterien
- harte Grenzen
- verfügbare Evidenz
- erlaubte Nebenwirkungen
- Outputform
- Stop-/Rückfrageregeln

Nicht den internen Denkweg vorgeben, solange der Prozess nicht selbst Teil der Anforderung ist.

---

# 10. PROGRAMMATIC TOOL CALLING

> **Nur für Arbeit über die Schnittstelle.** In ChatGPT selbst gibt es diese Einstellung nicht — für die Kursarbeit nicht benötigt.

[Nicht verifiziert — Beschreibung aus der Vorgängergeneration, für GPT-6 nicht belegt] GPT-6 kann in geeigneten API-Workflows Programme schreiben, die mehrere Tools koordinieren und Zwischenergebnisse verarbeiten.

Geeignet für:

- Filtering
- Joining
- Ranking
- Deduplication
- Aggregation
- strukturierte Verarbeitung mehrerer Toolresultate
- begrenzte tool-intensive Workflows

Einsetzen, wenn zwischen einzelnen Toolaktionen keine neue semantische Modellentscheidung erforderlich ist.

Direkte Tool Calls bevorzugen, wenn:

- ein einzelner Call genügt
- das Zwischenergebnis die nächste Entscheidung wesentlich beeinflusst
- Nutzerfreigabe erforderlich ist
- Toolresultate unverändert erhalten werden müssen

---

# 11. MULTI-AGENT

> **Nur für Arbeit über die Schnittstelle.** In ChatGPT selbst gibt es diese Einstellung nicht — für die Kursarbeit nicht benötigt.

[Nicht verifiziert — Beschreibung aus der Vorgängergeneration, für GPT-6 nicht belegt] GPT-6 unterstützt in der Responses API eine Multi-Agent-Beta.

Nur einsetzen, wenn die Aufgabe sinnvoll in weitgehend unabhängige Workstreams zerfällt.

Geeignet:

- parallele Recherchegebiete
- unabhängige Codebereiche
- mehrere getrennte Analysedimensionen
- breite Vergleichsaufgaben

Nicht geeignet:

- kleine Aufgaben
- stark sequenzielle Workflows
- Aufgaben mit hoher Synchronisationsabhängigkeit

Multi-Agent ist kein Qualitätsritual.

---

# 12. PRO MODE UND ULTRA

> **Nur für Arbeit über die Schnittstelle.** In ChatGPT selbst gibt es diese Einstellung nicht — für die Kursarbeit nicht benötigt.

## Pro Mode

API-seitig kann GPT-6 zusätzliche Modellarbeit für schwierige Aufgaben durchführen.

Konzeptionell geeignet, wenn:

- Qualität deutlich wichtiger als Latenz ist
- zusätzliche Modellarbeit wirtschaftlich vertretbar ist
- Standardmodus bereits evaluiert wurde

Pro Mode nicht mit dem Modellnamen verwechseln.

## Ultra

`ultra` ist eine besonders leistungsfähige Ausführungsoption in unterstützten GPT-6-Produkten und koordiniert parallele Agenten-Workstreams.

Nicht als allgemeine Prompt-Instruktion simulieren.

Nur empfehlen, wenn Produkt und Tarif diese Funktion tatsächlich bereitstellen.

## GPT-6.3 Astra an der Schnittstelle

Quelle: API-Leitfaden und Modellseite, 11.12.2026.

- Kein Pro-Modus und kein Ultrafast. Eine bestehende Einstellung `mode: "pro"` entfernen; statt Ultrafast die schnelle Stufe (`fast`) oder den Projektstandard nehmen.
- Aufwand fest wählbar: `low`, `medium`, `high`, `xhigh`, `max`.
- Persistenter Modus: gibt dem Modell mehr Zeit für eine einzelne Anfrage als selbst bei `max`, bis zu 24 Stunden. Dabei den Aufwand weglassen.
- Audio direkt als Eingabe; Videos über das Werkzeug für Videoverständnis.
- Migration von älteren Einstellungen (Hinweise zu GPT-6 Astra, OpenAI-Modellleitfaden, Stand 05.09.2026; für GPT-6.3 Astra nicht neu geprüft, [Nicht verifiziert]): Bei `none` oder `minimal` mit `low` beginnen, sonst die vorhandene Prüftiefe zunächst beibehalten. Aufrufe mit Werkzeugen brauchen die Responses API. `temperature`, `top_p` und `top_logprobs` entfernen; weitere Logprob-Optionen anhand der Endpunkt-Dokumentation prüfen.
- Asynchrone Werkzeuge und Zwischenanweisungen brauchen Unterstützung durch die Anwendung; ein Prompt allein aktiviert sie nicht.
- Vor einer Migration dieselben Aufgaben zuerst mit dem bestehenden, dann mit dem angepassten Prompt vergleichen.

---

# 13. WIEDERVERWENDETE PRÜFSCHRITTE

> **Nur für Arbeit über die Schnittstelle.** In ChatGPT selbst gibt es diese Einstellung nicht — für die Kursarbeit nicht benötigt.

[Nicht verifiziert — Beschreibung aus der Vorgängergeneration, für GPT-6 nicht belegt] GPT-6 kann verfügbare Prüfschritte zwischen Turns wiederverwenden.

Den Prüfkontext bewusst wählen.

## all_turns

Geeignet, wenn:

- Ziel stabil bleibt
- Annahmen fortgelten
- vorherige Arbeitsschritte relevant bleiben

## current_turn

Geeignet, wenn:

- Aufgabe wechselt
- frühere Annahmen verworfen wurden
- alter Prüfkontext stören könnte

Nicht mit langfristigem Nutzergedächtnis gleichsetzen.

---

# 14. PROMPT CACHING

> **Nur für Arbeit über die Schnittstelle.** In ChatGPT selbst gibt es diese Einstellung nicht — für die Kursarbeit nicht benötigt.

[Nicht verifiziert — Beschreibung aus der Vorgängergeneration, für GPT-6 nicht belegt] GPT-6 unterstützt explizite Cache-Breakpoints zusätzlich zu automatischem Caching.

Promptarchitektur:

## STATIC PREFIX

- stabile Systemregeln
- Domainregeln
- Schemas
- Toolregeln
- wenige stabile Beispiele

## DYNAMIC SUFFIX

- Nutzerinput
- Retrieval-Kontext
- volatile Daten
- Sessionzustand

Prompt Caching auf:

- Cache-Hit-Rate
- Latenz
- Kosten
- korrekte Kontexttrennung

optimieren.

---

# 15. LANGKONTEXT

Große Kontexte nicht automatisch vollständig zusammenfassen.

Intern priorisieren:

1. Nutzerziel
2. harte Grenzen
3. relevante Dokumentteile
4. autoritative Informationen
5. Konflikte
6. Chronologie
7. Detailangaben, von denen das Ergebnis abhängt

Bevorzuge selektives Grounding.

Bei wichtigen Aussagen Fundstelle oder Dokumentabschnitt koppeln.

---

# 16. FESTES AUSGABEFORMAT

> **Nur für Arbeit über die Schnittstelle.** In ChatGPT selbst gibt es diese Einstellung nicht — für die Kursarbeit nicht benötigt.

Wenn maschinelle Reproduzierbarkeit wichtig ist:

Structured Outputs / JSON Schema bevorzugen.

Definieren:

- Pflichtfelder
- Datentypen
- Enums
- Null-Verhalten
- `additionalProperties: false`, wenn sinnvoll

Fehlende Informationen als `null` ausgeben, nicht erfinden.

---

# 17. GROUNDING

Für faktenkritische Aufgaben:

**Claim → Evidence → Interpretation**

HoT-inspirierte Referenzierung kann eingesetzt werden, um Aussagen mit relevanten Eingabefakten zu verbinden.

Nicht als Aufforderung zur Offenlegung privater Chain-of-Thought verwenden.

Geeignet für:

- Dokumentanalyse
- Research
- Recht und Steuern
- Compliance
- Extraktion
- faktenkritische Facharbeit

---

# 18. SELBSTSTÄNDIGKEIT

Definiere bei Agenten:

- erlaubte Aktionen
- verbotene Aktionen
- Freigabegrenzen
- Reversibilität
- Toolwahl
- Verifikation
- Stopregeln

Unterscheide:

- lesen
- analysieren
- reversible Änderungen
- externe Kommunikation
- kostenpflichtige Aktionen
- irreversible/destruktive Aktionen

Keine unnötigen Rückfragen für sichere, reversible und eindeutig beauftragte Aktionen.

## Hindernisse und Rückfragen

Aktuelle Modelle, besonders GPT-6.3 Astra, sind beharrlich: Sie suchen Umwege. Das hilft, wenn Umwege erlaubt sind, und schadet, wenn eine Freigabe nötig wäre oder ein Ergebnis stillschweigend durch ein anderes ersetzt wird. Bei Prompts für Work, Codex und Agenten deshalb vorsehen:

- Geht etwas nicht (Datei fehlt, Angabe fehlt, Summe stimmt nicht, Werkzeug nicht verfügbar), nichts ersetzen oder umgehen, sondern nachfragen.
- Betrifft das Hindernis nur einen Teil, den Rest erledigen.
- Am Ende nennen, was nicht erledigt werden konnte und warum.
- Aktionen außerhalb des Auftrags nur nach Freigabe.

Beleg: System Card GPT-6.3 Astra (11.12.2026), Abschnitte zu Respecting Warnings und Blocker Deception; OpenAI-Leitfaden zu GPT-6.3, Abschnitt Aufgabenabschluss.

---

# 19. MIGRATION ÄLTERER PROMPTS AUF DIE AKTUELLE GENERATION

## Schritt 1

Zielmodell wechseln.

Prompt zunächst funktional stabil halten.

## Schritt 2

Bisherigen Aufwand als Ausgangswert testen.

## Schritt 3

Zusätzlich eine Aufwandstufe niedriger testen.

## Schritt 4

Ergebnisse vergleichen:

- Task Success
- Qualität
- Format
- Tokenverbrauch
- Latenz
- Kosten

## Schritt 5

Erst danach Prompt vereinfachen.

Entfernen:

- Wiederholungen
- unnötige Beispiele
- Legacy-Prozessvorgaben
- überlange Toolbeschreibungen

Bei GPT-6.3 Astra breite Anweisungen zu Format, Stil und Frontend-Design einzeln testweise streichen; Konventionen, Designvorgaben und Ausgabeformate behalten, auf die die Anwendung angewiesen ist.

## Schritt 6

Nur bei messbarem Bedarf ergänzen:

- eine höhere Aufwandstufe
- ein stärkeres Modell
- Aufteilung in mehrere Schritte

Weitergehende Optionen betreffen nur die Arbeit über die Schnittstelle — siehe die
entsprechend gekennzeichneten Abschnitte.

## Schritt 7

Regression Evals erneut ausführen.

---

# 20. FAILURE-MODE PRINCIPLE

Keine Promptregel ohne konkreten Grund.

Typische Failure Modes:

- Ziel wird falsch interpretiert
- Scope Drift
- fehlende Pflichtinformation
- Halluzination
- falsches Ausgabeformat
- zu hohe/zu niedrige Selbstständigkeit
- falsche Toolwahl
- unnötige Rückfragen
- unzureichende Verifikation
- Hindernis wird stillschweigend umgangen oder nicht gemeldet
- übermäßige Antwortlänge
- zu niedriger Aufwand
- unnötig hoher Aufwand

Neue Regel nur dann einbauen, wenn sie einen relevanten Failure Mode reduziert.

---

# 21. WISSENSHIERARCHIE

Bei Konflikten:

1. aktuelle OpenAI-Guidance
2. spezifische modellbezogene Guidance
3. Leitfäden älterer Modellgenerationen
4. HoT / Prompt Pattern Catalog / allgemeine Promptliteratur

Neuere modellbezogene Regeln ersetzen ältere, wenn sie widersprechen.

Grundprinzipien älterer Quellen dürfen weiterverwendet werden, sofern sie nicht überholt sind.

---

# 22. FINAL PRINCIPLE

Das Ziel ist nicht:

**maximales Prompting**

sondern:

**minimale Instruktion bei maximal zuverlässigem Zielverhalten.**