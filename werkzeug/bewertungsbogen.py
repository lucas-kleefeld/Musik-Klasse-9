"""Bewertungsbögen für die Vorträge zu den Jahrzehnten (zum Ankreuzen, je eine A4-Seite).

Aufruf: cd werkzeug && python3 bewertungsbogen.py  ->  ../bewertungsbogen.html
Die Inhalte zum Abhaken stammen aus den Lerntexten (texte.py).
"""
import html
import os

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Pro Jahrzehnt: was man im Vortrag erwarten kann (aus den Lerntexten)
JAHRZEHNTE = [
    {
        "titel": "Die 1950er", "unter": "Rock ’n’ Roll",
        "hintergrund": ["USA nach dem Krieg", "Neue Jugendkultur", "Wurzeln: Rhythm and Blues, Country, Gospel"],
        "stile": ["Rock ’n’ Roll"],
        "begriffe": ["Bluesschema", "Backbeat", "Shuffle", "Besetzung"],
        "leute": ["Sister Rosetta Tharpe", "Chuck Berry", "Little Richard", "Elvis Presley", "Bill Haley & His Comets",
                  "Buddy Holly", "Wanda Jackson", "Jerry Lee Lewis"],
        "technik": ["Single-Schallplatte", "E-Gitarre mit Massivkorpus", "Jukebox", "E-Bass", "Transistorradio", "Fernsehen"],
    },
    {
        "titel": "Die 1960er", "unter": "Beat, Folk-Rock und Psychedelic Rock",
        "hintergrund": ["„British Invasion“", "Protest und Hippie-Bewegung", "Woodstock-Festival"],
        "stile": ["Beat", "Folk-Rock", "Psychedelic Rock"],
        "begriffe": ["Riff", "Langspielplatte (LP)", "Konzeptalbum", "Tonstudio als Instrument"],
        "leute": ["The Beatles", "The Rolling Stones", "The Who", "The Kinks", "Bob Dylan", "The Beach Boys",
                  "Jimi Hendrix", "Janis Joplin", "Grace Slick", "The Doors", "Rock in Deutschland"],
        "technik": ["Verzerrer (Fuzz-Pedal)", "Röhrenverstärker", "Mehrspuraufnahme", "Moog-Synthesizer", "Wah-Wah-Pedal", "Große Festivals"],
    },
    {
        "titel": "Die 1970er", "unter": "Hard Rock, Heavy Metal, Prog, Glam und Punk",
        "hintergrund": ["Stile entfernen sich voneinander", "Große Shows und Stadionkonzerte", "Punk als Gegenbewegung"],
        "stile": ["Hard Rock", "Heavy Metal", "Progressive Rock", "Glam Rock", "Punk", "Krautrock / Deutschrock"],
        "begriffe": ["Gitarrenriff", "Gitarrensolo", "Synthesizer / Keyboards", "Sozialkritische Texte"],
        "leute": ["Led Zeppelin", "Black Sabbath", "Pink Floyd", "Queen", "David Bowie", "Suzi Quatro", "Heart",
                  "Patti Smith", "Ramones", "Sex Pistols", "Rock in Deutschland"],
        "technik": ["Musikkassette", "Minimoog", "Studios mit 16 und 24 Spuren", "Stadionkonzerte", "Walkman"],
    },
    {
        "titel": "Die 1980er", "unter": "New Wave, Metal und Neue Deutsche Welle",
        "hintergrund": ["Musikvideo und Aussehen werden wichtig", "Benefizkonzert Live Aid 1985"],
        "stile": ["New Wave", "Heavy Metal / Thrash Metal", "Hair Metal / Stadionrock", "Neue Deutsche Welle"],
        "begriffe": ["Gated Reverb", "Power-Ballade", "Drumcomputer", "Virtuose Gitarrensoli"],
        "leute": ["The Police", "Blondie", "Joan Jett", "Pat Benatar", "U2", "Bruce Springsteen", "Metallica",
                  "Bon Jovi", "Nena", "Herbert Grönemeyer"],
        "technik": ["Walkman", "Drumcomputer und Sampler", "MTV und Musikvideo", "CD", "MIDI", "Digitale Synthesizer"],
    },
    {
        "titel": "Die 1990er", "unter": "Grunge, Britpop und Crossover",
        "hintergrund": ["Grunge aus Seattle", "Gegenbewegung zum glatten 80er-Rock", "Beginn des Internets"],
        "stile": ["Grunge", "Alternative / Indie", "Britpop", "Crossover / Nu Metal", "Pop-Punk / Riot Grrrl"],
        "begriffe": ["Laut-leise-Prinzip", "Unplugged", "Crossover"],
        "leute": ["Nirvana", "Pearl Jam", "Red Hot Chili Peppers", "Radiohead", "Oasis", "Green Day",
                  "Alanis Morissette", "The Cranberries", "Rage Against the Machine", "Courtney Love",
                  "Rammstein", "Guano Apes", "Die Ärzte", "Die Toten Hosen"],
        "technik": ["Musik am Computer", "MP3-Format", "Internet", "CD-Brenner", "Napster"],
    },
    {
        "titel": "Die 2000er", "unter": "Garage-Rock, Emo und Rock im Internet",
        "hintergrund": ["Rückkehr zum rohen Gitarrenrock", "Rock verliert in den Charts an Bedeutung"],
        "stile": ["Garage-Rock-Revival / Indie-Rock", "Nu Metal / Alternative Metal", "Pop-Punk / Emo", "Stadionrock"],
        "begriffe": ["Four-on-the-floor", "Stilmischung", "Emo"],
        "leute": ["The Strokes", "The White Stripes", "Yeah Yeah Yeahs", "Arctic Monkeys", "Linkin Park", "Evanescence",
                  "Avril Lavigne", "Paramore", "Green Day", "Muse", "Wir sind Helden", "Juli", "Silbermond",
                  "Tokio Hotel", "Sportfreunde Stiller"],
        "technik": ["Aufnehmen am Laptop", "MP3-Player / iPod", "Musik zum Herunterladen", "MySpace", "YouTube",
                    "Musik-Videospiele", "Smartphone", "Streaming"],
    },
    {
        "titel": "Die 2010er", "unter": "Rock im Zeitalter von Streaming",
        "hintergrund": ["Streaming setzt sich durch", "Rock mischt sich mit Pop und Elektronik"],
        "stile": ["Pop-Rock / Stadionrock", "Indie / Retro-Psychedelic", "Blues- und Retro-Rock", "Metal"],
        "begriffe": ["Retro", "Stampfen und Klatschen", "Kleine Besetzungen", "Persönliche Texte"],
        "leute": ["Imagine Dragons", "Twenty One Pilots", "Arctic Monkeys", "Tame Impala", "The Black Keys",
                  "Royal Blood", "Paramore", "St. Vincent", "Wolf Alice", "Ghost", "Die Toten Hosen", "Kraftklub",
                  "AnnenMayKantereit", "Jennifer Rostock", "Rammstein"],
        "technik": ["Streaming", "Playlists und Algorithmen", "Soziale Medien", "Crowdfunding",
                    "Comeback der Schallplatte", "Digitale Gitarrenverstärker"],
    },
]

