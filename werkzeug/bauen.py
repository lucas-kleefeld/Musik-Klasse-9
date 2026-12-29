"""Erzeugt alle Seiten der Website. Aufruf: python3 bauen.py (im Ordner werkzeug)."""
import html, json, os, re, shutil
import zeichnungen as Z
from texte import LERNTEXTE, BEATS
import uebungen_daten as UD
import probearbeit as PA

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "Musik Klasse 9"
THEMA = "Rockgeschichte"

with open(os.path.join(REPO, "freigabe.json"), encoding="utf-8") as f:
    _frei = json.load(f)
FREI = {int(k.split()[-1]) for k, v in _frei.items() if k.startswith("Lerntext") and v is True}


def seite(pfad, titel, inhalt, reihe=None, krumen=None, beschreibung="", skripte=(), stil="", noindex=False):
    tiefe = pfad.count("/")
    wurzel = "../" * tiefe if tiefe else "./"
    pfad_html = ""
    if krumen:
        teile = [f'<li><a href="{l}">{html.escape(t)}</a></li>' if l else f'<li aria-current="page">{html.escape(t)}</li>' for t, l in krumen]
        pfad_html = f'<nav aria-label="Brotkrümel"><ol class="pfad">{"".join(teile)}</ol></nav>'
    body = f' class="reihe-{reihe}"' if reihe else ""
    skript_html = "".join(f'\n  <script src="{wurzel}{s}" defer></script>' for s in skripte)
    text = f"""<!doctype html>
<html lang="de">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(titel)} – {SITE}</title>
  <meta name="description" content="{html.escape(beschreibung)}">
  <link rel="stylesheet" href="{wurzel}assets/style.css">{skript_html}{('<style>' + stil + '</style>') if stil else ''}{'<meta name="robots" content="noindex">' if noindex else ''}
</head>
<body{body}>
  <header class="kopf">
    <div class="huelle">
      <a class="marke" href="{wurzel}index.html">{Z.LOGO}{SITE}</a>
      {pfad_html}
    </div>
  </header>
  <main id="inhalt">
{inhalt}
  </main>
  <footer class="fuss">
    <div class="huelle">
      <p>Musik Klasse 9: Die Entwicklung der Rockmusik. Keine Anmeldung, keine Datenübertragung. Alle Zeichnungen und Klänge entstehen direkt auf dieser Seite.</p>
    </div>
  </footer>
</body>
</html>
"""
    ziel = os.path.join(REPO, pfad)
    os.makedirs(os.path.dirname(ziel), exist_ok=True)
    with open(ziel, "w", encoding="utf-8") as f:
        f.write(text)


def beat_html(key):
    b = BEATS[key]
    daten = json.dumps(b, ensure_ascii=False).replace("</", "<\\/")
    var = ""
    if b.get("varianten"):
        knoepfe = "".join(f'<button type="button" class="beat-variante" data-v="{html.escape(v)}" aria-pressed="{"true" if i == 0 else "false"}">{html.escape(v)}</button>'
                          for i, v in enumerate(b["varianten"]))
        var = f'<div class="wahl" role="group" aria-label="Variante">{knoepfe}</div>'
    return f"""<section class="beat nicht-drucken" data-beat="{key}">
  <h3>Zum Anhören: {html.escape(b["titel"])}</h3>
  <p>{html.escape(b["text"])} Der Rhythmus wird von deinem Browser erzeugt.</p>
  <div class="beat-raster" role="img"></div>
  <div class="beat-steuer">
    <button type="button" class="knopf beat-start" aria-pressed="false">▶ Abspielen</button>
    <label>Tempo <input type="range" class="beat-tempo" min="60" max="200" step="1"> <span><span class="beat-bpm"></span> Schläge pro Minute</span></label>
    {var}
  </div>
  <script type="application/json">{daten}</script>
</section>"""


def einsetzen(text):
    text = re.sub(r"<!--FIG:(\w+)-->", lambda m: Z.figur(m.group(1)), text)
    return re.sub(r"<!--BEAT:(\w+)-->", lambda m: beat_html(m.group(1)), text)


# ======================================================================
shutil.rmtree(os.path.join(REPO, "lerntexte"), ignore_errors=True)
freie = [(i + 1, lt) for i, lt in enumerate(LERNTEXTE) if i + 1 in FREI]

