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
<link rel="stylesheet" href="assets/bewertungsbogen.css"></head>
<body>
<div class="hinweis"><p><b>Bewertungsbögen für die Vorträge</b> (für Lehrkräfte). Ein Bogen pro Jahrzehnt, je eine A4-Seite.
Oben hakst du ab, was genannt wird, unten bewertest du die Kriterien aus dem Arbeitsauftrag mit 0 bis 3 Punkten.</p>
<p><button onclick="window.print()">Alle Bögen drucken</button></p></div>
{boegen}
</body></html>"""

LEHRER = """<!doctype html>
<html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Vorträge bewerten · Musik 9</title>
<link rel="stylesheet" href="assets/bewertungsbogen.css">
<link rel="stylesheet" href="assets/bewertung.css">
</head>
<body class="lk">
<main id="app"></main>
<div id="druck"></div>
<script>window.BEW = {daten};</script>
<script src="assets/bewertung.js"></script>
</body></html>"""

if __name__ == "__main__":
    import json
    ziel = os.path.join(REPO, "bewertungsbogen.html")
    with open(ziel, "w", encoding="utf-8") as f:
        f.write(SEITE.format(boegen="".join(bogen(j) for j in JAHRZEHNTE)))
    daten = json.dumps({"jahrzehnte": JAHRZEHNTE, "kriterien": KRITERIEN, "max": MAX}, ensure_ascii=False)
    with open(os.path.join(REPO, "bewertung.html"), "w", encoding="utf-8") as f:
        f.write(LEHRER.replace("{daten}", daten))
    print("geschrieben:", ziel, "und bewertung.html, max. Punkte:", MAX)
