"""Probearbeit Rockgeschichte (30 Minuten, 30 Punkte) zum Ausdrucken, mit Lösung und Erwartungshorizont."""
import html

E = html.escape

SC = [  # (Frage, Optionen, Index richtig)
    ("In welchem Land entstand der Rock ’n’ Roll?", ["in den USA", "in England", "in Deutschland", "in Kanada"], 0),
    ("Was ist der Backbeat?", ["die Betonung der Zählzeiten 2 und 4", "hüpfende Achtel: lang, kurz, lang, kurz", "ein Schema aus 12 Takten", "ein langes Schlagzeugsolo"], 0),
    ("Aus welcher Stadt kamen die Beatles?", ["London", "Liverpool", "Hamburg", "Seattle"], 1),
    ("Wofür stand die Hippie-Bewegung der 1960er?", ["„Do it yourself“", "Glitzer und Show", "Frieden, Liebe und Freiheit („Flower Power“)", "Wut auf die großen Rockstars"], 2),
    ("Welche Stilrichtung der 1970er ist absichtlich kurz, schnell und einfach?", ["Progressive Rock", "Punk", "Glam Rock", "Psychedelic Rock"], 1),
    ("Welche deutsche Band wurde mit Synthesizern und Drumcomputern zum Vorbild der elektronischen Musik?", ["Scorpions", "Die Ärzte", "Rammstein", "Kraftwerk"], 3),
    ("Was veränderte der Musiksender MTV ab 1981?", ["Songs beginnen schneller (wegen Streaming).", "Aussehen und Musikvideo werden fast so wichtig wie der Song.", "Bands spielen nur noch akustisch.", "Im Radio läuft nur noch deutsche Musik."], 1),
    ("Welcher Stil der 1980er verbindet harte Gitarren mit eingängigen Refrains und toupierten Haaren?", ["Grunge", "Krautrock", "Hair Metal", "Emo"], 2),
    ("Welche Band machte den Grunge weltweit bekannt?", ["Nirvana", "Oasis", "Bon Jovi", "Queen"], 0),
    ("Was ermöglichte das MP3-Format ab 1995?", ["Musik auf Kassette aufnehmen", "Gitarren digital verzerren", "Musikdateien klein genug für das Internet machen", "Musikvideos im Fernsehen zeigen"], 2),
    ("Was ist typisch für den Indie-Rock der 2000er (z. B. Franz Ferdinand)?", ["tanzbarer Gitarrenrock mit geradem Rhythmus", "Rap-Gesang und DJ-Effekte", "sehr lange Stücke mit Orchester", "leise Strophen, laute Refrains"], 0),
    ("Wie hören die meisten Menschen in den 2010ern Musik?", ["mit dem Walkman", "über Streamingdienste", "von Kassette", "über die Jukebox"], 1),
]

NENNEN = ["1960er", "1970er", "1990er", "2010er"]
NENNEN_BEISPIELE = {
    "1960er": "The Beatles, The Rolling Stones, The Who, The Kinks, Bob Dylan, The Beach Boys, Jimi Hendrix, Janis Joplin, Jefferson Airplane (Grace Slick), The Doors, The Rattles, The Lords",
    "1970er": "Led Zeppelin, Deep Purple, AC/DC, Black Sabbath, Pink Floyd, Genesis, Queen, David Bowie, Suzi Quatro, Heart, Patti Smith, Ramones, Sex Pistols, The Clash, Kraftwerk, Can, Udo Lindenberg, Scorpions, Nina Hagen",
    "1990er": "Nirvana, Pearl Jam, Soundgarden, R.E.M., Radiohead, Red Hot Chili Peppers, Oasis, Blur, Rage Against the Machine, Korn, Green Day, Alanis Morissette, The Cranberries, Rammstein, Guano Apes, Die Ärzte, Die Toten Hosen",
    "2010er": "Imagine Dragons, Twenty One Pilots, Coldplay, Arctic Monkeys, Tame Impala, The Black Keys, Royal Blood, Greta Van Fleet, Ghost, Paramore, St. Vincent, Wolf Alice, Die Toten Hosen, Kraftklub, AnnenMayKantereit",
}