for idx, (nr, lt) in enumerate(freie):
    vor = freie[idx - 1][1] if idx > 0 else None
    nach = freie[idx + 1][1] if idx < len(freie) - 1 else None
    links = [f'<a href="{vor["slug"]}.html">Zurück: {html.escape(vor["titel"].split(":")[0])}</a>' if vor else '<a href="../index.html">Zur Übersicht</a>',
             f'<a href="{nach["slug"]}.html">Weiter: {html.escape(nach["titel"].split(":")[0])}</a>' if nach else '<a href="../index.html">Zur Übersicht</a>']
    inhalt = f"""
<article class="spalte lerntext">
  <div class="lt-bild">{Z.kopf(lt["jahrzehnt"])}</div>
  <p class="kapitel-nr">Lerntext {nr} · {THEMA}</p>
  <h1>{html.escape(lt["titel"])}</h1>
{einsetzen(lt["inhalt"])}
  <p class="knopfreihe"><a class="knopf" href="../uebungen/{lt["jahrzehnt"]}er.html">Jetzt üben: Quiz und Aufgaben zu den {lt["jahrzehnt"]}ern</a></p>
  <nav class="weiter" aria-label="Navigation">{links[0]}{links[1]}</nav>
</article>"""
    seite(f"lerntexte/{lt['slug']}.html", lt["titel"], inhalt, reihe=nr,
          krumen=[(THEMA, "../index.html"), (lt["titel"].split(":")[0], None)], beschreibung=lt["kurz"], skripte=["assets/rock.js"])

# ====================================================================== Übungen
def uebung(typ, daten):
    j = json.dumps(daten, ensure_ascii=False).replace("</", "<\\/")
    return f'<div class="uebung" data-typ="{typ}"><script type="application/json">{j}</script></div>'


def block(nr, titel, hinweis, inhalt):
    return f'<section class="uebung-block"><h2>{nr} {html.escape(titel)}</h2><p class="hinweis">{hinweis}</p>{inhalt}</section>'


shutil.rmtree(os.path.join(REPO, "uebungen"), ignore_errors=True)
for idx, (nr, lt) in enumerate(freie):
    jz = lt["jahrzehnt"]; d = UD.JAHRZEHNTE[int(jz)]; name = f"{jz}er"
    vor = freie[idx - 1][1] if idx > 0 else None
    nach = freie[idx + 1][1] if idx < len(freie) - 1 else None
    links = [f'<a href="{vor["jahrzehnt"]}er.html">Zurück: Üben zu den {vor["jahrzehnt"]}ern</a>' if vor else '<a href="../index.html#ueben">Zur Übersicht</a>',
             f'<a href="{nach["jahrzehnt"]}er.html">Weiter: Üben zu den {nach["jahrzehnt"]}ern</a>' if nach else '<a href="gemischt.html">Weiter: alle Jahrzehnte gemischt</a>']
    inhalt = f"""
<article class="spalte">
  <p class="kapitel-nr">Üben · Lerntext {nr}</p>
  <h1>Üben: Die {name}</h1>
  <p class="einleitung">Teste dein Wissen zu den {name}. Lies vorher den <a href="../lerntexte/{lt["slug"]}.html">Lerntext zu den {name}</a>. Die Lösungen siehst du, wenn du eine Übung vollständig bearbeitet hast.</p>
  {block(1, "Quiz", "Wähle bei jeder Frage eine Antwort. Du kannst sie noch ändern. Wenn alle Fragen beantwortet sind, tippe auf „Prüfen“.", uebung("quiz", {"fragen": d["quiz"]}))}
  {block(2, "Bands und Musiker*innen nennen", "So kommt es auch in der Kursarbeit vor. Achte auf die richtige Schreibweise.", uebung("nennen", {"zeilen": [{"frage": f"Nenne zwei Bands oder Musiker*innen der {name}.", "anzahl": 2, "namen": d["namen"]}]}))}
  {block(3, "Das Jahrzehnt beschreiben", "Schreibe einen kurzen Text in ganzen Sätzen. Danach kannst du ihn mit einer Checkliste und einem Mustertext vergleichen.", uebung("schreiben", {"aufgaben": [{"frage": f"Beschreibe die {name} in einem zusammenhängenden Text (etwa 8 bis 10 Sätze).", "hinweis": "Denk an: Zeit und Hintergrund, Stilrichtung(en), musikalische Merkmale, Bands und Musiker*innen, technische Entwicklungen.", "checkliste": UD.CHECKLISTE, "muster": d["muster"], "minWoerter": 60}]}))}
  <nav class="weiter" aria-label="Navigation">{links[0]}{links[1]}</nav>
</article>"""
    seite(f"uebungen/{name}.html", f"Üben: Die {name}", inhalt, reihe=nr,
          krumen=[(THEMA, "../index.html"), (f"Üben: {name}", None)], beschreibung=f"Quiz und Aufgaben zu den {name}.", skripte=["assets/uebungen.js"])

