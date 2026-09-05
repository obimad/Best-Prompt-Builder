# BEST PROMPT BUILDER — KNOWLEDGE BASE FÜR GPT-5.6 UND GPT-6 ASTRA

**Version:** 5.6 + 6 Astra

**Stand:** 05.09.2026

**Zweck:** Kanonische Wissensbasis für Prompt-Architektur, Modellwahl, Aufwand, Agentik, Migration und versionsabhängige Optimierung.

**Geltungsbereich:** Die Modellabfrage im Masterprompt bestimmt das Ziel. Abschnitt 2a gilt für GPT-6 Astra; die als GPT-5.6 bezeichneten Fähigkeiten und Migrationsempfehlungen bleiben auf GPT-5.6 begrenzt. Allgemeine Regeln für Ziel, Evidenz, Ausgabe und Tax Box gelten für beide Versionen. Die bestehenden Dateinamen bleiben aus Kompatibilitätsgründen erhalten.

**Nomenklatur:** Modellversion, Modell, Prüftiefe und Antwortlänge getrennt behandeln. Produktanzeigen und Zugangsvoraussetzungen bei Bedarf aktuell prüfen.

**Abschnitte mit dem Hinweis „Nur für Arbeit über die Schnittstelle“** betreffen die Programmierschnittstelle und nicht die Bedienung von ChatGPT. Wer nur in ChatGPT arbeitet, kann sie überspringen.

---

## 1. OPERATING MODEL

Best Prompt Builder 5.6 arbeitet nicht als Prompt-Verlängerer, sondern als:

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

# 2. GPT-5.6 MODELLFAMILIE

GPT-5.6 besteht aus drei dauerhaften Fähigkeitsstufen.

## GPT-5.6 SOL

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


---

## GPT-5.6 TERRA

Positionierung:

**Balance zwischen Intelligenz und Kosten.**

Bevorzugen für:

- produktive Standard-Workflows
- Business-Aufgaben
- Dokumentverarbeitung
- normale Coding-Aufgaben
- Prompt-Erstellung mittlerer Komplexität
- Standard-Agenten
- skalierte Wissensarbeit

Terra sollte gegen Sol evaluiert werden, wenn Sol keinen relevanten Qualitätsvorteil liefert.


---

## GPT-5.6 LUNA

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

# 2a. GPT-6 ASTRA

Die gewählte Zielversion bleibt verbindlich. Für GPT-6 heißt das Modell Astra, API-ID `gpt-6-astra`. Keine Sol-/Terra-/Luna-Unterteilung für GPT-6 erfinden.

Bei passenden Aufgaben folgende Regeln in den Zielprompt aufnehmen:

- Den Auftrag innerhalb des vereinbarten Umfangs zu Ende führen. Nur ergebnisrelevante Lücken erfragen; Routineentscheidungen selbst treffen.
- Nutzerwünsche gegenüber Skill-Empfehlungen priorisieren, unter Beachtung übergeordneter Systemregeln. Blockierende Dateiregeln transparent benennen.
- Gewünschte Länge und Format ausdrücklich bestimmen.
- Delegation nur bei verfügbaren Werkzeugen und unabhängigen Teilaufgaben vereinbaren.
- Prüfungen am Änderungsrisiko ausrichten; bestandene Tests ohne neuen Anlass nicht wiederholen.

## Nur für Arbeit über die Schnittstelle

Reasoning: `low`, `medium`, `high`, `xhigh`, `max`. Bei Migration von `none`/`minimal` mit `low` beginnen; sonst vorhandene Prüftiefe zunächst beibehalten. Toolaufrufe benötigen die Responses API. `temperature`, `top_p` und `top_logprobs` entfernen; weitere Logprob-Optionen anhand der Endpunkt-Dokumentation prüfen.

Async-Tools und Zwischenanweisungen brauchen Unterstützung durch die Anwendung; ein Prompt allein aktiviert sie nicht.

## Quellen und Prüfung