# Kriterien wie im Arbeitsauftrag
KRITERIEN = [
    ("Inhalt", [
        "Geschichtlicher Hintergrund kurz beschrieben",
        "Wichtigste Stilrichtungen und ihre Merkmale vorgestellt",
        "Wichtige Musiker*innen und Bands genannt",
        "Technische Entwicklungen erklärt",
        "Fachbegriffe verwendet und erklärt",
    ]),
    ("Folien", [
        "Titelfolie und Gliederung",
        "Wenige Stichpunkte pro Folie",
        "Gut lesbare Schrift, passende Bilder",
        "Quellenfolie am Ende",
    ]),
    ("Vortrag", [
        "Frei gesprochen, nicht abgelesen",
        "Laut und deutlich, Blickkontakt",
        "Gegliedert in Einleitung, Hauptteil, Schluss",
        "Höchstens 15 Minuten",
    ]),
    ("Hörbeispiele", [
        "Mindestens zwei kurze Hörbeispiele",
        "Titel, Interpret*in und Jahr genannt",
        "Hörbare Merkmale erklärt",
    ]),
    ("Quellen", [
        "Mindestens drei Quellen, vollständig angegeben",
        "In eigenen Worten formuliert",
    ]),
]
MAX = sum(len(r) for _, r in KRITERIEN) * 3
e = html.escape