frei_kat = [f"{lt['jahrzehnt']}er" for _, lt in freie]
if len(frei_kat) >= 2:
    wj = [e for e in UD.WELCHES_JAHRZEHNT if e["kategorie"] in frei_kat]
    ww = [e for e in UD.WER_WOHIN if e["kategorie"] in frei_kat]
    zeilen = [{"frage": f"Die {k}", "anzahl": 1, "namen": UD.JAHRZEHNTE[int(k[:4])]["namen"]} for k in frei_kat]
    inhalt = f"""
<article class="spalte">
  <p class="kapitel-nr">Üben · alle Jahrzehnte</p>
  <h1>Alle Jahrzehnte gemischt</h1>
  <p class="einleitung">Hier übst du, die Jahrzehnte auseinanderzuhalten. Das ist eine gute Vorbereitung auf die Kursarbeit.</p>
  {block(1, "Welches Jahrzehnt?", "Ordne jede Aussage dem passenden Jahrzehnt zu.", uebung("sortieren", {"kategorien": frei_kat, "eintraege": wj}))}
  {block(2, "Wer gehört wohin?", "Ordne jede Band und jede*n Musiker*in dem Jahrzehnt zu, in dem sie bekannt wurden.", uebung("sortieren", {"kategorien": frei_kat, "eintraege": ww}))}
  {block(3, "Zu jedem Jahrzehnt einen Namen", "Nenne zu jedem Jahrzehnt eine Band oder eine*n Musiker*in.", uebung("nennen", {"zeilen": zeilen}))}
  <nav class="weiter" aria-label="Navigation"><a href="../index.html#ueben">Zur Übersicht</a><a href="../kursarbeit/probearbeit-online.html">Weiter: Probearbeit online</a></nav>
</article>"""
    seite("uebungen/gemischt.html", "Alle Jahrzehnte gemischt", inhalt,
          krumen=[(THEMA, "../index.html"), ("Üben: gemischt", None)], beschreibung="Gemischte Übungen zu allen Jahrzehnten der Rockgeschichte.", skripte=["assets/uebungen.js"])

# ====================================================================== Probearbeit
shutil.rmtree(os.path.join(REPO, "kursarbeit"), ignore_errors=True)
seite("kursarbeit/probearbeit.html", "Probearbeit Rockgeschichte", f"""
<div class="spalte breit-druck">
  <div class="pa-druck"><button class="knopf" type="button" onclick="window.print()">Probearbeit drucken</button><a class="knopf leise" href="probearbeit-online.html">Online bearbeiten</a><a class="knopf leise" href="probearbeit-loesung.html">Lösung (erst nach dem Bearbeiten ansehen)</a></div>
  {PA.aufgaben()}
</div>""", krumen=[(THEMA, "../index.html"), ("Probearbeit", None)], beschreibung="Probearbeit zur Rockgeschichte zum Ausdrucken (30 Minuten).", stil=PA.CSS)
# Online-Fassung der Probearbeit
_sc = [{"frage": f, "optionen": o, "richtig": r} for f, o, r in PA.SC]
_nennen = [{"frage": f"Die {j}", "anzahl": 2, "namen": UD.JAHRZEHNTE[int(j[:4])]["namen"]} for j in PA.NENNEN]
_wahl = [{"name": name, "muster": UD.JAHRZEHNTE[jz]["muster"],
          "kriterien": [{"titel": k, "punkte": pkt, "text": (a if jz == 1950 else b)} for k, pkt, a, b in PA.ERWARTUNG]}
         for name, jz in (("die 1950er", 1950), ("die 1980er", 1980))]