ERWARTUNG = [  # (Kriterium, Punkte, 1950er, 1980er)
    ("Zeit, Ort und Hintergrund", 2,
     "Mitte der 1950er in den USA; nach dem Krieg Wohlstand, Jugendliche haben Taschengeld und Freizeit; eigene Jugendkultur (Mode, Tanz), Erwachsene empört; Rassentrennung, Musik von Schwarzen und Weißen kommt zusammen",
     "MTV ab 1981: Musikvideo und Aussehen werden wichtig; Rock wird bunt und elektronisch; Benefizkonzert Live Aid 1985"),
    ("Stilrichtung(en)", 2,
     "Rock ’n’ Roll; entstanden aus Rhythm and Blues, Country und Gospel",
     "mindestens zwei von: New Wave, Neue Deutsche Welle, Heavy/Thrash Metal, Hair Metal, Stadionrock"),
    ("Musikalische Merkmale", 2,
     "mindestens zwei von: 12-taktiges Bluesschema, Backbeat auf 2 und 4, Shuffle, Besetzung E-Gitarre/Bass/Schlagzeug/Gesang (Klavier, Saxofon), kurze schnelle Songs, Themen aus dem Leben der Jugendlichen",
     "mindestens zwei von: Synthesizer und Drumcomputer, glatter halliger Klang (Gated Reverb), Power-Balladen, schnelle virtuose Soli, deutsche Texte in der NDW"),
    ("Bands oder Musiker*innen", 1,
     "z. B. Elvis Presley, Chuck Berry, Little Richard, Bill Haley, Buddy Holly, Wanda Jackson, Sister Rosetta Tharpe, Peter Kraus",
     "z. B. The Police, Blondie, Metallica, Bon Jovi, U2, Bruce Springsteen, Nena, Herbert Grönemeyer, Joan Jett"),
    ("Technische Entwicklungen", 2,
     "mindestens zwei von: Single, E-Gitarre mit Massivkorpus, E-Bass, Jukebox, Transistorradio, Fernsehen",
     "mindestens zwei von: MTV/Musikvideo, CD, Drumcomputer und Sampler, MIDI, digitaler Synthesizer, Walkman als Massenprodukt"),
    ("Darstellung", 1,
     "zusammenhängender Text in ganzen Sätzen, Fachbegriffe richtig verwendet",
     "zusammenhängender Text in ganzen Sätzen, Fachbegriffe richtig verwendet"),
]