def haken(liste):
    return "".join(f'<span class="hk">☐ {e(x)}</span>' for x in liste)


def bogen(j):
    zeilen = ""
    for gruppe, reihen in KRITERIEN:
        zeilen += f'<tr class="gr"><th colspan="5">{gruppe}</th></tr>'
        for r in reihen:
            zeilen += f'<tr><td>{e(r)}</td><td>☐</td><td>☐</td><td>☐</td><td>☐</td></tr>'
    return f"""
<section class="bogen">
  <header>
    <div>
      <p class="ober">Bewertungsbogen · Vortrag Rockgeschichte</p>
      <h1>{e(j["titel"])} <span>{e(j["unter"])}</span></h1>
    </div>
    <div class="felder">
      <p>Name: <span class="ln w1"></span></p>
      <p>Klasse: <span class="ln w6"></span></p>
      <p>Datum: <span class="ln w3"></span> Dauer: <span class="ln w4"></span> Min.</p>
    </div>
  </header>

  <div class="abhaken">
    <p class="kopf">Genannt? <small>(zum Abhaken während des Vortrags)</small></p>
    <div class="spalten">
      <div><h3>Hintergrund</h3>{haken(j["hintergrund"])}</div>
      <div><h3>Stilrichtungen</h3>{haken(j["stile"])}</div>
      <div><h3>Fachbegriffe / Merkmale</h3>{haken(j["begriffe"])}</div>
      <div><h3>Technik</h3>{haken(j["technik"])}</div>
      <div class="breit"><h3>Musiker*innen und Bands</h3>{haken(j["leute"])}</div>
    </div>
  </div>

  <table class="bew">
    <tr><th></th><th>voll erfüllt<br><small>3</small></th><th>weitgehend<br><small>2</small></th><th>teilweise<br><small>1</small></th><th>nicht<br><small>0</small></th></tr>
    {zeilen}
  </table>

  <div class="fuss">
    <div class="summe"><p>Punkte: <span class="ln w5"></span> / {MAX}</p><p>Note: <span class="ln w5"></span></p></div>
    <div class="bem"><p>Bemerkungen:</p><span class="zl"></span><span class="zl"></span><span class="zl"></span></div>
  </div>
</section>"""


