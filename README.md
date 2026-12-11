# Best Prompt Builder

Ein Assistent, dessen einzige Aufgabe es ist, **Ihre Prompts zu bauen und zu verbessern**. Sie
beschreiben, was Sie erreichen wollen; er liefert den fertigen Prompt, sagt welches Modell und
welcher Aufwand dazu passen und findet die Stellen, an denen ein bestehender Prompt sich selbst im
Weg steht.

Hier liegen die Bauteile, mit denen Sie ihn sich in Ihrem eigenen ChatGPT-Arbeitsbereich anlegen:
ein Masterprompt und drei Wissensdateien. **Stand 11.12.2026**, ausgerichtet auf die GPT-6-Familie
(Sol, Terra, Astra, Luna).

**➜ [Anleitung und alle Dateien im Browser öffnen](https://obimad.github.io/Best-Prompt-Builder/)**

Bonusmaterial aus dem Online-Seminar
[„ChatGPT im Rechnungswesen"](https://www.dashoefer.de/online-seminar/chatgpt-im-rechnungswesen).

---

## Was der Assistent tut

| | |
|---|---|
| **Prompts bauen** | Aus einer Aufgabenbeschreibung wird ein vollständiger Prompt — nur mit den Bausteinen, die diese Aufgabe wirklich braucht. |
| **Prompts reparieren** | Sie geben einen Prompt hinein, der nicht liefert. Er benennt die Ursache, die betroffene Stelle und die kleinste Korrektur. |
| **Modell und Aufwand empfehlen** | Sol, Terra, Astra oder Luna — und welche Aufwandstufe. Nicht automatisch das stärkste Modell. |
| **Steuerliches sauber halten** | Bei steuerlichen Prompts schaltet er den Fachstandard zu: Rechtsstand, Normenhierarchie, keine erfundenen Fundstellen. |

Der Leitsatz dahinter steht in der Wissensbasis: nicht maximales Prompting, sondern **minimale
Instruktion bei maximal zuverlässigem Zielverhalten**. Ein längerer Prompt ist nicht automatisch ein
besserer.

## Die Dateien

| Datei | Wohin |
|---|---|
| [`Masterprompt.md`](Bonus-Prompt-Baumeister/Masterprompt.md) | Als **Projektanweisung** (beim Agenten: Anweisungen). Nichts davon muss ausgefüllt werden. |
| [`Best Prompt Builder Knowledge.md`](Bonus-Prompt-Baumeister/Best%20Prompt%20Builder%20Knowledge.md) | Als **Quelle** hinzufügen. Modellfamilie, Prompt-Architektur, Aufwand, Agentik, Migration. |
| [`Tax Box Prompting.md`](Bonus-Prompt-Baumeister/Tax%20Box%20Prompting.md) | Als **Quelle** hinzufügen. Fachstandard für steuerliche Prompts. |
| [`Best Prompt Builder Evals.md`](Bonus-Prompt-Baumeister/Best%20Prompt%20Builder%20Evals.md) | Als **Quelle** hinzufügen. Testsets, Scorecard, Regressionstests. |

Die Dateinamen tragen keine Versionsnummer und bleiben, wie sie sind — der Masterprompt spricht die
Wissensdateien darunter an. **Wer sie umbenennt, entkoppelt sie.** Den Stand der Fassung nennt der Kopf
jeder Datei. Wer ältere Dateien (Fassung 5.6 oder 6.0) verwendet, ersetzt sie durch diese.

## Einrichten

Zwei Wege, ausführlich beschrieben in der
[Anleitungsseite](https://obimad.github.io/Best-Prompt-Builder/). Einen eigenen GPT anzulegen ist keine
Option mehr: Custom GPTs laufen am 11.12.2026 aus (Enterprise mit genehmigtem Aufschub und FedRAMP:
28.02.2027).

- **Als Projekt** — der empfohlene Weg. Masterprompt als Projektanweisung, die drei Dateien als Quellen,
  Erinnerung auf „Nur Projekt-Erinnerung“. Geht in jedem Zugang mit Projekten, ist aber nicht teilbar.
- **Als Agent** (Business, Enterprise, Edu) — funktional kein Gewinn: Der Assistent holt nichts und löst
  nichts aus. Sinnvoll nur, wenn Sie ihn im Arbeitsbereich teilen wollen, oder wenn Sie ohnehin
  Fachagenten betreiben und den steuerlichen Fachstandard als wiederverwendbaren Skill pflegen wollen.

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

Modellnamen, Aufwandstufen und Zugangsvoraussetzungen sind Stand Dezember 2026 und ändern sich. Vor
dem Einsatz erneut prüfen.

## Lizenz

[Creative Commons Attribution 4.0 International](LICENSE) (CC BY 4.0). Weitergabe und Bearbeitung
sind erlaubt, auch kommerziell, solange die Herkunft genannt wird: Best Prompt Builder,
Bonusmaterial aus dem Seminar „ChatGPT im Rechnungswesen".