CSS = """
.spalte.breit-druck { width: min(100% - 32px, 56rem); }
.pa-blatt { --pa-rand: #2b2b2b; color: #1c1c1c; font-size: 1rem; }
.pa-blatt h1 { font-size: 1.6rem; margin: 0.2rem 0 0.1rem; }
.pa-kopf { border: 2px solid var(--pa-rand); border-radius: 10px; padding: 0.7rem 1rem; display: grid; grid-template-columns: 1fr auto; grid-template-areas: "titel felder" "info punkte"; gap: 0.3rem 1.5rem; align-items: end; }
.pa-kopf > div:first-child { grid-area: titel; }
.pa-kopf .pa-felder { grid-area: felder; }
.pa-kopf .info { grid-area: info; }
.pa-kopf .pa-punkte { grid-area: punkte; }
.pa-loes .pa-kopf { grid-template-areas: "titel punkte" "info punkte"; }
.pa-kopf .unter { font-family: var(--schrift-hand); font-size: 1.3rem; color: var(--farbe); margin: 0; }
.pa-kopf .info { margin: 0.2rem 0 0; font-size: 0.92rem; align-self: end; }
.pa-felder { display: grid; gap: 0.35rem; font-size: 0.95rem; }
.pa-felder span { display: inline-block; min-width: 10rem; border-bottom: 1px solid #555; }
.pa-punkte { border-collapse: collapse; margin: 0; font-size: 0.85rem; width: auto !important; justify-self: end; }
.pa-punkte th, .pa-punkte td { border: 1px solid #777; padding: 0.1rem 0.5rem; text-align: center; min-width: 2.4rem; }
.pa-aufgabe { margin: 1.1rem 0 0; }
.pa-aufgabe > h2 { display: flex; justify-content: space-between; font-size: 1.12rem; margin: 0 0 0.25rem; padding-bottom: 0.15rem; border-bottom: 2px solid var(--pa-rand); }
.pa-aufgabe > h2 small { font-family: var(--schrift-text); font-weight: 700; font-size: 0.9rem; }
.pa-aufgabe > p { margin: 0.2rem 0 0.5rem; font-size: 0.95rem; }
.pa-sc { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: 1fr 1fr; gap: 0.55rem 1.6rem; counter-reset: sc; }
.pa-sc > li { counter-increment: sc; break-inside: avoid; font-size: 0.9rem; line-height: 1.3; }
.pa-sc .fr { font-weight: 700; display: block; margin-bottom: 0.15rem; }
.pa-sc .fr::before { content: counter(sc) ". "; }
.pa-sc ul { list-style: none; margin: 0; padding: 0; display: grid; gap: 0; }
.pa-sc li li::before { content: "☐ "; font-size: 1.05em; }
.pa-sc li li.ok { font-weight: 700; }
.pa-sc li li.ok::before { content: "☒ "; }
.pa-nennen { display: grid; grid-template-columns: repeat(4, 1fr); gap: 0.6rem 1.2rem; }
.pa-nennen .jz { font-weight: 700; font-size: 0.95rem; margin: 0 0 0.1rem; }
.pa-linie { border-bottom: 1px solid #666; height: 1.9rem; }
.pa-wahl { display: flex; gap: 2.5rem; font-weight: 700; font-size: 1.05rem; margin: 0.3rem 0 0.4rem; }
.pa-hinweis { font-size: 0.9rem; margin: 0.2rem 0 0.4rem; padding: 0.45rem 0.7rem; border: 1px dashed #888; border-radius: 8px; }
.pa-hinweis ul { margin: 0.2rem 0 0; padding-left: 1.2rem; }
.pa-zeilen .pa-linie { height: 2.05rem; }
.pa-loes { font-size: 0.92rem; }
.pa-loes table { width: 100%; border-collapse: collapse; margin-top: 0.3rem; }
.pa-loes th, .pa-loes td { border: 1px solid #888; padding: 0.3rem 0.45rem; vertical-align: top; text-align: left; }
.pa-loes th { background: #f1ece2; }
.pa-loes td.p { text-align: center; white-space: nowrap; width: 1.6rem; }
.pa-loes td:first-child { width: 6.8rem; }
.pa-druck { margin: 1rem 0 1.4rem; display: flex; gap: 0.8rem; flex-wrap: wrap; }
.pa-seite2 { break-before: page; }
@media print {
  @page { size: A4; margin: 10mm 13mm; }
  body { font-size: 10.5pt; }
  .spalte.breit-druck { width: auto; margin: 0; }
  main { padding: 0 !important; margin: 0 !important; }
  .pa-sc { gap: 0.25rem 1.2rem; }
  .pa-loes { font-size: 9pt; }
  .pa-loes th, .pa-loes td { padding: 0.15rem 0.35rem; line-height: 1.3; }
  .pa-kopf { padding: 0.5rem 0.9rem; }
  .pa-sc > li { font-size: 9.4pt; line-height: 1.22; }
  .pa-aufgabe { margin-top: 0.55rem; }
  .pa-linie { height: 1.5rem; }
  .pa-zeilen .pa-linie { height: 2.05rem; }
  .pa-druck { display: none !important; }
  .pa-loes th { background: #eee; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
}
"""


def kopf(titel, loesung=False):
    punkte = "<tr><th>Aufgabe</th><th>1</th><th>2</th><th>3</th><th>Σ</th></tr><tr><td>max.</td><td>12</td><td>8</td><td>10</td><td>30</td></tr>" + \
             ("" if loesung else "<tr><td>erreicht</td><td></td><td></td><td></td><td></td></tr>")
    felder = "" if loesung else '<div class="pa-felder"><div>Name: <span></span></div><div>Datum: <span></span></div></div>'
    return f"""<header class="pa-kopf">
  <div><p class="unter">Musik Klasse 9 · Rockgeschichte</p><h1>{titel}</h1></div>
  {felder}
  <p class="info"><b>30 Minuten</b> · keine Hilfsmittel · <b>30 Punkte</b></p>
  <table class="pa-punkte">{punkte}</table>
</header>"""