_gesamt_js = """
(function () {
  var teile = {}, max = {a1: 12, a2: 8, a3: 10};
  var boxen = {a1: document.getElementById("pa-a1"), a2: document.getElementById("pa-a2"), a3: document.getElementById("pa-a3")};
  var aus = document.getElementById("pa-gesamt");
  window.Fortschritt = { melden: function (container, anteil) {
    for (var k in boxen) if (boxen[k].contains(container)) teile[k] = Math.round(anteil * max[k] * 2) / 2;
    var z = ["a1", "a2", "a3"].map(function (k) { return "<tr><td>Aufgabe " + k.slice(1) + "</td><td>" + (k in teile ? teile[k] : "noch offen") + "</td><td>" + max[k] + "</td></tr>"; }).join("");
    var fertig = Object.keys(teile).length === 3;
    var summe = fertig ? teile.a1 + teile.a2 + teile.a3 : null;
    aus.hidden = false;
    aus.innerHTML = "<h2>Dein Ergebnis</h2><p>" + (fertig ? "Du hast <strong>" + String(summe).replace(".", ",") + " von 30 Punkten</strong>. Aufgabe 3 hast du selbst bewertet." : "Bearbeite alle drei Aufgaben, dann siehst du hier deine Gesamtpunktzahl.") + "</p><table><tr><th>Aufgabe</th><th>Punkte</th><th>max.</th></tr>" + z + "</table>";
  } };
  var uhr = document.getElementById("pa-uhr"), ende = null, t = null;
  uhr.addEventListener("click", function () {
    if (t) return;
    ende = Date.now() + 30 * 60000;
    t = setInterval(function () {
      var r = Math.max(0, Math.round((ende - Date.now()) / 1000));
      uhr.textContent = "noch " + Math.floor(r / 60) + ":" + ("0" + r % 60).slice(-2) + " min";
      if (!r) { clearInterval(t); uhr.textContent = "Die 30 Minuten sind um."; }
    }, 1000);
  });
})();
"""
seite("kursarbeit/probearbeit-online.html", "Probearbeit online", f"""
<article class="spalte">
  <button class="pa-uhr knopf leise" id="pa-uhr" type="button">⏱ 30 Minuten starten</button>
  <p class="kapitel-nr">Probearbeit · online</p>
  <h1>Probearbeit Rockgeschichte</h1>
  <p class="einleitung">30 Minuten · keine Hilfsmittel · 30 Punkte. Bearbeite die Aufgaben wie in einer Kursarbeit. Die Lösungen siehst du erst, wenn eine Aufgabe ganz bearbeitet ist. Nichts wird gespeichert oder verschickt: Wenn du die Seite neu lädst, sind deine Antworten weg.</p>
  <section class="uebung-block" id="pa-a1"><h2>Aufgabe 1: Wissen zu den Jahrzehnten <small>(12 Punkte)</small></h2><p class="hinweis">Es ist immer genau eine Antwort richtig. Je 1 Punkt.</p>{uebung("quiz", {"fragen": _sc, "mischen": False})}</section>
  <section class="uebung-block" id="pa-a2"><h2>Aufgabe 2: Bands und Musiker*innen <small>(8 Punkte)</small></h2><p class="hinweis">Nenne zu jedem Jahrzehnt zwei Bands oder Musiker*innen. Je 1 Punkt.</p>{uebung("nennen", {"zeilen": _nennen})}</section>
  <section class="uebung-block" id="pa-a3"><h2>Aufgabe 3: Ein Jahrzehnt beschreiben <small>(10 Punkte)</small></h2><p class="hinweis">Gehe ein auf: Zeit, Ort und Hintergrund · Stilrichtung(en) und mindestens zwei musikalische Merkmale · mindestens eine Band oder ein*e Musiker*in · mindestens zwei technische Entwicklungen. Verwende Fachbegriffe.</p>{uebung("schreiben", {"aufgaben": [{"frage": "Wähle eines der beiden Jahrzehnte und beschreibe es in einem zusammenhängenden Text (etwa 8 bis 10 Sätze).", "wahl": _wahl, "minWoerter": 70, "knopf": "Fertig: Text bewerten"}]})}</section>
  <div class="pa-gesamt" id="pa-gesamt" role="status" aria-live="polite" hidden></div>
  <nav class="weiter" aria-label="Navigation"><a href="../index.html#ueben">Zur Übersicht</a><a href="probearbeit.html">Probearbeit zum Ausdrucken</a></nav>
</article>
<script>{_gesamt_js}</script>""", krumen=[(THEMA, "../index.html"), ("Probearbeit online", None)], beschreibung="Probearbeit zur Rockgeschichte zum Bearbeiten am Gerät (30 Minuten).", skripte=["assets/uebungen.js"])
seite("kursarbeit/probearbeit-loesung.html", "Lösung der Probearbeit", f"""
<div class="spalte breit-druck">
  <div class="pa-druck"><button class="knopf" type="button" onclick="window.print()">Lösung drucken</button><a class="knopf leise" href="probearbeit.html">Zurück zur Probearbeit</a></div>
  {PA.loesung()}
</div>""", krumen=[(THEMA, "../index.html"), ("Probearbeit", "probearbeit.html"), ("Lösung", None)], beschreibung="Lösung und Erwartungshorizont der Probearbeit.", stil=PA.CSS, noindex=True)

