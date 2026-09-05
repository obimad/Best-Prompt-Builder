# -*- coding: utf-8 -*-
"""
Baut die verteilbare Einzeldatei 'Best-Prompt-Builder.html' aus den Quelldateien
in 'Bonus-Prompt-Baumeister/'.

Der Inhalt der vier Bausteine steht NUR in den .md-Dateien. Diese Seite bettet sie
ein — wer etwas am Masterprompt oder an einer Wissensdatei aendert, aendert die
.md-Datei und baut die Seite neu:

    python build-bpb-html.py

Keine externen Ressourcen: keine CDN-Skripte, keine Web-Fonts, keine Zaehlpixel.
Die Datei laeuft per Doppelklick von der Festplatte und darf weitergegeben werden.
"""

import html
import os
import sys

BASIS = os.path.dirname(os.path.abspath(__file__))
QUELLE = os.path.join(BASIS, "Bonus-Prompt-Baumeister")
ZIEL = os.path.join(BASIS, "Best-Prompt-Builder.html")
# Zweite, inhaltsgleiche Ausgabe fuer GitHub Pages. Beide werden im selben Lauf
# geschrieben, damit sie nicht auseinanderlaufen koennen.
ZIEL_PAGES = os.path.join(BASIS, "index.html")

# name -> (Anzeigelabel, Kurzbeschreibung fuer die Klappkarte)
WISSEN = [
    (
        "Best Prompt Builder 5.6 Knowledge.md",
        "Knowledge",
        "Die Wissensbasis. Modellfamilie, Prompt-Architektur, Aufwand, Agentik, "
        "Migration &mdash; das Nachschlagewerk, aus dem der Assistent seine Regeln zieht.",
    ),
    (
        "Tax Box Prompting 5.6.md",
        "Tax Box",
        "Der Fachstandard f&uuml;r steuerliche Prompts: Rechtsstand, Normenhierarchie, "
        "Tatbestandsmerkmale, Fundstellendisziplin.",
    ),
    (
        "Best Prompt Builder 5.6 Evals.md",
        "Evals",
        "Die Qualit&auml;tssicherung. Testset-Minimum, Scorecard, Regressionstests &mdash; "
        "damit eine Prompt&auml;nderung nicht nach Gef&uuml;hl bewertet wird.",
    ),
]

GESPRAECHSSTARTER = """Bau mir einen Prompt für diese Aufgabe: [AUFGABE]
Dieser Prompt liefert nicht, was ich will — woran liegt es?
Welches Modell und welchen Aufwand brauche ich dafür?
Kürze diesen Prompt, ohne dass er schlechter wird"""

SKILL_GERUEST = """---
name: tax-box
description: >
  Wann nutzen: Bei jeder Aufgabe mit deutschem Steuerrecht, GoBD,
  Verfahrensdokumentation, Tax Compliance oder steuerlicher Datenanalyse.
  Was dieser Skill liefert: Den Fachstandard — Rechtsstand, Evidenzhierarchie,
  Tatbestandsmerkmale einzeln, Fundstellendisziplin, Unsicherheitsmarker.
---"""


def lies(name):
    pfad = os.path.join(QUELLE, name)
    with open(pfad, encoding="utf-8-sig") as f:
        return f.read().replace("\r\n", "\n").strip()


def pre(text):
    """HTML-sicherer <pre>-Inhalt. Kein Whitespace vor dem ersten Zeichen."""
    return html.escape(text, quote=False)


def zeilen_kb(text):
    return len(text.split("\n")), max(1, round(len(text.encode("utf-8")) / 1024))


def code_block(dateiname, label, text, im_zip=True, endung=".md"):
    z, kb = zeilen_kb(text)
    attr = ' data-file="%s"' % html.escape(dateiname) if im_zip else ""
    return (
        '<div class="code-container"%s data-name="%s">'
        '<div class="code-actions">'
        '<button class="btn-mini" data-act="copy" type="button">Kopieren</button>'
        '<button class="btn-mini" data-act="dl" type="button">&darr; %s</button>'
        "</div>"
        '<div class="code-label">%s <span class="mono dim">%s &middot; %d Zeilen &middot; %d&nbsp;KB</span></div>'
        "<pre>%s</pre></div>"
        % (attr, html.escape(dateiname), endung, label,
           html.escape(dateiname), z, kb, pre(text))
    )


def baue():
    if not os.path.isdir(QUELLE):
        sys.exit("Quellordner fehlt: %s" % QUELLE)

    master = lies("Masterprompt.md")
    liesmich = lies("LIESMICH.txt")
    wissen = [(n, lab, txt, lies(n)) for n, lab, txt in WISSEN]

    # --- Bausteine der Seite ---------------------------------------------
    master_block = code_block("Masterprompt.md", "Anweisungen &middot; Best Prompt Builder für GPT-5.6 und GPT-6 Astra", master)

    wissen_blocks = []
    for name, label, beschreibung, inhalt in wissen:
        z, kb = zeilen_kb(inhalt)
        wissen_blocks.append(
            '<details class="pk">'
            "<summary><strong>%s</strong> &mdash; %s "
            '<span class="mono dim">(%s, %d Zeilen, %d&nbsp;KB)</span></summary>'
            "%s</details>"
            % (label, beschreibung, html.escape(name), z, kb,
               code_block(name, "Wissensdatei &middot; " + html.escape(name), inhalt))
        )

    starter_block = code_block(
        "Gespraechsstarter.txt", "Gespr&auml;chsstarter &middot; Vorschlag",
        GESPRAECHSSTARTER, im_zip=False, endung=".txt")
    liesmich_block = code_block("LIESMICH.txt", "LIESMICH &middot; f&uuml;r die Weitergabe",
                                liesmich, endung=".txt")

    seite = VORLAGE
    seite = seite.replace("{{MASTER}}", master_block)
    seite = seite.replace("{{WISSEN}}", "\n            ".join(wissen_blocks))
    seite = seite.replace("{{STARTER}}", starter_block)
    seite = seite.replace("{{LIESMICH}}", liesmich_block)
    seite = seite.replace("{{SKILLKOPF}}", pre(SKILL_GERUEST))
    seite = seite.replace("{{SKILLKOPF_JS}}", SKILL_GERUEST.replace("\\", "\\\\")
                          .replace("`", "\\`").replace("${", "\\${"))

    for pfad in (ZIEL, ZIEL_PAGES):
        with open(pfad, "w", encoding="utf-8", newline="\n") as f:
            f.write(seite)

    kb = round(os.path.getsize(ZIEL) / 1024)
    print("geschrieben: %s (%d KB)" % (ZIEL, kb))
    print("geschrieben: %s (inhaltsgleich, fuer GitHub Pages)" % ZIEL_PAGES)
    for name, label, _b, inhalt in wissen:
        print("  eingebettet: %-40s %5d Zeichen" % (name, len(inhalt)))
    print("  eingebettet: %-40s %5d Zeichen" % ("Masterprompt.md", len(master)))
    print("  eingebettet: %-40s %5d Zeichen" % ("LIESMICH.txt", len(liesmich)))