def sc_html(loesung):
    teile = []
    for frage, opts, ok in SC:
        li = "".join(f'<li{" class=ok" if loesung and i == ok else ""}>{E(o)}</li>' for i, o in enumerate(opts))
        teile.append(f'<li><span class="fr">{E(frage)}</span><ul>{li}</ul></li>')
    return f'<ol class="pa-sc">{"".join(teile)}</ol>'


def aufgaben():
    nennen = "".join(f'<div><p class="jz">Die {j}</p><div class="pa-linie"></div><div class="pa-linie"></div></div>' for j in NENNEN)
    zeilen = '<div class="pa-zeilen">' + '<div class="pa-linie"></div>' * 22 + '</div>'
    return f"""<div class="pa-blatt">
{kopf("Probearbeit")}
<section class="pa-aufgabe">
  <h2>Aufgabe 1: Wissen zu den Jahrzehnten <small>/ 12 P.</small></h2>
  <p>Kreuze an. Es ist immer genau eine Antwort richtig. (je 1 Punkt)</p>
  {sc_html(False)}
</section>
<section class="pa-aufgabe">
  <h2>Aufgabe 2: Bands und Musiker*innen <small>/ 8 P.</small></h2>
  <p>Nenne zu jedem Jahrzehnt zwei Bands oder Musiker*innen. (je 1 Punkt)</p>
  <div class="pa-nennen">{nennen}</div>
</section>
<section class="pa-aufgabe pa-seite2">
  <h2>Aufgabe 3: Ein Jahrzehnt beschreiben <small>/ 10 P.</small></h2>
  <p>Wähle <b>eines</b> der beiden Jahrzehnte und kreuze es an. Beschreibe es in einem zusammenhängenden Text (etwa 8 bis 10 Sätze).</p>
  <div class="pa-wahl"><span>☐ die 1950er</span><span>☐ die 1980er</span></div>
  <div class="pa-hinweis">Gehe dabei auf diese Punkte ein:
    <ul><li>Zeit, Ort und Hintergrund (Was war in der Gesellschaft los?)</li>
    <li>Stilrichtung(en) und mindestens zwei musikalische Merkmale</li>
    <li>mindestens eine Band oder ein*e Musiker*in</li>
    <li>mindestens zwei technische Entwicklungen</li></ul>
    Verwende Fachbegriffe.</div>
  {zeilen}
</section>
</div>"""


def loesung():
    nennen = "".join(f"<tr><td><b>Die {j}</b></td><td>{E(', '.join(NENNEN_BEISPIELE[j].split(', ')[:10]))} u. a.</td></tr>" for j in NENNEN)
    erw = "".join(f'<tr><td><b>{E(k)}</b></td><td class="p">{p}</td><td>{E(a)}</td><td>{E(b)}</td></tr>' for k, p, a, b in ERWARTUNG)
    return f"""<div class="pa-blatt pa-loes">
{kopf("Probearbeit: Lösung", loesung=True)}
<section class="pa-aufgabe">
  <h2>Aufgabe 1 <small>12 P.</small></h2>
  {sc_html(True)}
</section>
<section class="pa-aufgabe pa-seite2">
  <h2>Aufgabe 2 <small>8 P.</small></h2>
  <p>Je richtig zugeordnetem Namen 1 Punkt. Kleine Schreibfehler werden nicht abgezogen, wenn der Name eindeutig erkennbar ist. Beispiele aus den Lerntexten (alle dort genannten Namen zählen):</p>
  <table>{nennen}</table>
</section>
<section class="pa-aufgabe">
  <h2>Aufgabe 3: Erwartungshorizont <small>10 P.</small></h2>
  <table><tr><th>Kriterium</th><th>P.</th><th>Die 1950er</th><th>Die 1980er</th></tr>{erw}</table>
</section>
</div>"""