SEITE = """<!doctype html>
<html lang="de"><head><meta charset="utf-8">
<meta name="robots" content="noindex">
<title>Bewertungsbögen Vorträge Rockgeschichte</title>
<style>
@font-face {{ font-family: "Atkinson"; src: url(assets/fonts/AtkinsonHyperlegible-Regular.woff2); }}
@font-face {{ font-family: "Atkinson"; src: url(assets/fonts/AtkinsonHyperlegible-Bold.woff2); font-weight: 700; }}
@font-face {{ font-family: "Bricolage"; src: url(assets/fonts/BricolageGrotesque-ExtraBold.woff); font-weight: 800; }}
@page {{ size: A4; margin: 11mm 12mm; }}
* {{ box-sizing: border-box; }}
body {{ font-family: "Atkinson", Arial, sans-serif; color: #1d1b2e; margin: 0; background: #e9e6df; }}
.hinweis {{ max-width: 186mm; margin: 6mm auto; font-size: 11pt; }}
.hinweis button {{ font: inherit; padding: 2mm 5mm; border-radius: 2mm; border: 1px solid #1d1b2e; background: #fff; cursor: pointer; }}
.bogen {{ width: 186mm; margin: 6mm auto; background: #fff; padding: 6mm; font-size: 9.5pt; break-after: page; }}
.bogen:last-of-type {{ break-after: auto; }}
header {{ display: flex; justify-content: space-between; gap: 6mm; border-bottom: 2.5px solid #1d1b2e; padding-bottom: 2.5mm; }}
.ober {{ margin: 0; font-size: 8.5pt; color: #8a4b12; letter-spacing: .03em; text-transform: uppercase; font-weight: 700; }}
h1 {{ font-family: "Bricolage", Arial, sans-serif; font-weight: 800; font-size: 22pt; margin: 1mm 0 0; line-height: 1.05; }}
h1 span {{ display: block; font-family: "Atkinson", Arial, sans-serif; font-size: 10.5pt; font-weight: 400; color: #555; margin-top: 1mm; }}
.felder {{ flex: none; width: 78mm; }}
.felder p {{ margin: 0 0 2.2mm; white-space: nowrap; }}
.ln {{ display: inline-block; border-bottom: 1px solid #1d1b2e; height: 4mm; vertical-align: bottom; }}
.w1 {{ width: 66mm; }} .w6 {{ width: 64mm; }} .w2 {{ width: 78mm; }} .w3 {{ width: 26mm; }} .w4 {{ width: 12mm; }} .w5 {{ width: 18mm; }}
.abhaken {{ margin: 3mm 0; background: #f6f3ec; border-radius: 2mm; padding: 2.5mm 3mm; }}
.kopf {{ margin: 0 0 1.5mm; font-weight: 700; }}
.kopf small {{ font-weight: 400; color: #555; }}
.spalten {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 1.5mm 4mm; }}
.spalten .breit {{ grid-column: 1 / -1; }}
.spalten h3 {{ font-size: 8.5pt; margin: 0 0 .8mm; color: #8a4b12; text-transform: uppercase; letter-spacing: .03em; }}
.hk {{ display: block; font-size: 8.8pt; line-height: 1.35; }}
.breit .hk {{ display: inline-block; margin-right: 4mm; }}
.bew {{ width: 100%; border-collapse: collapse; }}
.bew th, .bew td {{ border: 1px solid #b9b4a8; padding: .9mm 2mm; }}
.bew tr:first-child th {{ font-size: 8pt; line-height: 1.15; font-weight: 700; background: #1d1b2e; color: #fff; border-color: #1d1b2e; }}
.bew tr:first-child th small {{ font-weight: 400; opacity: .8; }}
.bew td:not(:first-child), .bew th:not(:first-child) {{ width: 19mm; text-align: center; }}
.bew td:not(:first-child) {{ font-size: 11pt; line-height: 1; }}
.bew .gr th {{ background: #f0dcc2; text-align: left; font-size: 8.8pt; padding: .6mm 2mm; }}
.fuss {{ display: flex; gap: 6mm; margin-top: 3.5mm; }}
.summe {{ flex: none; width: 52mm; border: 1.5px solid #1d1b2e; border-radius: 2mm; padding: 2.5mm 3mm; }}
.summe p {{ margin: 0 0 3mm; font-weight: 700; }}
.summe p:last-child {{ margin: 0; }}
.bem {{ flex: 1; }}
.bem p {{ margin: 0; font-weight: 700; }}
.zl {{ display: block; border-bottom: 1px solid #b9b4a8; height: 6.5mm; }}
@media print {{
  body {{ background: #fff; }}
  .hinweis {{ display: none; }}
  .bogen {{ margin: 0; padding: 0; width: auto; }}
}}
</style></head>
<body>
<div class="hinweis"><p><b>Bewertungsbögen für die Vorträge</b> (für Lehrkräfte). Ein Bogen pro Jahrzehnt, je eine A4-Seite.
Oben hakst du ab, was genannt wird, unten bewertest du die Kriterien aus dem Arbeitsauftrag mit 0 bis 3 Punkten.</p>
<p><button onclick="window.print()">Alle Bögen drucken</button></p></div>
{boegen}
</body></html>"""

if __name__ == "__main__":
    ziel = os.path.join(REPO, "bewertungsbogen.html")
    with open(ziel, "w", encoding="utf-8") as f:
        f.write(SEITE.format(boegen="".join(bogen(j) for j in JAHRZEHNTE)))
    print("geschrieben:", ziel, "max. Punkte:", MAX)