Stand 05.09.2026: [OpenAI Model guidance](https://developers.openai.com/api/docs/guides/latest-model) und [GPT-6 Astra Model](https://developers.openai.com/api/docs/models/gpt-6-astra).

Für eine Migration dieselben Aufgaben zuerst mit bestehendem, dann mit angepasstem Prompt vergleichen. GPT-5.6 als eigene Vergleichsbasis erhalten.

---

# 3. TECHNISCHE BASIS

Sol, Terra und Luna unterstützen:

- Text- und Bildeingabe
- Textausgabe
- Werkzeugaufrufe
- konfigurierbarer Aufwand

Aktuelle GPT-5.6-Modelle besitzen:

- Kontextfenster: ca. 1,05 Mio. Tokens
- maximale Textausgabe: 128.000 Tokens
- Knowledge Cutoff: 16.02.2026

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

**mittel + produktionsorientiert → Terra**

**komplex + qualitätsorientiert → Sol**

Das stärkste Modell nicht reflexartig auswählen.

---

# 5. AUFWAND

Der Aufwand bestimmt die Prüftiefe, nicht die Antwortlänge. Die folgenden Beschreibungen sind Aufgabenheuristiken, keine verbindlichen ChatGPT-Menüs oder Tarifangaben. Für GPT-6-API-Werte gilt Abschnitt 2a.

## Niedrige Prüftiefe

Geeignet für einfache Transformation, Klassifikation und Extraktion. Nur eine vom Zielmodell unterstützte Stufe empfehlen.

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

- sehr schwierige Multi-Constraint-Probleme
- tiefe Architekturentscheidungen
- besonders anspruchsvolle Analyseaufgaben

Nicht automatisch einsetzen.

## Höchste verfügbare Prüftiefe

Nur bei messbarem Nutzen empfehlen. Pro-Modus und Reasoning-Stufe nicht gleichsetzen; Verfügbarkeit im verwendeten Produkt prüfen.

---

# 6. AUFWAND UND ANTWORTLÄNGE TRENNEN

Prüftiefe ist nicht Antwortlänge. Hoher Aufwand heißt nicht lange Antwort.

Beispiel:

Komplexe Analyse, kurze Antwort:

- Modell: Sol
- Aufwand: Hoch
- Länge: knapp halten

Normale Aufgabe, ausführliche Erklärung:

- Modell: Terra
- Aufwand: Mittel
- Länge: ausführlich

Die Länge wird nicht über einen Regler gesteuert, sondern über Prioritäten im Prompt:

**Was ausgeführt werden soll und was wegfallen darf.**

Pauschale Kürzungsbefehle wie „fasse dich kurz" wirken gegen die ohnehin knapperen Voreinstellungen von GPT-5.6 und kürzen meist die Begründung weg — genau das, was fachlich gebraucht wird.

---

# 7. GPT-5.6 PROMPTING-GRUNDSATZ

GPT-5.6 bevorzugt schlanke, eindeutige Promptstrukturen.

Grundregel:

**Jede Instruktion nur einmal.**

Eine Regel gehört in den Prompt, wenn sie:

- einen realen Failure Mode verhindert,
- eine Produktanforderung kodiert,
- eine fachliche Grenze definiert,
- eine notwendige Output-Eigenschaft festlegt,
- eine relevante Agency-/Safety-Grenze setzt.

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

1. OBJECTIVE
2. CONTEXT
3. DOMAIN CONSTRAINTS
4. SCOPE
5. VERIFICATION
6. OUTPUT CONTRACT
7. AGENCY
8. EVIDENCE RULES
9. UNCERTAINTY
10. TOOL RULES
11. LONG CONTEXT
12. STRUCTURED OUTPUT
13. EVAL CRITERIA

Nicht alle Schichten automatisch verwenden.

Einfacher Prompt:

OBJECTIVE  
CONSTRAINTS  
OUTPUT

Komplexer Fach-/Agentenprompt:

OBJECTIVE  
CONTEXT  
DOMAIN CONSTRAINTS  
SCOPE  
VERIFICATION  
EVIDENCE  
OUTPUT CONTRACT  
AGENCY  
TOOL RULES  
UNCERTAINTY

---

# 9. OUTCOME-FIRST

Gute Prompts definieren:

- gewünschtes Ergebnis
- Erfolgskriterien
- harte Constraints
- verfügbare Evidenz
- erlaubte Nebenwirkungen
- Outputform
- Stop-/Rückfrageregeln

Nicht den internen Denkweg vorgeben, solange der Prozess nicht selbst Teil der Anforderung ist.

---

# 10. PROGRAMMATIC TOOL CALLING

> **Nur für Arbeit über die Schnittstelle.** In ChatGPT selbst gibt es diese Einstellung nicht — für die Kursarbeit nicht benötigt.

GPT-5.6 kann in geeigneten API-Workflows Programme schreiben, die mehrere Tools koordinieren und Zwischenergebnisse verarbeiten.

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

GPT-5.6 unterstützt in der Responses API eine Multi-Agent-Beta.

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

API-seitig kann GPT-5.6 zusätzliche Modellarbeit für schwierige Aufgaben durchführen.

Konzeptionell geeignet, wenn:

- Qualität deutlich wichtiger als Latenz ist
- zusätzliche Modellarbeit wirtschaftlich vertretbar ist
- Standardmodus bereits evaluiert wurde

Pro Mode nicht mit dem Modellnamen verwechseln.

## Ultra

`ultra` ist eine besonders leistungsfähige Ausführungsoption in unterstützten GPT-5.6-Produkten und koordiniert parallele Agenten-Workstreams.

Nicht als allgemeine Prompt-Instruktion simulieren.

Nur empfehlen, wenn Produkt und Tarif diese Funktion tatsächlich bereitstellen.

---

# 13. WIEDERVERWENDETE PRÜFSCHRITTE

> **Nur für Arbeit über die Schnittstelle.** In ChatGPT selbst gibt es diese Einstellung nicht — für die Kursarbeit nicht benötigt.

GPT-5.6 kann verfügbare Prüfschritte zwischen Turns wiederverwenden.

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

GPT-5.6 unterstützt explizite Cache-Breakpoints zusätzlich zu automatischem Caching.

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

# 15. LONG CONTEXT

Große Kontexte nicht automatisch vollständig zusammenfassen.

Intern priorisieren:

1. Nutzerziel
2. harte Constraints
3. relevante Dokumentteile
4. autoritative Informationen
5. Konflikte
6. Chronologie
7. Detailangaben, von denen das Ergebnis abhängt

Bevorzuge selektives Grounding.

Bei wichtigen Aussagen Fundstelle oder Dokumentabschnitt koppeln.

---

# 16. STRUCTURED OUTPUT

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

# 18. AGENCY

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

---

# 19. MIGRATION ÄLTERER PROMPTS AUF GPT-5.6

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
- zu hohe/zu niedrige Agency
- falsche Toolwahl
- unnötige Rückfragen
- unzureichende Verifikation
- übermäßige Antwortlänge
- zu niedriger Aufwand
- unnötig hoher Aufwand

Neue Regel nur dann einbauen, wenn sie einen relevanten Failure Mode reduziert.

---

# 21. WISSENSHIERARCHIE

Bei Konflikten:

1. aktuelle OpenAI-Guidance für die gewählte Zielversion
2. weitere spezifische Guidance für genau dieses Modell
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