# ======================================================================
karten = []
for i, lt in enumerate(LERNTEXTE):
    nr = i + 1
    kopf = f'<span class="kachel">{Z.symbol(lt["jahrzehnt"])}<span class="nr">{nr}</span></span>'
    if nr in FREI:
        karten.append(f'<li class="reihe-{nr}"><a class="kap-karte" href="lerntexte/{lt["slug"]}.html">{kopf}'
                      f'<span class="titel">{html.escape(lt["titel"])}</span><span class="info">{html.escape(lt["kurz"])}</span>'
                      f'<span class="kap-meta">Lerntext · Merkmale, Vertreter*innen, Technik</span></a></li>')
    else:
        karten.append(f'<li class="reihe-{nr}"><div class="kap-karte gesperrt">{kopf}'
                      f'<span class="titel">{html.escape(lt["titel"])}</span><span class="info">Noch nicht freigeschaltet.</span></div></li>')

ueben_karten = "".join(f'<li class="reihe-{nr}"><a href="uebungen/{lt["jahrzehnt"]}er.html"><span class="titel">Üben: Die {lt["jahrzehnt"]}er</span><span class="info">Quiz · Namen nennen · Jahrzehnt beschreiben</span></a></li>' for nr, lt in freie)
if len(freie) >= 2:
    ueben_karten += '<li style="--farbe: var(--eosin)"><a href="uebungen/gemischt.html"><span class="titel">Alle Jahrzehnte gemischt</span><span class="info">Welches Jahrzehnt? · Wer gehört wohin?</span></a></li>'
ueben_karten += '<li style="--farbe: var(--tinte)"><a href="kursarbeit/probearbeit.html"><span class="titel">Probearbeit zum Ausdrucken</span><span class="info">30 Minuten · mit Lösung</span></a></li>'
ueben_karten += '<li style="--farbe: var(--malachit)"><a href="kursarbeit/probearbeit-online.html"><span class="titel">Probearbeit online</span><span class="info">Am Gerät bearbeiten · 30 Minuten · mit Punkten</span></a></li>'

seite("index.html", THEMA, f"""
<section class="buehne">
  <div class="huelle">
    <div>
      <p class="unterzeile">Musik · Klasse 9</p>
      <h1>Rock&shy;geschichte</h1>
      <p class="einleitung">Vom Rock ’n’ Roll der 1950er bis zum Streaming-Zeitalter der 2010er: Wie hat sich die Rockmusik entwickelt? Was ist typisch für jedes Jahrzehnt, wer hat sie geprägt, und welche Erfindungen haben sie verändert?</p>
    </div>
    {Z.hero_bild()}
  </div>
</section>
<div class="huelle">
  <section class="bereich" aria-labelledby="lerntexte">
    <h2 id="lerntexte">Sieben Jahrzehnte Rock</h2>
    <p class="hinweis">Jeder Lerntext stellt ein Jahrzehnt vor: die wichtigsten Stilrichtungen und ihre Merkmale, bekannte Musiker*innen und Bands, technische Entwicklungen und Hörtipps. Zu jedem Jahrzehnt kannst du dir einen typischen Schlagzeug-Rhythmus anhören.</p>
    <ul class="kap-liste">{''.join(karten)}</ul>
  </section>
  <section class="bereich" aria-labelledby="ueben">
    <h2 id="ueben">Üben und Probearbeit</h2>
    <p class="hinweis">Zu jedem Jahrzehnt gibt es ein Quiz, eine Aufgabe zum Nennen von Bands und Musiker*innen und eine Schreibübung. Zum Schluss kannst du alle Jahrzehnte gemischt üben und eine Probearbeit schreiben.</p>
    <ul class="ueben-liste">{ueben_karten}</ul>
  </section>
  <section class="bereich" aria-labelledby="ueberblick">
    <h2 id="ueberblick">Überblick: der Stammbaum der Rockmusik</h2>
    {Z.figur("zeitstrahl")}
  </section>
</div>
""", beschreibung="Lerntexte zur Entwicklung der Rockmusik von den 1950ern bis zu den 2010ern: Merkmale, Vertreter*innen und technische Entwicklungen.")
print("fertig:", len(FREI), "Lerntexte freigeschaltet")
