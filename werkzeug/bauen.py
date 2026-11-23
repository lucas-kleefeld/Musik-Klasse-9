"""Erzeugt alle Seiten der Website. Aufruf: python3 bauen.py (im Ordner werkzeug)."""
import html, json, os, re, shutil
import zeichnungen as Z
from texte import LERNTEXTE, BEATS

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "Musik Klasse 9"
THEMA = "Rockgeschichte"

with open(os.path.join(REPO, "freigabe.json"), encoding="utf-8") as f:
    _frei = json.load(f)
FREI = {int(k.split()[-1]) for k, v in _frei.items() if k.startswith("Lerntext") and v is True}


def seite(pfad, titel, inhalt, reihe=None, krumen=None, beschreibung="", skripte=()):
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
  <link rel="stylesheet" href="{wurzel}assets/style.css">{skript_html}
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
  <nav class="weiter" aria-label="Navigation">{links[0]}{links[1]}</nav>
</article>"""
    seite(f"lerntexte/{lt['slug']}.html", lt["titel"], inhalt, reihe=nr,
          krumen=[(THEMA, "../index.html"), (lt["titel"].split(":")[0], None)], beschreibung=lt["kurz"], skripte=["assets/rock.js"])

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
  <section class="bereich" aria-labelledby="ueberblick">
    <h2 id="ueberblick">Überblick: der Stammbaum der Rockmusik</h2>
    {Z.figur("zeitstrahl")}
  </section>
</div>
""", beschreibung="Lerntexte zur Entwicklung der Rockmusik von den 1950ern bis zu den 2010ern: Merkmale, Vertreter*innen und technische Entwicklungen.")
print("fertig:", len(FREI), "Lerntexte freigeschaltet")