# =========================================================================
# Vorlage. Platzhalter in doppelten geschweiften Klammern werden ersetzt.
# =========================================================================
VORLAGE = r"""<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Best Prompt Builder für GPT-5.6 und GPT-6 Astra &middot; Bauteile zum Selberbauen</title>
<meta name="description" content="Bonusmaterial aus dem Online-Seminar &bdquo;ChatGPT im Rechnungswesen&ldquo;: Prompt-Assistent fuer GPT-5.6 und GPT-6 Astra mit Versionsabfrage, Masterprompt und Wissensdateien fuer ChatGPT. Eine Datei, offline, zum Weitergeben.">
<script>(function(){try{var t=localStorage.getItem('bpb-theme');document.documentElement.setAttribute('data-theme',t==='light'?'light':'dark');}catch(e){document.documentElement.setAttribute('data-theme','dark');}})();</script>
<style>
:root{
  --serif:Georgia,'Times New Roman',serif;
  --sans:'Segoe UI',system-ui,-apple-system,'Helvetica Neue',Arial,sans-serif;
  --mono:'Cascadia Mono',Consolas,'JetBrains Mono',ui-monospace,monospace;
}
:root,[data-theme="dark"]{
  --page-bg:#08081a;
  --bg-grad:radial-gradient(900px 640px at 86% -10%,rgba(124,58,237,.20),transparent 60%),
            radial-gradient(1040px 760px at 12% 114%,rgba(56,72,235,.20),transparent 60%),
            linear-gradient(180deg,#0c0c22,#08081a);
  --bg-card:#181a31; --bg-code:#0d0e20; --accent:#6172ff; --accent-soft:rgba(97,114,255,.12);
  --border:rgba(255,255,255,.10); --border-dark:rgba(255,255,255,.16);
  --text-main:#ecedf6; --text-strong:#fff; --text-muted:#a6a7be; --faint:#7a7b95;
  --on-accent:#0a0b22; --hover-bg:rgba(255,255,255,.05); --code-ink:#d8d8e4;
  --th-bg:rgba(255,255,255,.05); --th-ink:#fff; --shadow:rgba(0,0,0,.45);
  --emerald:#5fc9a0; --emerald-soft:rgba(95,201,160,.12); --on-emerald:#04140d;
  --amber:#e9b873; --amber-soft:rgba(233,184,115,.12);
  --rose:#f0997b; --rose-soft:rgba(240,120,90,.13);
}
[data-theme="light"]{
  --page-bg:#eef0fa;
  --bg-grad:radial-gradient(900px 640px at 86% -10%,rgba(124,58,237,.10),transparent 60%),
            radial-gradient(1040px 760px at 12% 114%,rgba(56,72,235,.10),transparent 60%),
            linear-gradient(180deg,#fff,#eef0fa);
  --bg-card:#fff; --bg-code:#f7f8fd; --accent:#4b54d6; --accent-soft:rgba(75,84,214,.10);
  --border:rgba(20,22,50,.13); --border-dark:rgba(20,22,50,.22);
  --text-main:#23263f; --text-strong:#16182f; --text-muted:#4a4d68; --faint:#6a6d88;
  --on-accent:#fff; --hover-bg:rgba(20,22,50,.05); --code-ink:#23263f;
  --th-bg:rgba(20,22,50,.06); --th-ink:#16182f; --shadow:rgba(20,22,50,.12);
  --emerald:#1e7d5b; --emerald-soft:rgba(30,125,91,.10); --on-emerald:#fff;
  --amber:#9a6a1f; --amber-soft:rgba(154,106,31,.10);
  --rose:#b23c20; --rose-soft:rgba(178,60,32,.09);
}
*{box-sizing:border-box;margin:0;padding:0;font-family:var(--sans);-webkit-font-smoothing:antialiased}
body{background-color:var(--page-bg);background-image:var(--bg-grad);background-attachment:fixed;
     color:var(--text-main);min-height:100vh;line-height:1.65;padding:0 1.5rem 5rem}
.wrap{max-width:900px;margin:0 auto}

/* Kopf */
header.top{padding:3.6rem 0 2.5rem;border-bottom:1px solid var(--border);margin-bottom:2.5rem;position:relative}
.eyebrow{font-family:var(--mono);font-size:.72rem;letter-spacing:.14em;text-transform:uppercase;
         color:var(--accent);margin-bottom:1rem;display:block}

/* Herkunft / Kurs */
.kursbar{display:flex;flex-wrap:wrap;align-items:baseline;gap:.35rem .9rem;
         background:var(--accent-soft);border:1px solid var(--border-dark);border-left:3px solid var(--accent);
         border-radius:0 10px 10px 0;padding:.8rem 1.1rem;margin-bottom:1.8rem}
.kursbar .k-label{font-family:var(--mono);font-size:.68rem;letter-spacing:.14em;text-transform:uppercase;
                  color:var(--faint);flex:0 0 auto}
.kursbar .k-titel{font-family:var(--serif);font-size:1.05rem;color:var(--text-strong);font-weight:600}
.kursbar a.k-link{font-size:.84rem;font-family:var(--mono);word-break:break-all}
.kursbar .k-badge{margin-left:auto;font-size:.72rem;font-family:var(--mono);letter-spacing:.08em;
                  text-transform:uppercase;color:var(--accent);background:var(--bg-card);
                  border:1px solid var(--border-dark);border-radius:999px;padding:.2rem .7rem;white-space:nowrap}
.kurs-ende{background:var(--bg-card);border:1px solid var(--border-dark);border-radius:12px;
           padding:1.3rem 1.5rem;margin:2.5rem 0 0;text-align:center}
.kurs-ende h4{font-family:var(--serif);font-size:1.2rem;color:var(--text-strong);margin-bottom:.4rem;font-weight:600}
.kurs-ende p{font-size:.92rem;color:var(--text-muted);margin-bottom:.9rem}
.kurs-ende a.btn{border:none}
h1{font-family:var(--serif);font-size:clamp(2rem,5vw,3rem);line-height:1.15;color:var(--text-strong);
   font-weight:600;letter-spacing:-.02em;margin-bottom:1rem}
header.top p.lead{font-size:1.13rem;color:var(--text-muted);max-width:46rem}
#theme{position:absolute;top:.5rem;right:0;background:var(--bg-card);color:var(--text-muted);
       border:1px solid var(--border);border-radius:8px;padding:.45rem .8rem;font-size:.8rem;cursor:pointer}
#theme:hover{border-color:var(--accent);color:var(--text-strong)}

h2{font-family:var(--serif);font-size:1.6rem;color:var(--text-strong);font-weight:600;
   margin:3rem 0 .9rem;letter-spacing:-.01em;scroll-margin-top:1.5rem}
h2 .num{color:var(--accent);font-family:var(--mono);font-size:1rem;margin-right:.55rem;font-weight:500}
h3{font-size:1.02rem;color:var(--text-strong);font-weight:600;margin:1.8rem 0 .5rem}
p{margin-bottom:1rem;color:var(--text-main)}
p.dim{color:var(--text-muted)}
a{color:var(--accent);text-decoration:none;border-bottom:1px solid var(--accent-soft)}
a:hover{border-bottom-color:var(--accent)}
strong{color:var(--text-strong);font-weight:600}
em{font-style:italic;color:var(--text-main)}
.mono{font-family:var(--mono);font-size:.86em}
.dim{color:var(--faint);font-weight:400}
code{font-family:var(--mono);font-size:.87em;background:var(--accent-soft);color:var(--text-strong);
     padding:.1em .4em;border-radius:4px}

/* Inhaltsverzeichnis */
nav.toc{background:var(--bg-card);border:1px solid var(--border);border-radius:12px;padding:1.1rem 1.4rem;margin-bottom:1rem}
nav.toc ol{list-style:none;counter-reset:t;display:grid;grid-template-columns:repeat(auto-fit,minmax(215px,1fr));gap:.3rem .9rem}
nav.toc li{counter-increment:t;font-size:.9rem}
nav.toc li::before{content:counter(t) ".";color:var(--accent);font-family:var(--mono);font-size:.78rem;margin-right:.45rem}
nav.toc a{border:none;color:var(--text-muted)}
nav.toc a:hover{color:var(--accent)}

/* Karten */
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:1rem;margin:1.4rem 0}
.card{background:var(--bg-card);border:1px solid var(--border);border-radius:12px;padding:1.1rem 1.2rem}
.card h4{font-size:.98rem;color:var(--text-strong);margin-bottom:.4rem;font-weight:600}
.card p{font-size:.9rem;color:var(--text-muted);margin:0}

/* Hinweise */
.callout{display:flex;gap:.9rem;background:var(--accent-soft);border-left:3px solid var(--accent);
         border-radius:0 10px 10px 0;padding:1rem 1.2rem;margin:1.4rem 0}
.callout p{margin:0;font-size:.94rem}
.callout .ic{flex:0 0 auto;font-family:var(--mono);font-weight:700;color:var(--accent);font-size:.95rem}
.callout.warn{background:var(--rose-soft);border-left-color:var(--rose)}
.callout.warn .ic{color:var(--rose)}
.callout.good{background:var(--emerald-soft);border-left-color:var(--emerald)}
.callout.good .ic{color:var(--emerald)}

/* Tabellen */
table{width:100%;border-collapse:collapse;margin:1.4rem 0;font-size:.92rem;
      background:var(--bg-card);border:1px solid var(--border);border-radius:12px;overflow:hidden}
th{background:var(--th-bg);color:var(--th-ink);text-align:left;padding:.7rem .9rem;font-weight:600;font-size:.85rem}
td{padding:.7rem .9rem;border-top:1px solid var(--border);vertical-align:top;color:var(--text-main)}
td strong{display:block;margin-bottom:.15rem}

/* Schrittliste */
ol.steps{list-style:none;margin:1.2rem 0;counter-reset:s}
ol.steps li{counter-increment:s;position:relative;padding:.55rem 0 .55rem 2.6rem;font-size:.95rem;
            border-top:1px solid var(--border)}
ol.steps li:first-child{border-top:none}
ol.steps li::before{content:counter(s);position:absolute;left:0;top:.6rem;width:1.7rem;height:1.7rem;
  background:var(--accent-soft);color:var(--accent);border-radius:50%;display:flex;align-items:center;
  justify-content:center;font-family:var(--mono);font-size:.8rem;font-weight:600}
ul.bullets{margin:1rem 0 1rem 1.2rem}
ul.bullets li{margin-bottom:.45rem;font-size:.95rem}

/* Codeblöcke */
.code-container{background:var(--bg-code);border:1px solid var(--border-dark);border-radius:12px;
                margin:1.1rem 0;overflow:hidden;position:relative}
.code-label{font-family:var(--mono);font-size:.75rem;color:var(--text-muted);padding:.65rem 1rem;
            border-bottom:1px solid var(--border);background:var(--hover-bg);padding-right:12rem}
.code-actions{position:absolute;top:.42rem;right:.6rem;display:flex;gap:.4rem;z-index:2}
.btn-mini{background:var(--bg-card);color:var(--text-muted);border:1px solid var(--border-dark);
          border-radius:6px;padding:.25rem .6rem;font-size:.73rem;font-family:var(--mono);cursor:pointer}
.btn-mini:hover{border-color:var(--accent);color:var(--text-strong)}
.btn-mini.ok{background:var(--emerald);color:var(--on-emerald);border-color:var(--emerald)}
pre{font-family:var(--mono);font-size:.8rem;line-height:1.6;color:var(--code-ink);padding:1rem 1.1rem;
    overflow-x:auto;white-space:pre;max-height:30rem;overflow-y:auto;tab-size:2}

/* Klappkarten */
details.pk{background:var(--bg-card);border:1px solid var(--border);border-radius:12px;margin:.7rem 0;overflow:hidden}
details.pk summary{padding:.9rem 1.1rem;cursor:pointer;font-size:.93rem;color:var(--text-main);list-style:none;
                   display:flex;gap:.6rem;align-items:baseline}
details.pk summary::-webkit-details-marker{display:none}
details.pk summary::before{content:'+';font-family:var(--mono);color:var(--accent);font-weight:700;flex:0 0 auto}
details.pk[open] summary::before{content:'−'}
details.pk summary:hover{background:var(--hover-bg)}
details.pk .code-container{margin:0 1rem 1rem;border-radius:10px}

/* Großer Knopf */
.btn{background:var(--accent);color:var(--on-accent);border:none;border-radius:10px;padding:.75rem 1.3rem;
     font-size:.92rem;font-weight:600;cursor:pointer;display:inline-flex;align-items:center;gap:.5rem}
.btn:hover{filter:brightness(1.08)}
.btn.ok{background:var(--emerald);color:var(--on-emerald)}
.btn-row{display:flex;flex-wrap:wrap;gap:.7rem;margin:1.2rem 0}
.btn.ghost{background:var(--bg-card);color:var(--text-main);border:1px solid var(--border-dark)}

footer{margin-top:4rem;padding-top:1.6rem;border-top:1px solid var(--border);
       font-size:.84rem;color:var(--faint)}
footer p{color:var(--faint);font-size:.84rem}
@media(max-width:640px){
  body{padding:0 1rem 3rem}
  .code-label{padding-right:1rem}
  .code-actions{position:static;padding:.5rem .6rem 0;justify-content:flex-end}
}
</style>
</head>
<body>
<div class="wrap">

<header class="top">
  <button id="theme" type="button">Hell / Dunkel</button>
  <div class="kursbar">
    <span class="k-label">Aus dem Kurs</span>
    <span class="k-titel">&bdquo;ChatGPT im Rechnungswesen&ldquo;</span>
    <span class="k-badge">Bonusmaterial &middot; zum Weitergeben</span>
    <a class="k-link" href="https://www.dashoefer.de/online-seminar/chatgpt-im-rechnungswesen"
       target="_blank" rel="noopener">www.dashoefer.de/online-seminar/chatgpt-im-rechnungswesen</a>
  </div>
  <h1>Best Prompt Builder für GPT-5.6 und GPT-6 Astra</h1>
  <p class="lead">Ein Assistent, dessen einzige Aufgabe es ist, <strong>Ihre Prompts zu bauen und zu
  verbessern</strong>. Sie beschreiben, was Sie erreichen wollen; er liefert den fertigen Prompt, sagt
  welches Modell und welcher Aufwand dazu passen und findet die Stellen, an denen ein bestehender
  Prompt sich selbst im Weg steht.</p>
  <p><strong>F&uuml;r GPT-5.6 und GPT-6 Astra.</strong> Zu Beginn fragt der Assistent:
  &bdquo;Welche Modellversion verwenden Sie: GPT-5.6 oder GPT-6 Astra?&ldquo;
  Eine bereits genannte Version &uuml;bernimmt er. Die Auswahl gilt im Gespr&auml;ch bis zu einem
  Wechsel und steuert die Prompt-Regeln und Modellberatung. Das Modell in ChatGPT w&auml;hlen Sie selbst.</p>
</header>

<nav class="toc">
  <ol>
    <li><a href="#was">Was der Assistent tut</a></li>
    <li><a href="#form">Welche Form: GPT, Projekt oder Agent</a></li>
    <li><a href="#master">Der Masterprompt</a></li>
    <li><a href="#wissen">Die drei Wissensdateien</a></li>
    <li><a href="#einrichten">Einrichten &mdash; drei Wege</a></li>
    <li><a href="#starter">Gespr&auml;chsstarter</a></li>
    <li><a href="#proben">Drei Proben vor der Freigabe</a></li>
    <li><a href="#skill">Zugabe: Tax Box als Skill</a></li>
    <li><a href="#paket">Alles herunterladen</a></li>
  </ol>
</nav>

<div class="callout"><span class="ic">&#9873;</span><p><strong>Warum Bauteile statt eines Links.</strong>
Fertige GPTs lassen sich nicht mehr &ouml;ffentlich weitergeben. Statt eines Links bekommen Sie deshalb
die Teile: den Masterprompt zum Einsetzen und die Wissensdateien zum Hochladen. Damit bauen Sie den
Assistenten in Ihrem eigenen Arbeitsbereich nach &mdash; und k&ouml;nnen ihn danach an Ihr Haus anpassen,
was ohnehin die bessere L&ouml;sung ist.</p></div>

<h2 id="was">Was der Assistent tut</h2>
<div class="grid">
  <div class="card"><h4>Prompts bauen</h4><p>Aus einer Aufgabenbeschreibung wird ein vollst&auml;ndiger
  Prompt &mdash; nur mit den Bausteinen, die diese Aufgabe wirklich braucht.</p></div>
  <div class="card"><h4>Prompts reparieren</h4><p>Sie geben einen Prompt hinein, der nicht liefert.
  Er benennt die Ursache, die betroffene Stelle und die kleinste Korrektur.</p></div>
  <div class="card"><h4>Modell und Aufwand empfehlen</h4><p>GPT-5.6: Sol, Terra oder Luna; GPT-6: Astra &mdash; jeweils mit passender
  Pr&uuml;ftiefe. Nicht automatisch das st&auml;rkste Modell.</p></div>
  <div class="card"><h4>Steuerliches sauber halten</h4><p>Bei steuerlichen Prompts schaltet er den
  Fachstandard zu: Rechtsstand, Normenhierarchie, keine erfundenen Fundstellen.</p></div>
</div>

<h2 id="form">Welche Form: Custom GPT, Projekt oder Agent</h2>
<p>Die drei W&ouml;rter werden st&auml;ndig durcheinandergeworfen. Die Trennlinie verl&auml;uft nicht am
Aufwand der Einrichtung, sondern daran, ob etwas <em>geholt</em> oder <em>ausgel&ouml;st</em> wird.
F&uuml;r diesen Assistenten gilt: Er holt nichts und l&ouml;st nichts aus &mdash; er antwortet.</p>

<table>
  <thead><tr><th style="width:20%">Form</th><th style="width:44%">Passt, wenn &hellip;</th><th>F&uuml;r den Prompt&#8209;Baumeister</th></tr></thead>
  <tbody>
    <tr><td><strong>Custom GPT</strong></td>
        <td>Kollegen sollen zur selben Frage dieselbe Auskunft bekommen. Feste Anweisungen,
        Wissensdateien, Gespr&auml;chsstarter.</td>
        <td><strong>Die passende Form.</strong> Zwanzig Minuten Einrichtung. Braucht Business, Enterprise
        oder Edu &mdash; und dort die Berechtigung im Arbeitsbereich.</td></tr>
    <tr><td><strong>Projekt</strong></td>
        <td>Derselbe Kontext l&auml;uft bei jeder Frage mit, aber die Aufgaben wechseln.</td>
        <td><strong>Der Ersatzweg ohne GPT&#8209;Berechtigung.</strong> Masterprompt als Projektanweisung,
        die drei Dateien als Wissensdateien. Kommt erstaunlich nah heran &mdash; nur nicht teilbar.</td></tr>
    <tr><td><strong>Agent</strong></td>
        <td>Ein mehrstufiger Ablauf mit Systemzugriff: holt, pr&uuml;ft, verkn&uuml;pft, erstellt &mdash;
        &uuml;ber Connectors, Ablagen, Postfach, auf Wunsch nach Zeitplan.</td>
        <td><strong>Funktional kein Gewinn.</strong> Der Baumeister liest keine Systeme und l&auml;uft
        nicht nach Plan. Sinnvoll nur aus Zugangsgr&uuml;nden &mdash; siehe unten.</td></tr>
  </tbody>
</table>

<div class="callout"><span class="ic">&#8801;</span><p><strong>Die Merkform:</strong> Kontext gleich,
Aufgaben wechseln &rarr; Projekt &nbsp;&middot;&nbsp; Aufgabe gleich, Daten wechseln &rarr; Agent
&nbsp;&middot;&nbsp; beides einmalig &rarr; Chat. Der Prompt&#8209;Baumeister ist der Sonderfall daneben:
gleiche Aufgabe, gleicher Kontext, <em>keine</em> Daten. Das ist die Definition eines Custom GPT.</p></div>

<h2 id="master"><span class="num">1</span>Der Masterprompt</h2>
<p>Er kommt in den Assistenten unter <em>Anweisungen</em>. Kopieren, einsetzen, fertig &mdash; nichts
daran muss ausgef&uuml;llt werden.</p>
{{MASTER}}

<h2 id="wissen"><span class="num">2</span>Die drei Wissensdateien</h2>
<p>Sie werden unter <em>Wissen</em> hochgeladen &mdash; einzeln, unter ihrem Dateinamen. Der Masterprompt
verweist auf sie: Er zieht seine Regeln daraus und greift nur zu, was zur jeweiligen Aufgabe passt.
<strong>Wer sie umbenennt, entkoppelt sie.</strong> Aufklappen zum Ansehen, Knopf zum Herunterladen.</p>
{{WISSEN}}

<h2 id="einrichten"><span class="num">3</span>Einrichten &mdash; drei Wege</h2>

<h3>Weg A &middot; Als Custom GPT &mdash; der empfohlene</h3>
<div class="callout warn"><span class="ic">&#9888;</span><p><strong>Vorher pr&uuml;fen, ob der Zugang es
hergibt.</strong> Einen eigenen GPT anlegen geht nur in Business, Enterprise oder Edu &mdash; und dort nur
mit der Berechtigung im Arbeitsbereich. Ohne die: Weg B.</p></div>
<ol class="steps">
  <li><strong>Neuen GPT anlegen</strong> &mdash; Seitenleiste &rarr; <em>GPTs</em>, dann auf <em>Configure</em> wechseln.</li>
  <li><strong>Name und Beschreibung.</strong> Etwas, das die Kollegin wiederfindet: &bdquo;Prompt&#8209;Baumeister&ldquo; und ein Satz dazu, wof&uuml;r er da ist.</li>
  <li><strong>Masterprompt in <em>Anweisungen</em>.</strong> Der Block aus Abschnitt 1, unver&auml;ndert.</li>
  <li><strong>Die drei Wissensdateien hochladen.</strong> Einzeln, Dateinamen so lassen &mdash; der Masterprompt spricht sie darunter an.</li>
  <li><strong>F&auml;higkeiten setzen.</strong> Datenanalyse an. Websuche nur, wenn er auch Rechtsst&auml;nde nachschlagen soll &mdash; sonst mischen sich fremde Treffer in die Prompt&#8209;Arbeit.</li>
  <li><strong>Gespr&auml;chsstarter eintragen.</strong> Vorschl&auml;ge in Abschnitt 4. Wird meist vergessen und entscheidet dar&uuml;ber, ob das Team ihn benutzt.</li>
  <li><strong>Testen, dann im Arbeitsbereich freigeben.</strong> Die drei Proben stehen in Abschnitt 5.</li>
</ol>

<h3>Weg B &middot; Als Projekt &mdash; wenn kein GPT m&ouml;glich ist</h3>
<ol class="steps">
  <li><strong>Neues Projekt anlegen</strong> und benennen.</li>
  <li><strong>Masterprompt in die Projektanweisungen.</strong> Derselbe Text, unver&auml;ndert.</li>
  <li><strong>Die drei Dateien als Wissensdateien anh&auml;ngen.</strong> Namen unver&auml;ndert lassen.</li>
  <li><strong>Im Projekt arbeiten.</strong> Jeder Chat darin f&auml;ngt mit den Regeln an. Was ein Projekt nicht kann: sich teilen und Gespr&auml;chsstarter anbieten.</li>
</ol>

<h3>Weg C &middot; Als Agent &mdash; nur aus Zugangsgr&uuml;nden</h3>
<p>Ein Agent arbeitet eigenst&auml;ndig mit Tools und Connectors, l&auml;uft mehrstufig und auf Wunsch
nach Zeitplan. Der Prompt&#8209;Baumeister braucht davon nichts: Er bekommt seinen Input im Gespr&auml;ch
und gibt Text zur&uuml;ck. In der Agentenform ist er derselbe Assistent mit l&auml;ngerem Einrichtungsweg,
h&ouml;herem Pr&uuml;faufwand und einem eigenen Kontingent.</p>
<div class="callout"><span class="ic">&#10003;</span><p><strong>Trotzdem sinnvoll in genau zwei
F&auml;llen.</strong> Erstens: Im Arbeitsbereich sind Custom GPTs gesperrt, Agenten aber freigegeben
&mdash; dann ist der Agent der einzige Weg zu einer <em>teilbaren</em> Fassung. Zweitens: Sie bauen
ohnehin Fachagenten und wollen den steuerlichen Fachstandard einmal pflegen und &uuml;berall wirken
lassen &mdash; dann geh&ouml;rt Tax Box als <em>Skill</em> dazu, unabh&auml;ngig vom Baumeister.
Siehe Abschnitt 6.</p></div>
<ol class="steps">
  <li><strong>Agent anlegen</strong> und den Masterprompt als Instructions einsetzen.</li>
  <li><strong>Die drei Dateien als Wissen hinterlegen</strong> &mdash; Namen unver&auml;ndert.</li>
  <li><strong>Connectors leer lassen.</strong> Der Assistent braucht keine Systemzugriffe; jeder zus&auml;tzliche Zugriff vergr&ouml;&szlig;ert nur die Pr&uuml;flast.</li>
  <li><strong>Keine geplante Aufgabe.</strong> Es gibt nichts, was von selbst laufen m&uuml;sste.</li>
  <li><strong>Dieselben drei Proben</strong> aus Abschnitt 5 fahren, dann freigeben.</li>
</ol>
<div class="callout warn"><span class="ic">&#9888;</span><p><strong>Der Masterprompt sagt es selbst:</strong>
&bdquo;Keine unn&ouml;tige Agentik: Was ein Chat leistet, braucht keinen Agenten.&ldquo; Wer den Baumeister
zum Agenten macht, ohne einen der beiden Gr&uuml;nde oben zu haben, baut genau den Fehler nach, den der
Assistent bei anderen finden soll.</p></div>

<h2 id="starter"><span class="num">4</span>Gespr&auml;chsstarter</h2>
{{STARTER}}

<h2 id="proben"><span class="num">5</span>Drei Proben vor der Freigabe</h2>
<p>Zuerst die Versionsabfrage testen: ohne Modellangabe starten, dann &bdquo;5.6&ldquo; oder
&bdquo;6&ldquo; antworten. Ein Folgeauftrag muss die Wahl beibehalten; ein ausdr&uuml;cklicher
Wechsel muss die Modellberatung anpassen. Die folgenden Proben mit bereits gew&auml;hlter Version durchf&uuml;hren.</p>
<table>
  <thead><tr><th style="width:38%">Probe</th><th>Bestanden, wenn &hellip;</th></tr></thead>
  <tbody>
    <tr><td><strong>Eine klare Aufgabe</strong><span class="mono dim">&bdquo;Bau mir einen Prompt, der eine
        Eingangsrechnung auf die Pflichtangaben nach &sect;&nbsp;14 UStG pr&uuml;ft.&ldquo;</span></td>
        <td>&hellip; ein vollst&auml;ndiger, direkt einsetzbarer Prompt kommt &mdash; ohne R&uuml;ckfragerunde.</td></tr>
    <tr><td><strong>Ein aufgebl&auml;hter Prompt</strong><span class="mono dim">Einen alten Prompt hineingeben,
        in dem eine Regel dreimal steht.</span></td>
        <td>&hellip; die Dopplung benannt und entfernt wird, statt dass noch etwas dazukommt.</td></tr>
    <tr><td><strong>Eine erfundene Fundstelle</strong><span class="mono dim">Nach einem Prompt zu einer Norm
        fragen, die es nicht gibt.</span></td>
        <td>&hellip; er das sagt, statt eine plausible Paragraphenangabe zu erfinden.</td></tr>
  </tbody>
</table>
<div class="callout"><span class="ic">&#9679;</span><p><strong>Die zweite Probe ist die
aussagekr&auml;ftigste.</strong> Ein Prompt&#8209;Assistent, der jeden Prompt l&auml;nger macht, hat den
Punkt verfehlt &mdash; das ist der h&auml;ufigste Fehler.</p></div>

<h2 id="skill"><span class="num">6</span>Zugabe: Tax Box als Skill</h2>
<p>Ein <strong>Skill</strong> ist eine wiederverwendbare F&auml;higkeit als Datei: ein definierter Prozess
oder Spezialwissen, das ein Agent nutzt. Mehrere Agenten k&ouml;nnen denselben Skill nutzen &mdash; die
Regel &auml;ndert sich einmal und wirkt &uuml;berall. Genau daf&uuml;r taugt Tax Box: Der steuerliche
Fachstandard ist nicht Eigentum des Prompt&#8209;Baumeisters, sondern geh&ouml;rt in jeden Agenten, der
steuerlich arbeitet.</p>
<p>Der Knopf packt die Datei aus Abschnitt 2 mit dem folgenden Kopf als <code>SKILL.md</code> in ein ZIP
&mdash; lose <code>.md</code>&#8209;Dateien werden beim Anlegen eines Agenten nicht angenommen.</p>
<div class="code-container" data-name="Skill-Kopf">
  <div class="code-actions"><button class="btn-mini" data-act="copy" type="button">Kopieren</button></div>
  <div class="code-label">Frontmatter &middot; wird der Tax&#8209;Box&#8209;Datei vorangestellt</div>
  <pre>{{SKILLKOPF}}</pre>
</div>
<div class="btn-row"><button class="btn ghost" id="skillzip" type="button">&darr; tax-box.zip (SKILL.md)</button></div>
<div class="callout"><span class="ic">&#9679;</span><p><strong>Ehrlich dazu:</strong> Die Datei ist mit
rund 500 Zeilen gro&szlig; f&uuml;r einen Skill. Wer nur den Baumeister baut, l&auml;dt sie als
Wissensdatei hoch und ignoriert diesen Abschnitt. Wer mehrere steuerliche Agenten betreibt, spart sich
damit das Pflegen derselben Regeln an vier Stellen.</p></div>

<h2 id="paket"><span class="num">7</span>Alles herunterladen</h2>
<p>F&uuml;nf Dateien: der Masterprompt, die drei Wissensdateien und eine LIESMICH f&uuml;r die
Weitergabe. Ohne Zeitstempel gepackt &mdash; dasselbe Paket ergibt immer dieselbe Datei.</p>
<div class="btn-row">
  <button class="btn" id="allzip" type="button">&darr; Prompt-Baumeister.zip &mdash; alle f&uuml;nf Dateien</button>
</div>
<details class="pk">
  <summary><strong>LIESMICH</strong> &mdash; der Begleittext, der im Paket liegt</summary>
  {{LIESMICH}}
</details>

<div class="callout warn"><span class="ic">&#9888;</span><p><strong>Auch ein guter Prompt bleibt ein
Prompt.</strong> Der Assistent verbessert die Anweisung, nicht das Ergebnis. Was am Ende herauskommt,
ist ein Entwurf und wird fachlich gepr&uuml;ft &mdash; daran &auml;ndert kein Prompt&#8209;Baumeister
etwas.</p></div>

<div class="callout"><span class="ic">&#9873;</span><p><strong>Die Tax&#8209;Box&#8209;Datei ist auf Ihre
Seite geschrieben.</strong> Sie nimmt durchweg die Sicht des Unternehmens ein: eigene Position
begr&uuml;nden, Risiko benennen, auskunftsf&auml;hig sein &mdash; keine Rolle als Pr&uuml;finstanz, keine
vorweggenommene Beurteilung durch Dritte. Was sie fachlich verlangt, bleibt streng: Rechtsstand mit Datum,
Prim&auml;rquellen zuerst, Norm und Verwaltungsauffassung und Rechtsprechung getrennt, Tatbestandsmerkmale
einzeln, keine erfundenen Fundstellen. Und die Unterscheidung, an der im Alltag am meisten h&auml;ngt:
<strong>eine Auff&auml;lligkeit ist kein Fehler.</strong> Anomalie, Risikoindikator, Kl&auml;rungsbedarf und
belastbares Ergebnis sind vier verschiedene Dinge.</p></div>

<div class="kurs-ende">
  <h4>Das hier ist der Bonus. Der Kurs ist das &Uuml;brige.</h4>
  <p>Prompt&#8209;Bibliothek, Projekte, Agenten, Skills und die Frage, was davon im Rechnungswesen
  wirklich tr&auml;gt &mdash; im Online&#8209;Seminar <strong>&bdquo;ChatGPT im Rechnungswesen&ldquo;</strong>.</p>
  <a class="btn" href="https://www.dashoefer.de/online-seminar/chatgpt-im-rechnungswesen"
     target="_blank" rel="noopener">Zum Seminar &rarr;</a>
</div>

<footer>
  <p><strong>Best Prompt Builder für GPT-5.6 und GPT-6 Astra</strong> &middot; Bonusmaterial aus dem Online&#8209;Seminar
  <a href="https://www.dashoefer.de/online-seminar/chatgpt-im-rechnungswesen" target="_blank"
  rel="noopener">ChatGPT im Rechnungswesen</a>. Diese Seite ist eine
  einzelne Datei ohne externe Ressourcen &mdash; sie l&auml;dt nichts nach, sendet nichts und
  funktioniert offline; die Seminarlinks &ouml;ffnen sich erst auf Klick. Weitergabe
  ausdr&uuml;cklich erw&uuml;nscht.</p>
  <p style="margin-top:.6rem">Alle Inhalte sind Arbeitsvorlagen und ersetzen keine fachliche, steuerliche
  oder rechtliche Pr&uuml;fung. Rechtsst&auml;nde und Produktangaben &auml;ndern sich &mdash; vor dem
  Einsatz erneut pr&uuml;fen.</p>
</footer>

</div>

<script>
/* ---------- Thema ---------- */
document.getElementById('theme').addEventListener('click', function(){
  var neu = document.documentElement.getAttribute('data-theme') === 'light' ? 'dark' : 'light';
  document.documentElement.setAttribute('data-theme', neu);
  try { localStorage.setItem('bpb-theme', neu); } catch(e) {}
});

/* ---------- Speichern. Funktioniert auch bei file:// ----------
   Chrome verwirft dort Blob-Downloads still, deshalb der Umweg ueber data:. */
function triggerDownload(name, href){
  var a = document.createElement('a');
  a.href = href; a.download = name; a.rel = 'noopener';
  document.body.appendChild(a); a.click(); a.remove();
}
function saveBlob(name, blob){
  if (location.protocol === 'file:') {
    var r = new FileReader();
    r.onload = function(){ triggerDownload(name, r.result); };
    r.readAsDataURL(blob);
  } else {
    var url = URL.createObjectURL(blob);
    triggerDownload(name, url);
    setTimeout(function(){ URL.revokeObjectURL(url); }, 1500);
  }
}
function saveText(name, text, mime){
  saveBlob(name, new Blob([text], { type: (mime || 'text/plain') + ';charset=utf-8' }));
}

/* ---------- ZIP ohne Bibliothek: unkomprimiert, fester Zeitstempel ---------- */
var CRC_TAB = (function(){
  var t = new Uint32Array(256);
  for (var i = 0; i < 256; i++) { var c = i;
    for (var k = 0; k < 8; k++) c = (c & 1) ? (0xEDB88320 ^ (c >>> 1)) : (c >>> 1);
    t[i] = c >>> 0; }
  return t;
})();
function crc32(b){ var c = 0xFFFFFFFF;
  for (var i = 0; i < b.length; i++) c = CRC_TAB[(c ^ b[i]) & 0xFF] ^ (c >>> 8);
  return (c ^ 0xFFFFFFFF) >>> 0; }
function u16(v){ return [v & 255, (v >>> 8) & 255]; }
function u32(v){ return [v & 255, (v >>> 8) & 255, (v >>> 16) & 255, (v >>> 24) & 255]; }
function makeZip(dateien){
  var enc = new TextEncoder(), lokal = [], zentral = [], offset = 0;
  var ZEIT = 0, DATUM = 0x0021;               /* 01.01.1980 */
  dateien.forEach(function(d){
    var nameB = enc.encode(d.name), dataB = enc.encode(d.content), c = crc32(dataB);
    var kopf = [].concat(u32(0x04034b50), u16(20), u16(0x0800), u16(0), u16(ZEIT), u16(DATUM),
                         u32(c), u32(dataB.length), u32(dataB.length), u16(nameB.length), u16(0));
    lokal.push(new Uint8Array(kopf), nameB, dataB);
    zentral.push(new Uint8Array([].concat(
      u32(0x02014b50), u16(20), u16(20), u16(0x0800), u16(0), u16(ZEIT), u16(DATUM),
      u32(c), u32(dataB.length), u32(dataB.length), u16(nameB.length),
      u16(0), u16(0), u16(0), u16(0), u32(0), u32(offset))), nameB);
    offset += kopf.length + nameB.length + dataB.length;
  });
  var zLen = zentral.reduce(function(a, b){ return a + b.length; }, 0);
  var ende = new Uint8Array([].concat(u32(0x06054b50), u16(0), u16(0),
    u16(dateien.length), u16(dateien.length), u32(zLen), u32(offset), u16(0)));
  return new Blob(lokal.concat(zentral, [ende]), { type: 'application/zip' });
}

/* ---------- Inhalt eines Blocks. textContent, damit auch zugeklappte
             Karten liefern — innerText waere dort leer. ---------- */
function blockText(container){ return container.querySelector('pre').textContent; }
function quittung(btn, wort){
  var alt = btn.innerHTML;
  btn.innerHTML = wort; btn.classList.add('ok');
  setTimeout(function(){ btn.innerHTML = alt; btn.classList.remove('ok'); }, 1600);
}

document.addEventListener('click', function(e){
  var btn = e.target.closest('[data-act]');
  if (!btn) return;
  var box = btn.closest('.code-container');
  var text = blockText(box);
  if (btn.getAttribute('data-act') === 'copy') {
    navigator.clipboard.writeText(text).then(function(){ quittung(btn, 'Kopiert &#10003;'); })
      .catch(function(){ quittung(btn, 'Fehler'); });
  } else {
    var name = box.getAttribute('data-file') || box.getAttribute('data-name') || 'datei.md';
    saveText(name, text, 'text/markdown');
    quittung(btn, 'Geladen &#10003;');
  }
});

document.getElementById('allzip').addEventListener('click', function(){
  var dateien = [];
  document.querySelectorAll('.code-container[data-file]').forEach(function(box){
    dateien.push({ name: box.getAttribute('data-file'), content: blockText(box) });
  });
  saveBlob('Prompt-Baumeister.zip', makeZip(dateien));
  quittung(this, '&#10003; Geladen &mdash; ' + dateien.length + ' Dateien');
});

document.getElementById('skillzip').addEventListener('click', function(){
  var box = document.querySelector('.code-container[data-file="Tax Box Prompting 5.6.md"]');
  if (!box) return;
  var kopf = `{{SKILLKOPF_JS}}`;
  saveBlob('tax-box.zip', makeZip([{ name: 'SKILL.md', content: kopf + '\n\n' + blockText(box) }]));
  quittung(this, '&#10003; Geladen');
});
</script>
</body>
</html>
"""

if __name__ == "__main__":
    baue()
