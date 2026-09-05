# Best Prompt Builder für GPT-5.6 und GPT-6 Astra

Ein Assistent, dessen einzige Aufgabe es ist, **Ihre Prompts zu bauen und zu verbessern**. Sie
beschreiben, was Sie erreichen wollen; er liefert den fertigen Prompt, sagt welches Modell und
welcher Aufwand dazu passen und findet die Stellen, an denen ein bestehender Prompt sich selbst im
Weg steht.

**Neu: GPT-5.6 oder GPT-6 Astra wählen.** Zu Beginn fragt der Assistent, für welche
Version er den Prompt erstellen oder optimieren soll. Ist die Version bereits genannt,
übernimmt er sie. Die Wahl gilt im Gespräch bis zu einem ausdrücklichen Wechsel und steuert
Modellberatung und Prompt-Regeln. Das Modell in ChatGPT wählen Sie selbst.

Hier liegen die Bauteile, mit denen Sie ihn sich in Ihrem eigenen ChatGPT-Arbeitsbereich anlegen:
ein Masterprompt und drei Wissensdateien.

**➜ [Anleitung und alle Dateien im Browser öffnen](https://obimad.github.io/Best-Prompt-Builder/)**

Bonusmaterial aus dem Online-Seminar
[„ChatGPT im Rechnungswesen"](https://www.dashoefer.de/online-seminar/chatgpt-im-rechnungswesen).

---

## Was der Assistent tut

| | |
|---|---|
| **Prompts bauen** | Aus einer Aufgabenbeschreibung wird ein vollständiger Prompt — nur mit den Bausteinen, die diese Aufgabe wirklich braucht. |
| **Prompts reparieren** | Sie geben einen Prompt hinein, der nicht liefert. Er benennt die Ursache, die betroffene Stelle und die kleinste Korrektur. |
| **Modell und Aufwand empfehlen** | Je nach gewählter Version: Sol, Terra oder Luna (GPT-5.6) bzw. Astra (GPT-6) — mit passender Prüftiefe. Nicht automatisch das stärkste Modell. |
| **Steuerliches sauber halten** | Bei steuerlichen Prompts schaltet er den Fachstandard zu: Rechtsstand, Normenhierarchie, keine erfundenen Fundstellen. |

Der Leitsatz dahinter steht in der Wissensbasis: nicht maximales Prompting, sondern **minimale
Instruktion bei maximal zuverlässigem Zielverhalten**. Ein längerer Prompt ist nicht automatisch ein
besserer.

## Die Dateien

| Datei | Wohin |
|---|---|
| [`Masterprompt.md`](Bonus-Prompt-Baumeister/Masterprompt.md) | In das Feld **Anweisungen**. Nichts davon muss ausgefüllt werden. |
| [`Best Prompt Builder 5.6 Knowledge.md`](Bonus-Prompt-Baumeister/Best%20Prompt%20Builder%205.6%20Knowledge.md) | Unter **Wissen** hochladen. Beide Modellversionen, Prompt-Architektur, Aufwand, Agentik, Migration. |
| [`Tax Box Prompting 5.6.md`](Bonus-Prompt-Baumeister/Tax%20Box%20Prompting%205.6.md) | Unter **Wissen** hochladen. Fachstandard für steuerliche Prompts. |
| [`Best Prompt Builder 5.6 Evals.md`](Bonus-Prompt-Baumeister/Best%20Prompt%20Builder%205.6%20Evals.md) | Unter **Wissen** hochladen. Testsets, Scorecard, Regressionstests. |

Die Dateinamen bleiben, wie sie sind — der Masterprompt spricht die Wissensdateien darunter an. **Wer
sie umbenennt, entkoppelt sie.**

## Einrichten

Drei Wege, ausführlich beschrieben in der
[Anleitungsseite](https://obimad.github.io/Best-Prompt-Builder/):

- **Als Custom GPT** — die passende Form. Rund zwanzig Minuten. Setzt Business, Enterprise oder Edu
  voraus und dort die Berechtigung, eigene GPTs anzulegen.
- **Als Projekt** — der Ersatzweg ohne diese Berechtigung. Masterprompt als Projektanweisung, die drei
  Dateien als Wissensdateien. Kommt erstaunlich nah heran, ist aber nicht teilbar.
- **Als Agent** — funktional kein Gewinn: Der Assistent holt nichts und löst nichts aus. Sinnvoll nur,
  wenn im Arbeitsbereich GPTs gesperrt und Agenten freigegeben sind, oder wenn Sie ohnehin Fachagenten
  betreiben und den steuerlichen Fachstandard als wiederverwendbaren Skill pflegen wollen.

Zuerst die Versionsabfrage testen: ohne Versionsangabe starten, „5.6“ bzw. „6“ antworten,
einen Folgeauftrag stellen und anschließend die Version wechseln. Die Auswahl muss erhalten
bleiben und die Modellberatung dazu passen. Die drei weiteren Proben mit bereits gewählter
Version durchführen.

Vor der Freigabe drei Proben — die zweite ist die aussagekräftigste: Geben Sie einen aufgeblähten
Prompt hinein, in dem eine Regel dreimal steht. Bestanden ist sie, wenn die Dopplung benannt und
entfernt wird, statt dass noch etwas dazukommt.

## Die HTML-Seite selbst bauen

[`Best-Prompt-Builder.html`](Best-Prompt-Builder.html) ist erzeugt, nicht von Hand geschrieben. Sie
bettet die vier Dateien aus `Bonus-Prompt-Baumeister/` samt Kopier-, Download- und ZIP-Knöpfen ein.
Wer am Text etwas ändert, ändert die `.md`-Datei und baut neu:

```bash
python build-bpb-html.py
```

Das schreibt `Best-Prompt-Builder.html` und die inhaltsgleiche `index.html` für GitHub Pages. Es
braucht nur Python 3, keine Pakete.

Die Seite kommt ohne externe Ressourcen aus: keine CDN-Skripte, keine Web-Fonts, keine Bilder, keine
Zählpixel. Sie läuft per Doppelklick von der Festplatte, lädt beim Öffnen nichts nach und darf
weitergegeben werden. Die beiden Links zum Seminar öffnen sich erst auf Klick.

## Der Vorbehalt

Der Assistent verbessert die Anweisung, nicht das Ergebnis. Was am Ende herauskommt, ist ein Entwurf
und wird fachlich geprüft — daran ändert kein Prompt-Baumeister etwas.

Die Tax-Box-Datei nimmt durchweg die Sicht des Unternehmens ein: eigene Position begründen, Risiko
benennen, auskunftsfähig sein — keine Rolle als Prüfinstanz, keine vorweggenommene Beurteilung durch
Dritte. Und die Unterscheidung, an der im Alltag am meisten hängt: **eine Auffälligkeit ist kein
Fehler.** Anomalie, Risikoindikator, Klärungsbedarf und belastbares Ergebnis sind vier verschiedene
Dinge.

Modellnamen, Aufwandstufen und Zugangsvoraussetzungen sind zeitabhängig; die GPT-6-Ergänzung hat Stand 5. September 2026 und folgt der
[offiziellen OpenAI-Modellbeschreibung](https://developers.openai.com/api/docs/guides/latest-model).
Vor dem Einsatz erneut prüfen.

## Lizenz

[Creative Commons Attribution 4.0 International](LICENSE) (CC BY 4.0). Weitergabe und Bearbeitung
sind erlaubt, auch kommerziell, solange die Herkunft genannt wird: Best Prompt Builder 5.6,
Bonusmaterial aus dem Seminar „ChatGPT im Rechnungswesen".
