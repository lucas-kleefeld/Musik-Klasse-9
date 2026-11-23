"""Lerntexte: Entwicklung der Rockmusik von den 1950ern bis zu den 2000ern."""


def stil(titel, zeit, inhalt):
    return f'<section class="stil"><h3>{titel}</h3><p class="zeit">{zeit}</p>{inhalt}</section>'


def leute(*eintraege):
    """eintraege: (Name, Beschreibung)"""
    return '<ul class="steckbriefe">' + "".join(f"<li><strong>{n}</strong><span>{b}</span></li>" for n, b in eintraege) + "</ul>"


def technik(*eintraege):
    """eintraege: (Jahr, Titel, Text), werden nach Jahr sortiert"""
    import re
    eintraege = sorted(eintraege, key=lambda e: int(re.search(r"\d{4}", e[0]).group()))
    return '<ul class="technik">' + "".join(f'<li><span class="jahr">{j}</span><div><strong>{t}</strong>{x}</div></li>' for j, t, x in eintraege) + "</ul>"


def hoeren(*eintraege):
    """eintraege: (Interpret*in, Titel, Jahr)"""
    return ('<ul class="hoertipps">' + "".join(f'<li>{i}: <em>{t}</em> <span class="jahr">({j})</span></li>' for i, t, j in eintraege) + "</ul>")


HOER_HINWEIS = '<p class="legende">Die Hörtipps findest du zum Beispiel in der Bibliothek, im Unterricht oder bei einem Streamingdienst. Diese Seite spielt selbst keine Aufnahmen ab.</p>'


LERNTEXTE = [
# ===================================================================== 1950er
{
"jahrzehnt": "1950",
"slug": "01-die-1950er",
"titel": "Die 1950er: Rock ’n’ Roll",
"kurz": "Die Geburt der Rockmusik aus Rhythm and Blues, Country und Gospel.",
"inhalt": f"""
<p class="lead">Mitte der 1950er-Jahre hören Jugendliche in den USA eine Musik, die ihre Eltern entsetzt: laut, schnell, zum Tanzen gemacht. Der Rock ’n’ Roll ist geboren, und mit ihm die Jugendkultur, wie wir sie heute kennen.</p>

<h2>Woher kommt der Rock ’n’ Roll?</h2>
<p>Rock ’n’ Roll ist keine ganz neue Erfindung. Er verbindet Musikstile, die es in den USA schon lange gab:</p>
<ul>
  <li><strong>Rhythm and Blues:</strong> die Tanzmusik der Afroamerikanerinnen und Afroamerikaner, mit Blues-Harmonien und kräftigem Rhythmus.</li>
  <li><strong>Country:</strong> die Musik der weißen Landbevölkerung im Süden, oft mit Gitarre gespielt.</li>
  <li><strong>Gospel:</strong> mitreißende Kirchenmusik mit Ruf und Antwort zwischen Vorsänger*in und Chor.</li>
</ul>
<p>In den USA herrschte damals noch <span class="fachwort">Rassentrennung</span>. Schwarze und weiße Menschen gingen auf getrennte Schulen, und es gab getrennte Radiosender und Hitparaden. Der Rock ’n’ Roll brachte die Musik beider Gruppen zusammen. Radiomoderatoren wie Alan Freed spielten Rhythm and Blues auch für weiße Jugendliche und machten den Begriff „Rock ’n’ Roll“ bekannt.</p>

<h2>Musikalische Merkmale</h2>
<ul>
  <li><strong>Bluesschema:</strong> Viele Songs folgen dem <span class="fachwort">12-taktigen Bluesschema</span> mit nur drei Akkorden: Tonika (I), Subdominante (IV) und Dominante (V).</li>
  <li><strong>Backbeat:</strong> Das Schlagzeug betont die Zählzeiten 2 und 4. So entsteht der typische Schwung zum Tanzen.</li>
  <li><strong>Shuffle:</strong> Die Achtelnoten werden oft nicht gleichmäßig gespielt, sondern „hüpfend“: lang, kurz, lang, kurz.</li>
  <li><strong>Besetzung:</strong> Gesang, E-Gitarre, Kontrabass oder E-Bass, Schlagzeug, oft auch Klavier und Saxofon.</li>
  <li><strong>Songs:</strong> kurz (meist zwei bis drei Minuten), schnelles Tempo, Gitarrensoli und wildes Klavierspiel.</li>
  <li><strong>Themen:</strong> Liebe, Tanzen, Autos, Schule und Freizeit, also das Leben der Jugendlichen.</li>
</ul>
<!--FIG:bluesschema-->
<!--FIG:backbeat-->
<!--BEAT:1950-->

<h2>Eine neue Jugendkultur</h2>
<p>Nach dem Zweiten Weltkrieg ging es vielen Familien in den USA wirtschaftlich besser. Jugendliche hatten zum ersten Mal eigenes Taschengeld und Freizeit. Sie kauften Schallplatten, gingen tanzen und kleideten sich anders als ihre Eltern: Jeans, Lederjacke, Petticoat, Haartolle. Viele Erwachsene hielten den Rock ’n’ Roll für gefährlich und unanständig, vor allem wegen der Tanzbewegungen. Gerade das machte ihn für Jugendliche so reizvoll.</p>
<p>Auch in Deutschland wurde der Rock ’n’ Roll Ende der 1950er-Jahre beliebt. Jugendliche, die ihn hörten, wurden oft abwertend <span class="fachwort">„Halbstarke“</span> genannt. Deutsche Sänger wie Peter Kraus und Ted Herold sangen Rock-’n’-Roll-Lieder auf Deutsch.</p>

<h2>Wichtige Vertreter*innen</h2>
{leute(
 ("Sister Rosetta Tharpe", "Gospelsängerin und Gitarristin. Spielte schon in den 1940ern verzerrte E-Gitarre und gilt als Wegbereiterin des Rock ’n’ Roll."),
 ("Chuck Berry", "Gitarrist, Sänger und Songschreiber. Seine Gitarren-Riffs und Soli haben fast alle späteren Rockgitarrist*innen beeinflusst."),
 ("Little Richard", "Sänger und Pianist mit wildem Klavierspiel, Schreien und auffälligem Auftreten."),
 ("Elvis Presley", "Der erfolgreichste Sänger des Rock ’n’ Roll, genannt „King of Rock ’n’ Roll“. Sein Hüftschwung im Fernsehen sorgte für Empörung."),
 ("Bill Haley &amp; His Comets", "Mit <em>Rock Around the Clock</em> landeten sie einen der ersten weltweiten Rock-’n’-Roll-Hits."),
 ("Buddy Holly", "Schrieb seine Songs selbst und spielte mit seiner Band The Crickets in der Besetzung zwei Gitarren, Bass und Schlagzeug, die später zum Vorbild für viele Rockbands wurde."),
 ("Wanda Jackson", "Eine der ersten Frauen im Rock ’n’ Roll, genannt „Queen of Rockabilly“."),
 ("Jerry Lee Lewis", "Pianist, der im Stehen spielte und die Tasten mit Händen, Füßen und Ellbogen bearbeitete."),
)}

<h2>Technische Entwicklungen</h2>
{technik(
 ("1950", "Die E-Gitarre mit Massivkorpus", "Firmen wie Fender (Telecaster ab 1950, Stratocaster ab 1954) und Gibson (Les Paul ab 1952) bauen E-Gitarren aus massivem Holz. Sie klingen laut, ohne zu pfeifen, und sind leichter herzustellen als hohle Gitarren."),
 ("1951", "Der E-Bass", "Der Fender Precision Bass ersetzt nach und nach den großen Kontrabass. Er ist handlich, laut und genau zu spielen."),
 ("1949", "Die Single-Schallplatte", "Kleine Schallplatten aus Vinyl mit 45 Umdrehungen pro Minute. Auf jede Seite passt ein Song. Singles sind billig, und Jugendliche können sie sich selbst kaufen."),
 ("um 1950", "Die Jukebox", "Musikautomaten in Cafés und Kneipen spielen gegen Münzen die neuesten Singles. Hier hören viele Jugendliche den Rock ’n’ Roll zum ersten Mal."),
 ("1954", "Das Transistorradio", "Kleine, tragbare Radios mit Batterie. Jugendliche können Musik jetzt in ihrem Zimmer oder draußen hören, ohne dass die Eltern mithören."),
 ("ab 1955", "Das Fernsehen", "Auftritte in Fernsehshows machen Stars wie Elvis Presley in kurzer Zeit im ganzen Land bekannt."),
)}

<div class="merke"><strong>Merke</strong>
<p>Der Rock ’n’ Roll entsteht Mitte der 1950er in den USA aus Rhythm and Blues, Country und Gospel. Typisch sind das 12-taktige Bluesschema, der Backbeat auf 2 und 4 und die Besetzung mit E-Gitarre, Bass, Schlagzeug und Gesang. Er ist die erste Musik, die Jugendliche als ihre eigene Musik verstehen. Die E-Gitarre mit Massivkorpus, der E-Bass, die Single und das Transistorradio machen ihn möglich.</p></div>

<h2>Hörtipps</h2>
{hoeren(
 ("Sister Rosetta Tharpe", "Strange Things Happening Every Day", "1944"),
 ("Bill Haley &amp; His Comets", "Rock Around the Clock", "1954"),
 ("Little Richard", "Tutti Frutti", "1955"),
 ("Elvis Presley", "Hound Dog", "1956"),
 ("Wanda Jackson", "Fujiyama Mama", "1957"),
 ("Buddy Holly &amp; The Crickets", "That’ll Be the Day", "1957"),
 ("Jerry Lee Lewis", "Great Balls of Fire", "1957"),
 ("Chuck Berry", "Johnny B. Goode", "1958"),
)}
{HOER_HINWEIS}
"""
},
# ===================================================================== 1960er
{
"jahrzehnt": "1960",
"slug": "02-die-1960er",
"titel": "Die 1960er: Beat, Folk-Rock und Psychedelic Rock",
"kurz": "Britische Bands erobern die Welt, Rockmusik wird politisch und experimentell.",
"inhalt": f"""
<p class="lead">Anfang der 1960er ist der Rock ’n’ Roll in den USA fast verschwunden. Doch in England haben junge Bands genau zugehört. Bald schwappt ihre Musik zurück über den Atlantik, und aus „Rock ’n’ Roll“ wird einfach „Rock“.</p>

<h2>Beat und die „British Invasion“</h2>
{stil("Beat", "ca. 1960 bis 1967", '''
<p>In englischen Hafenstädten wie Liverpool spielen hunderte junge Bands Rock ’n’ Roll und Rhythm and Blues nach. Daraus entsteht der <span class="fachwort">Beat</span>. Die Beatles übten ihr Handwerk ab 1960 in Clubs in Hamburg, zum Beispiel im Star-Club. 1964 treten sie im US-Fernsehen auf und lösen eine riesige Begeisterung aus, die „Beatlemania“. Viele britische Bands werden nun auch in den USA erfolgreich. Das nennt man die <span class="fachwort">British Invasion</span> (britische Invasion).</p>
<ul>
  <li>Die Band ist jetzt der Star, nicht mehr nur der Sänger oder die Sängerin.</li>
  <li>Feste Besetzung: Rhythmusgitarre, Leadgitarre, E-Bass, Schlagzeug.</li>
  <li>Die Bands schreiben ihre Songs selbst.</li>
  <li>Mehrstimmiger Gesang, eingängige Melodien, kurze Songs.</li>
</ul>''')}
<!--FIG:beatband-->
<!--BEAT:1960-->

{stil("Folk-Rock", "ca. 1965 bis 1972", '''
<p>In den USA singen Folk-Musiker*innen mit akustischer Gitarre über Politik: gegen Rassismus, gegen Krieg, für Bürgerrechte. 1965 spielt Bob Dylan beim Newport Folk Festival zum ersten Mal mit E-Gitarre und Band. Viele Folk-Fans sind empört, doch der <span class="fachwort">Folk-Rock</span> ist geboren: Rockmusik mit nachdenklichen, politischen Texten.</p>''')}

{stil("Psychedelic Rock", "ca. 1966 bis 1972", '''
<p>Ab Mitte der 1960er protestieren viele junge Menschen gegen den Vietnamkrieg und gegen die Lebensweise ihrer Eltern. Die <span class="fachwort">Hippie-Bewegung</span> steht für Frieden, Liebe und Freiheit („Flower Power“). Ihre Musik ist der <span class="fachwort">Psychedelic Rock</span>:</p>
<ul>
  <li>lange Stücke mit ausgedehnten Improvisationen,</li>
  <li>neue Klänge: stark verzerrte Gitarren, Rückkopplungen, indische Sitar, Orgel, Studioeffekte,</li>
  <li>rätselhafte, bildhafte Texte, oft über Träume und Fantasiewelten.</li>
</ul>
<p>Höhepunkt ist das <strong>Woodstock-Festival</strong> im August 1969 mit rund 400 000 Menschen. Jimi Hendrix spielt dort die US-Nationalhymne auf der E-Gitarre, mit Verzerrung und Rückkopplungen, die wie Bomben und Sirenen klingen: ein Protest gegen den Vietnamkrieg.</p>''')}

<h2>Musikalische Merkmale der 1960er</h2>
<ul>
  <li>Rockbands bestehen meist aus zwei Gitarren, Bass und Schlagzeug, alle Mitglieder singen mit.</li>
  <li>Die Gitarren werden lauter und verzerrter. Gitarrist*innen spielen kurze, sich wiederholende Tonfolgen, sogenannte <span class="fachwort">Riffs</span>.</li>
  <li>Songs werden länger, die Harmonien vielfältiger als im Bluesschema.</li>
  <li>Das Tonstudio wird zum Instrument: Bands experimentieren mit Effekten, rückwärts abgespielten Bändern und Orchester.</li>
  <li>Die Langspielplatte (LP) wird wichtiger als die Single. Manche Alben erzählen eine zusammenhängende Geschichte (<span class="fachwort">Konzeptalbum</span>).</li>
  <li>Texte werden politischer und persönlicher.</li>
</ul>

<h2>Wichtige Vertreter*innen</h2>
{leute(
 ("The Beatles", "Die erfolgreichste Band der Rockgeschichte aus Liverpool. Sie entwickelten sich vom Beat zu aufwendigen Studioalben wie <em>Sgt. Pepper’s Lonely Hearts Club Band</em> (1967)."),
 ("The Rolling Stones", "Rauer und bluesiger als die Beatles, mit dem Image der „bösen Jungs“."),
 ("The Who", "Laute britische Band. Ihr Gitarrist zerschlug auf der Bühne seine Gitarre."),
 ("The Kinks", "Ihr Song <em>You Really Got Me</em> mit verzerrtem Gitarrenriff gilt als Vorläufer des Hard Rock."),
 ("Bob Dylan", "Liedermacher mit politischen Texten. Verband Folk und Rock. Erhielt 2016 den Literaturnobelpreis."),
 ("The Beach Boys", "Kalifornische Band mit mehrstimmigem Gesang. Ihr Album <em>Pet Sounds</em> (1966) setzte Maßstäbe im Studio."),
 ("Jimi Hendrix", "Gilt als einer der wichtigsten E-Gitarristen überhaupt. Er nutzte Verzerrung, Rückkopplung und das Wah-Wah-Pedal wie kein anderer."),
 ("Janis Joplin", "Sängerin mit rauer, kraftvoller Bluesstimme. Eine der ersten großen Rocksängerinnen."),
 ("Grace Slick", "Sängerin der Band Jefferson Airplane, eine prägende Stimme des Psychedelic Rock."),
 ("The Doors", "Band um den Sänger Jim Morrison. Sie hatte keinen Bassisten: Der Organist spielte die Basslinien mit."),
)}
<div class="wusstest"><strong>Rock in Deutschland</strong>
<p>Auch in der Bundesrepublik entstehen Beatbands, zum Beispiel The Rattles aus Hamburg und The Lords aus Berlin. Im Fernsehen läuft ab 1965 die Musiksendung <em>Beat-Club</em> aus Bremen. Ende der 1960er beginnen deutsche Bands wie Can, eigene experimentelle Wege zu gehen.</p></div>

<h2>Technische Entwicklungen</h2>
<!--FIG:signalkette-->
{technik(
 ("1962", "Der Verzerrer (Fuzz-Pedal)", "Ein kleines Gerät für den Fuß verformt das Gitarrensignal und macht den Klang rau und dreckig. Ein berühmtes Beispiel ist das Riff in <em>(I Can’t Get No) Satisfaction</em> der Rolling Stones (1965)."),
 ("1962", "Große Röhrenverstärker", "Die Firma Marshall in London baut laute Röhrenverstärker. Mit großen Lautsprecherboxen übereinander entsteht der „Marshall-Turm“. Bands können jetzt vor tausenden Menschen spielen."),
 ("1966", "Das Wah-Wah-Pedal", "Mit dem Fuß verändert man den Klang der Gitarre so, dass er wie „wah-wah“ klingt. Jimi Hendrix machte es berühmt."),
 ("ab 1963", "Mehrspuraufnahme", "Mit Vierspur-Tonbandgeräten lassen sich Instrumente nacheinander einzeln aufnehmen und später mischen. Die Beatles nutzten das für <em>Sgt. Pepper</em> ausgiebig."),
 ("1964", "Der Moog-Synthesizer", "Robert Moog baut einen elektronischen Klangerzeuger. Ende der 1960er hört man ihn erstmals in Rock- und Popmusik."),
 ("1969", "Große Festivals", "Für Festivals wie Woodstock werden riesige Lautsprecheranlagen gebaut, damit hunderttausende Menschen die Musik hören."),
)}
<!--FIG:mehrspur-->

<div class="merke"><strong>Merke</strong>
<p>In den 1960ern wird der Rock ’n’ Roll zum Rock. Britische Beatbands wie die Beatles und die Rolling Stones erobern die Welt. Folk-Rock bringt politische Texte, Psychedelic Rock lange Improvisationen und neue Klänge. Verzerrer, große Verstärker, das Wah-Wah-Pedal und die Mehrspuraufnahme verändern den Sound. Woodstock 1969 wird zum Symbol einer ganzen Generation.</p></div>

<h2>Hörtipps</h2>
{hoeren(
 ("The Beatles", "She Loves You", "1963"),
 ("The Kinks", "You Really Got Me", "1964"),
 ("The Rolling Stones", "(I Can’t Get No) Satisfaction", "1965"),
 ("Bob Dylan", "Like a Rolling Stone", "1965"),
 ("The Who", "My Generation", "1965"),
 ("The Beach Boys", "Good Vibrations", "1966"),
 ("Jefferson Airplane", "Somebody to Love", "1967"),
 ("The Jimi Hendrix Experience", "Purple Haze", "1967"),
 ("The Doors", "Light My Fire", "1967"),
 ("Big Brother and the Holding Company mit Janis Joplin", "Piece of My Heart", "1968"),
)}
{HOER_HINWEIS}
"""
},
# ===================================================================== 1970er
{
"jahrzehnt": "1970",
"slug": "03-die-1970er",
"titel": "Die 1970er: Hard Rock, Heavy Metal, Prog, Glam und Punk",
"kurz": "Die Rockmusik teilt sich in viele Stile, von gigantisch bis ganz einfach.",
"inhalt": f"""
<p class="lead">In den 1970ern ist Rock die wichtigste Musik der Jugend. Er wird so vielfältig, dass er sich in viele Stilrichtungen aufteilt. Manche Bands füllen Fußballstadien und spielen 20-minütige Stücke. Andere finden das alles viel zu aufgeblasen und machen es absichtlich einfach.</p>

<h2>Die Stilrichtungen der 1970er</h2>
{stil("Hard Rock", "ab Ende der 1960er", '''
<p>Laut, kraftvoll, bluesig: Im <span class="fachwort">Hard Rock</span> stehen verzerrte Gitarrenriffs und lange Gitarrensoli im Mittelpunkt. Sänger singen oft sehr hoch und mit viel Kraft. Bekannte Bands sind Led Zeppelin, Deep Purple und AC/DC. Das Riff von <em>Smoke on the Water</em> (Deep Purple) gehört zu den bekanntesten Gitarrenriffs überhaupt.</p>''')}
{stil("Heavy Metal", "ab 1970", '''
<p>Die Band Black Sabbath aus Birmingham macht den Rock noch härter, langsamer und düsterer. Damit beginnt der <span class="fachwort">Heavy Metal</span>: tief gestimmte, stark verzerrte Gitarren, düstere Themen, ein schwerer, wuchtiger Klang. Später spielen Bands wie Judas Priest den Metal schneller und mit zwei Leadgitarren.</p>''')}
{stil("Progressive Rock", "ca. 1969 bis 1978", '''
<p>Bands wie Pink Floyd, Genesis und Yes wollen Rockmusik so anspruchsvoll machen wie klassische Musik. Im <span class="fachwort">Progressive Rock</span> (kurz: Prog) gibt es sehr lange Stücke mit mehreren Teilen, ungewöhnliche Taktarten, Synthesizer, Orgel und manchmal ein Orchester. Viele Alben sind Konzeptalben. Pink Floyds <em>The Dark Side of the Moon</em> (1973) gehört zu den meistverkauften Alben aller Zeiten.</p>''')}
{stil("Glam Rock", "ca. 1971 bis 1976", '''
<p>Glitzer, Plateauschuhe, Schminke: Im <span class="fachwort">Glam Rock</span> ist die Show genauso wichtig wie die Musik. David Bowie erfindet die Kunstfigur Ziggy Stardust, einen Rockstar aus dem All. Weitere Vertreter*innen sind T. Rex, Sweet und Suzi Quatro. Der Glam Rock spielt bewusst mit Rollenbildern von Mann und Frau.</p>''')}
{stil("Punk", "ca. 1975 bis 1980", '''
<p>Mitte der 1970er sind viele Jugendliche in England arbeitslos und wütend. Die großen Rockbands sind für sie reiche, abgehobene Stars. Ihre Antwort ist der <span class="fachwort">Punk</span>: kurz, schnell, laut und einfach. Drei Akkorde reichen. Jede*r kann eine Band gründen, auch ohne gut spielen zu können. Das nennt man <span class="fachwort">Do it yourself</span> („Mach es selbst“). Punks gestalten ihre Kleidung mit Sicherheitsnadeln und Nieten selbst, drucken eigene Fan-Zeitschriften und gründen eigene kleine Plattenfirmen. Wichtige Bands sind die Ramones aus New York, die Sex Pistols und The Clash aus London.</p>''')}
<!--FIG:prog_punk-->
<!--BEAT:1970-->

<h2>Musikalische Merkmale der 1970er</h2>
<ul>
  <li>Die Stile entfernen sich voneinander: von virtuos und komplex (Prog) bis absichtlich einfach (Punk).</li>
  <li>Das <span class="fachwort">Gitarrenriff</span> wird zum Markenzeichen vieler Songs.</li>
  <li>Lange Gitarrensoli zeigen das Können der Musiker*innen, besonders im Hard Rock.</li>
  <li>Synthesizer und Keyboards erweitern den Klang.</li>
  <li>Konzerte werden zu großen Shows mit Licht, Nebel und Feuer.</li>
  <li>Punk bringt den Rock zurück zu kurzen, schnellen Songs mit wütenden, sozialkritischen Texten.</li>
</ul>

<h2>Wichtige Vertreter*innen</h2>
{leute(
 ("Led Zeppelin", "Britische Hard-Rock-Band mit dem Gitarristen Jimmy Page. Ihr Song <em>Stairway to Heaven</em> beginnt leise und wird immer lauter."),
 ("Black Sabbath", "Gelten als Erfinder des Heavy Metal."),
 ("Pink Floyd", "Progressive Rock mit Synthesizern, Klangeffekten und riesigen Lichtshows."),
 ("Queen", "Britische Band um den Sänger Freddie Mercury. <em>Bohemian Rhapsody</em> (1975) verbindet Ballade, Oper und Hard Rock."),
 ("David Bowie", "Wandlungsfähiger Künstler, der sich immer wieder neu erfand. Als Ziggy Stardust prägte er den Glam Rock."),
 ("Suzi Quatro", "Sängerin und Bassistin, eine der ersten Frauen, die im Rock eine Band anführten und selbst ein Instrument spielten."),
 ("Heart", "US-Band der Schwestern Ann und Nancy Wilson. Nancy Wilson war eine der ersten bekannten Rockgitarristinnen."),
 ("Patti Smith", "Dichterin und Sängerin aus New York. Sie verband Punk und Poesie und wird „Godmother of Punk“ genannt."),
 ("Ramones", "Spielten schnelle, kurze Songs mit wenigen Akkorden und wurden zum Vorbild des Punk."),
 ("Sex Pistols", "Britische Punkband, die mit Provokation und Skandalen berühmt wurde."),
)}

<div class="wusstest"><strong>Rock in Deutschland</strong>
<ul>
  <li><strong>Krautrock:</strong> Deutsche Bands wie Can, Neu! und Kraftwerk entwickeln einen ganz eigenen, experimentellen Stil mit gleichmäßigen Rhythmen und elektronischen Klängen. Britische Musiker gaben ihm den Spitznamen „Krautrock“. Kraftwerk wird mit Synthesizern und Drumcomputern zum Vorbild der elektronischen Musik.</li>
  <li><strong>Deutschrock:</strong> Udo Lindenberg singt ab 1973 Rocksongs mit deutschen Texten. Das war damals ungewöhnlich, denn Rock wurde meist auf Englisch gesungen.</li>
  <li><strong>Hard Rock:</strong> Die Scorpions aus Hannover werden eine der international erfolgreichsten deutschen Bands.</li>
  <li><strong>Punk:</strong> Nina Hagen aus Ost-Berlin wird Ende der 1970er mit ihrer wandlungsfähigen Stimme zur Punk-Ikone.</li>
</ul></div>

<h2>Technische Entwicklungen</h2>
{technik(
 ("1970", "Der Minimoog", "Ein kleiner, tragbarer Synthesizer, den Musiker*innen auch auf der Bühne spielen können. Prog-Bands nutzen ihn für neue Klangfarben und Soli."),
 ("1963", "Die Musikkassette", "Die Firma Philips stellt die Kassette 1963 vor. In den 1970ern wird sie richtig beliebt: Man kann Musik selbst aufnehmen, Songs aus dem Radio mitschneiden und eigene Mischkassetten („Mixtapes“) zusammenstellen."),
 ("1979", "Der Walkman", "Sony bringt den ersten tragbaren Kassettenspieler mit Kopfhörern heraus. Zum ersten Mal kann man seine eigene Musik überall hören."),
 ("ab 1970", "Studios mit 16 und 24 Spuren", "Immer mehr Spuren erlauben aufwendige Aufnahmen mit vielen Gitarren, Gesangsstimmen und Effekten übereinander, wie bei <em>Bohemian Rhapsody</em>."),
 ("ab 1970", "Stadionkonzerte", "Riesige Lautsprecheranlagen, Lichtshows und Bühnenaufbauten machen Konzerte vor zehntausenden Menschen möglich."),
)}

<div class="merke"><strong>Merke</strong>
<p>In den 1970ern teilt sich der Rock in viele Stile: Hard Rock (Riffs und Soli), Heavy Metal (hart und düster), Progressive Rock (lang, komplex, mit Synthesizern), Glam Rock (Show und Verkleidung) und Punk (kurz, schnell, einfach, Do it yourself). In Deutschland entstehen Krautrock und Deutschrock mit deutschen Texten. Synthesizer, Kassette, Walkman und große Studios verändern, wie Musik gemacht und gehört wird.</p></div>

<h2>Hörtipps</h2>
{hoeren(
 ("Black Sabbath", "Paranoid", "1970"),
 ("Led Zeppelin", "Stairway to Heaven", "1971"),
 ("Deep Purple", "Smoke on the Water", "1972"),
 ("David Bowie", "Starman", "1972"),
 ("Pink Floyd", "Money", "1973"),
 ("Suzi Quatro", "Can the Can", "1973"),
 ("Kraftwerk", "Autobahn", "1974"),
 ("Queen", "Bohemian Rhapsody", "1975"),
 ("Patti Smith", "Gloria", "1975"),
 ("Ramones", "Blitzkrieg Bop", "1976"),
 ("Heart", "Barracuda", "1977"),
 ("AC/DC", "Highway to Hell", "1979"),
)}
{HOER_HINWEIS}
"""
},
# ===================================================================== 1980er
{
"jahrzehnt": "1980",
"slug": "04-die-1980er",
"titel": "Die 1980er: New Wave, Metal und Neue Deutsche Welle",
"kurz": "Synthesizer, Musikvideos und Haarspray: Rock wird bunt, elektronisch und groß.",
"inhalt": f"""
<p class="lead">„Video Killed the Radio Star“, das Video hat den Radiostar getötet: Mit diesem Musikvideo startet am 1. August 1981 der Fernsehsender MTV. Von nun an müssen Rockstars nicht nur gut klingen, sondern auch gut aussehen.</p>

<h2>Die Stilrichtungen der 1980er</h2>
{stil("New Wave", "ca. 1978 bis 1986", '''
<p>Aus dem Punk entsteht die <span class="fachwort">New Wave</span> (neue Welle). Sie übernimmt die Energie und die kurzen Songs des Punk, klingt aber poppiger, verspielter und nutzt Synthesizer. Wichtige Bands sind The Police, Blondie mit der Sängerin Debbie Harry, Talking Heads und The Cure. Daneben werden Synthie-Pop-Bands wie Depeche Mode erfolgreich, bei denen Synthesizer die Gitarren fast ganz ersetzen.</p>''')}
{stil("Heavy Metal und Thrash Metal", "ab ca. 1980", '''
<p>In England entsteht eine neue Welle des Heavy Metal, angeführt von Iron Maiden: schnell, mit zwei Leadgitarren und hohem Gesang. In den USA wird der Metal noch schneller und härter: Beim <span class="fachwort">Thrash Metal</span> von Bands wie Metallica und Slayer spielen die Gitarren rasend schnelle Riffs. Doro Pesch aus Düsseldorf wird mit ihrer Band Warlock als „Metal Queen“ bekannt.</p>''')}
{stil("Hair Metal und Stadionrock", "ca. 1982 bis 1991", '''
<p>Toupierte Haare, enge Hosen, Power-Balladen: Der <span class="fachwort">Hair Metal</span> (auch Glam Metal) von Bands wie Bon Jovi, Def Leppard und Guns N’ Roses verbindet harte Gitarren mit eingängigen Refrains. Gleichzeitig füllen Bruce Springsteen und U2 mit großen, hymnischen Rocksongs die Stadien. Gitarrist Eddie Van Halen begeistert mit einer neuen Spieltechnik: dem schnellen Tippen mit beiden Händen auf dem Griffbrett (<span class="fachwort">Tapping</span>).</p>''')}
{stil("Neue Deutsche Welle", "ca. 1979 bis 1984", '''
<p>Junge Bands in Deutschland lassen sich vom Punk und der New Wave anregen und singen auf Deutsch. Die <span class="fachwort">Neue Deutsche Welle</span> (NDW) bringt freche, oft witzige oder schräge Texte, Synthesizer und einfache Rhythmen. Bekannt sind Nena, Ideal mit der Sängerin Annette Humpe, Trio und Extrabreit. Nenas <em>99 Luftballons</em> wird 1984 sogar in den USA ein Hit, auf Deutsch gesungen. Nach der NDW bleiben deutsche Texte im Rock selbstverständlich: Herbert Grönemeyer wird zum Star, BAP singt auf Kölsch, und die Punkbands Die Toten Hosen aus Düsseldorf und Die Ärzte aus Berlin gründen sich 1982.</p>''')}
<!--BEAT:1980-->

<h2>Musikalische Merkmale der 1980er</h2>
<ul>
  <li>Synthesizer und Drumcomputer sind überall zu hören, auch in Rocksongs.</li>
  <li>Der Klang wird glatter, glänzender und hallig. Typisch ist die laute, kurz abgeschnittene Hall-Snare (<span class="fachwort">Gated Reverb</span>).</li>
  <li><span class="fachwort">Power-Balladen</span>: langsame, gefühlvolle Songs, die zum Refrain hin mit verzerrten Gitarren laut werden.</li>
  <li>Gitarrensoli werden immer schneller und virtuoser.</li>
  <li>Das Aussehen und das Musikvideo werden fast so wichtig wie der Song.</li>
  <li>Große Benefizkonzerte: Bei <strong>Live Aid</strong> 1985 spielen Stars in London und Philadelphia für Menschen in Äthiopien, die unter einer Hungersnot leiden. Weltweit sehen über eine Milliarde Menschen im Fernsehen zu.</li>
</ul>

<h2>Wichtige Vertreter*innen</h2>
{leute(
 ("The Police", "Britische Band, die Rock, Punk und Reggae verband. Sänger und Bassist ist Sting."),
 ("Blondie", "New-Wave-Band aus New York mit der Sängerin Debbie Harry."),
 ("Joan Jett", "Gitarristin und Sängerin. Mit ihrer Band The Blackhearts hatte sie mit <em>I Love Rock ’n’ Roll</em> 1982 einen weltweiten Nummer-eins-Hit."),
 ("Pat Benatar", "Rocksängerin mit kraftvoller Stimme und vielen Hits Anfang der 1980er."),
 ("U2", "Irische Band mit großen, hymnischen Songs und politischen Texten."),
 ("Bruce Springsteen", "Erzählt in seinen Songs vom Leben einfacher Arbeiter*innen in den USA."),
 ("Metallica", "Wichtigste Band des Thrash Metal, später eine der erfolgreichsten Rockbands überhaupt."),
 ("Bon Jovi", "Hair-Metal-Band mit eingängigen Refrains zum Mitsingen."),
 ("Nena", "Sängerin der gleichnamigen Band, das bekannteste Gesicht der Neuen Deutschen Welle."),
 ("Herbert Grönemeyer", "Sänger und Songschreiber aus Bochum. Sein Album <em>4630 Bochum</em> (1984) machte deutschsprachigen Rock zum Massenerfolg."),
)}

<h2>Technische Entwicklungen</h2>
{technik(
 ("1981", "MTV und das Musikvideo", "Ein Fernsehsender, der rund um die Uhr Musikvideos zeigt. Bands drehen aufwendige Kurzfilme zu ihren Songs. Wer gut aussieht und gute Videos hat, wird berühmt."),
 ("1982", "Die CD", "Die Compact Disc speichert Musik digital, also als Zahlen. Sie rauscht nicht, nutzt sich kaum ab, und man kann direkt zu jedem Song springen. Ende der 1980er überholt sie die Schallplatte."),
 ("1983", "MIDI", "Ein gemeinsamer Standard, mit dem elektronische Instrumente verschiedener Hersteller über ein Kabel zusammenarbeiten. Ein Keyboard kann so zum Beispiel einen Drumcomputer steuern."),
 ("1983", "Digitale Synthesizer", "Der Yamaha DX7 wird einer der meistverkauften Synthesizer. Seine glockigen, glänzenden Klänge prägen den Sound der 1980er."),
 ("1980", "Drumcomputer und Sampler", "Drumcomputer wie der Roland TR-808 spielen Schlagzeugrhythmen ganz von allein. Sampler nehmen beliebige Klänge auf und machen sie auf der Tastatur spielbar."),
 ("1979", "Der Walkman", "Der tragbare Kassettenspieler aus dem Jahr 1979 wird in den 1980ern zum Massenprodukt."),
)}
<!--FIG:midi-->

<div class="merke"><strong>Merke</strong>
<p>In den 1980ern wird Rock bunter und elektronischer. Aus dem Punk entsteht die New Wave, in Deutschland die Neue Deutsche Welle mit deutschen Texten. Heavy Metal wird schneller (Thrash Metal) oder eingängiger (Hair Metal). Synthesizer, Drumcomputer und MIDI verändern den Klang. Mit MTV wird das Musikvideo wichtig, und die CD löst die Schallplatte ab.</p></div>

<h2>Hörtipps</h2>
{hoeren(
 ("Blondie", "Call Me", "1980"),
 ("Joan Jett &amp; the Blackhearts", "I Love Rock ’n’ Roll", "1981"),
 ("Iron Maiden", "Run to the Hills", "1982"),
 ("Trio", "Da Da Da", "1982"),
 ("Nena", "99 Luftballons", "1983"),
 ("The Police", "Every Breath You Take", "1983"),
 ("Van Halen", "Jump", "1984"),
 ("Herbert Grönemeyer", "Männer", "1984"),
 ("Metallica", "Master of Puppets", "1986"),
 ("Bon Jovi", "Livin’ on a Prayer", "1986"),
 ("U2", "With or Without You", "1987"),
 ("Guns N’ Roses", "Sweet Child o’ Mine", "1987"),
)}
{HOER_HINWEIS}
"""
},
# ===================================================================== 1990er
{
"jahrzehnt": "1990",
"slug": "05-die-1990er",
"titel": "Die 1990er: Grunge, Britpop und Crossover",
"kurz": "Flanellhemd statt Glitzer: Rock wird wieder roh, ehrlich und vielfältig.",
"inhalt": f"""
<p class="lead">Im Januar 1992 verdrängt ein Album einer kleinen Band aus der Nähe von Seattle den Popstar Michael Jackson von Platz 1 der US-Albumcharts: <em>Nevermind</em> von Nirvana. Der Hair Metal mit Glitzer und Haarspray wirkt plötzlich altmodisch.</p>

<h2>Die Stilrichtungen der 1990er</h2>
{stil("Grunge", "ca. 1989 bis 1996", '''
<p>In Seattle im Nordwesten der USA mischen junge Bands Punk und Heavy Metal. Das Ergebnis heißt <span class="fachwort">Grunge</span> (englisch für Schmutz, Dreck). Grunge klingt rau und ungeschliffen. Die Musiker*innen tragen Jeans, Turnschuhe und karierte Flanellhemden und wollen keine glamourösen Stars sein. Ihre Texte erzählen von Wut, Langeweile, Einsamkeit und Unsicherheit. Neben Nirvana mit dem Sänger Kurt Cobain sind Pearl Jam, Soundgarden und Alice in Chains die bekanntesten Bands.</p>''')}
<!--FIG:lautleise-->
<!--BEAT:1990-->
{stil("Alternative und Indie", "ab Mitte der 1980er", '''
<p><span class="fachwort">Alternative Rock</span> heißt Rockmusik, die bewusst anders sein will als der Mainstream. Viele Bands veröffentlichen zunächst bei kleinen, unabhängigen Plattenfirmen, sogenannten <span class="fachwort">Indie-Labels</span> (von englisch „independent“, unabhängig). In den 1990ern werden Alternative-Bands wie R.E.M., Radiohead und die Red Hot Chili Peppers zu Weltstars.</p>''')}
{stil("Britpop", "ca. 1993 bis 1998", '''
<p>In England knüpfen Bands wie Oasis und Blur an die britischen Beatbands der 1960er an: eingängige Melodien, Gitarren, Songs über das Leben in Großbritannien. 1995 bringen Oasis und Blur am selben Tag eine Single heraus. Die Medien machen daraus ein „Duell“, über das ganz England spricht.</p>''')}
{stil("Crossover und Nu Metal", "ca. 1991 bis 2004", '''
<p>Beim <span class="fachwort">Crossover</span> werden Rock und Metal mit Rap und Funk gemischt. Rage Against the Machine verbinden harte Gitarrenriffs mit gerapptem, politischem Text. Ende der 1990er entsteht daraus der <span class="fachwort">Nu Metal</span> mit sehr tief gestimmten Gitarren, oft mit sieben Saiten, Rap-Gesang und DJ-Effekten. Bekannte Bands sind Korn und Limp Bizkit.</p>''')}
{stil("Pop-Punk und Riot Grrrl", "ab 1994", '''
<p>Green Day und The Offspring machen den Punk wieder erfolgreich, aber mit fröhlicheren Melodien: Das ist der <span class="fachwort">Pop-Punk</span>. Gleichzeitig gründen junge Frauen in den USA Punkbands und eigene Fan-Zeitschriften und setzen sich gegen Sexismus ein. Diese Bewegung heißt <span class="fachwort">Riot Grrrl</span>. Die bekannteste Band ist Bikini Kill mit der Sängerin Kathleen Hanna.</p>''')}

<h2>Musikalische Merkmale der 1990er</h2>
<ul>
  <li><strong>Laut-leise-Prinzip:</strong> leise, ruhige Strophen und plötzlich laute, verzerrte Refrains.</li>
  <li>Stark verzerrte, oft tief gestimmte Gitarren; kaum lange Gitarrensoli.</li>
  <li>Ehrliche, persönliche Texte über Gefühle und Probleme statt Party und Glamour.</li>
  <li>Stile werden gemischt: Rock mit Rap, Funk, Punk oder elektronischer Musik.</li>
  <li><strong>Unplugged:</strong> Bei den Konzerten der Fernsehreihe <em>MTV Unplugged</em> spielen Rockbands mit akustischen Instrumenten. Das Unplugged-Konzert von Nirvana (1993) wird berühmt.</li>
  <li>Viele Musikerinnen schreiben und spielen ihre Musik selbst und werden zu Vorbildern.</li>
</ul>

<h2>Wichtige Vertreter*innen</h2>
{leute(
 ("Nirvana", "Grunge-Band um Kurt Cobain. <em>Smells Like Teen Spirit</em> (1991) wurde zur Hymne einer Generation."),
 ("Pearl Jam", "Grunge-Band aus Seattle, die sich gegen zu hohe Ticketpreise einsetzte."),
 ("Red Hot Chili Peppers", "Verbinden Rock mit Funk und schnellem Sprechgesang."),
 ("Radiohead", "Britische Band, die immer wieder neue Klänge ausprobiert, auch mit Elektronik."),
 ("Oasis", "Britpop-Band der Brüder Liam und Noel Gallagher."),
 ("Green Day", "Pop-Punk-Band aus Kalifornien. Ihr Album <em>Dookie</em> (1994) verkaufte sich millionenfach."),
 ("Alanis Morissette", "Kanadische Sängerin und Songschreiberin. Ihr Album <em>Jagged Little Pill</em> (1995) ist eines der meistverkauften Alben der 1990er."),
 ("The Cranberries", "Irische Band mit der Sängerin Dolores O’Riordan. <em>Zombie</em> ist ein Song gegen Gewalt im Nordirlandkonflikt."),
 ("Rage Against the Machine", "Mischen Metal und Rap mit politischen Texten."),
 ("Courtney Love", "Sängerin und Gitarristin der Band Hole, eine der bekanntesten Frauen im Grunge."),
)}

<div class="wusstest"><strong>Rock in Deutschland</strong>
<ul>
  <li><strong>Rammstein</strong> aus Berlin verbinden harte Metal-Gitarren mit elektronischen Klängen und deutschen Texten. Dieser Stil heißt „Neue Deutsche Härte“. Rammstein wird eine der weltweit bekanntesten deutschen Bands.</li>
  <li><strong>Guano Apes</strong> aus Göttingen mit der Sängerin Sandra Nasić werden mit Crossover international erfolgreich.</li>
  <li><strong>Die Ärzte</strong> und <strong>Die Toten Hosen</strong> sind mit Punkrock auf Deutsch so erfolgreich wie nie. <em>Schrei nach Liebe</em> (Die Ärzte, 1993) ist ein Song gegen Rechtsextremismus.</li>
</ul></div>

<h2>Technische Entwicklungen</h2>
{technik(
 ("1991", "Musik am Computer", "Programme wie Pro Tools machen es möglich, Musik auf dem Computer aufzunehmen, zu schneiden und zu bearbeiten. Das teure Tonband wird nach und nach überflüssig."),
 ("1995", "Das MP3-Format", "Forscher*innen am Fraunhofer-Institut in Erlangen entwickeln ein Verfahren, mit dem Musikdateien etwa zehnmal kleiner werden. 1995 bekommt es die Dateiendung „.mp3“. Jetzt lassen sich Songs über das Internet verschicken."),
 ("um 1995", "Das Internet", "Bands bauen eigene Webseiten, Fans tauschen sich in Foren aus."),
 ("ab 1997", "CD-Brenner", "Mit dem Computer kann man jetzt selbst CDs brennen und eigene Zusammenstellungen machen."),
 ("1999", "Napster", "Eine Tauschbörse im Internet, über die Millionen Menschen kostenlos MP3-Dateien tauschen. Das war meist illegal. Die Musikindustrie verliert viel Geld und klagt. Napster wird 2001 abgeschaltet, doch das Musikhören hat sich für immer verändert."),
)}

<div class="merke"><strong>Merke</strong>
<p>In den 1990ern wird Rock wieder roh und ehrlich. Grunge aus Seattle mit seinem Laut-leise-Prinzip verdrängt den Hair Metal. Daneben gibt es Alternative Rock, Britpop, Crossover und Nu Metal (Rock mit Rap) und Pop-Punk. In Deutschland wird Rammstein weltweit bekannt. Computer, MP3 und Internet beginnen das Aufnehmen und Hören von Musik grundlegend zu verändern.</p></div>

<h2>Hörtipps</h2>
{hoeren(
 ("R.E.M.", "Losing My Religion", "1991"),
 ("Nirvana", "Smells Like Teen Spirit", "1991"),
 ("Pearl Jam", "Alive", "1991"),
 ("Rage Against the Machine", "Killing in the Name", "1992"),
 ("Red Hot Chili Peppers", "Under the Bridge", "1992"),
 ("Die Ärzte", "Schrei nach Liebe", "1993"),
 ("Green Day", "Basket Case", "1994"),
 ("The Cranberries", "Zombie", "1994"),
 ("Alanis Morissette", "You Oughta Know", "1995"),
 ("Oasis", "Wonderwall", "1995"),
 ("Rammstein", "Du hast", "1997"),
 ("Guano Apes", "Open Your Eyes", "1997"),
)}
{HOER_HINWEIS}
"""
},
# ===================================================================== 2000er
{
"jahrzehnt": "2000",
"slug": "06-die-2000er",
"titel": "Die 2000er: Garage-Rock, Emo und Rock im Internet",
"kurz": "Zurück zum rohen Sound, und eine Band wird über das Internet berühmt.",
"inhalt": f"""
<p class="lead">Eine junge Band aus Sheffield verschenkt bei Konzerten selbst gebrannte CDs. Fans stellen die Songs ins Internet und tauschen sie. Im Oktober 2005 landen die Arctic Monkeys mit ihrer ersten richtigen Single auf Platz 1 in Großbritannien. Das Internet verändert die Rockmusik.</p>

<h2>Die Stilrichtungen der 2000er</h2>
{stil("Garage-Rock-Revival und Indie-Rock", "ca. 2001 bis 2008", '''
<p>Nach dem schweren Sound der 1990er wollen junge Bands zurück zu einfachem, rohem Rock wie in den 1960ern und beim Punk: kurze Songs, wenig Effekte, oft live im Studio aufgenommen. Man spricht vom <span class="fachwort">Garage-Rock-Revival</span> (Wiederbelebung der Garagenband). Bekannt sind The Strokes aus New York und The White Stripes, ein Duo aus Gitarre und Schlagzeug ganz ohne Bass. Britische Indie-Bands wie Franz Ferdinand und die Arctic Monkeys machen tanzbaren Gitarrenrock mit einem geraden, treibenden Rhythmus. Diese Musik nennt man oft einfach <span class="fachwort">Indie</span>.</p>''')}
<!--BEAT:2000-->
{stil("Nu Metal und Alternative Metal", "ca. 2000 bis 2005", '''
<p>Der Nu Metal erlebt seinen Höhepunkt. Linkin Park verbinden harte Gitarren, Rap, Gesang und elektronische Klänge. Ihr erstes Album <em>Hybrid Theory</em> (2000) wird eines der meistverkauften Debütalben des Jahrhunderts. Evanescence mit der Sängerin Amy Lee verbinden Metal-Gitarren mit Klavier und klassisch klingendem Gesang.</p>''')}
{stil("Pop-Punk und Emo", "ca. 2002 bis 2009", '''
<p>Pop-Punk wird zur Musik vieler Jugendlicher: schnelle Gitarren, eingängige Refrains, Texte über Schule, Liebe und Außenseiter-Sein. Avril Lavigne aus Kanada wird mit 17 Jahren zum Star. Bands wie My Chemical Romance und Paramore mit der Sängerin Hayley Williams verbinden Pop-Punk mit sehr gefühlvollen, persönlichen Texten. Diese Richtung heißt <span class="fachwort">Emo</span> (von „emotional“). Green Day veröffentlichen 2004 mit <em>American Idiot</em> eine Rock-Oper, in der sie die Politik der USA kritisieren.</p>''')}
{stil("Stadionrock", "ab ca. 2000", '''
<p>Bands wie Coldplay, Muse, The Killers und Kings of Leon schreiben große, hymnische Songs, oft mit Klavier oder Synthesizer, und spielen in riesigen Stadien. Rock und Pop sind kaum noch voneinander zu trennen.</p>''')}

<h2>Musikalische Merkmale der 2000er</h2>
<ul>
  <li>Rückbesinnung auf rohen, einfachen Gitarrenrock mit kurzen Songs.</li>
  <li>Tanzbare Rhythmen: Die Bassdrum spielt oft auf jeder Zählzeit (<span class="fachwort">Four-on-the-floor</span>), wie in der Discomusik.</li>
  <li>Mischung vieler Stile: Rock mit Rap, Elektronik, Klavier, Pop.</li>
  <li>Sehr persönliche, gefühlvolle Texte im Emo und Pop-Punk.</li>
  <li>Viele Musiker*innen nehmen ihre Musik selbst am Laptop auf.</li>
  <li>Gegen Ende des Jahrzehnts verliert Rock in den Charts an Bedeutung, Hip-Hop und Pop werden wichtiger.</li>
</ul>

<h2>Wichtige Vertreter*innen</h2>
{leute(
 ("The Strokes", "New Yorker Band, deren Debütalbum <em>Is This It</em> (2001) das Garage-Rock-Revival startete."),
 ("The White Stripes", "Duo aus Jack White (Gitarre, Gesang) und Meg White (Schlagzeug). Das Riff von <em>Seven Nation Army</em> singen Fans in Fußballstadien weltweit."),
 ("Yeah Yeah Yeahs", "New Yorker Band mit der Sängerin Karen O, bekannt für wilde Auftritte."),
 ("Arctic Monkeys", "Britische Band, die über das Internet berühmt wurde. Ihr Debütalbum (2006) war damals das am schnellsten verkaufte Debütalbum in Großbritannien."),
 ("Linkin Park", "Verbinden Rock, Rap und Elektronik, die erfolgreichste Nu-Metal-Band."),
 ("Evanescence", "Band um die Sängerin und Pianistin Amy Lee."),
 ("Avril Lavigne", "Kanadische Sängerin, die den Pop-Punk zu Teenagern auf der ganzen Welt brachte."),
 ("Paramore", "US-Band mit der Sängerin Hayley Williams, wichtig für Emo und Pop-Punk."),
 ("Green Day", "Mit der Rock-Oper <em>American Idiot</em> (2004) gelang ihnen ein großes Comeback."),
 ("Muse", "Britisches Trio, das Rock mit klassischer Musik und Elektronik verbindet."),
)}

<div class="wusstest"><strong>Rock in Deutschland</strong>
<p>Anfang der 2000er gibt es eine neue Welle deutschsprachiger Pop- und Rockbands, oft mit Sängerinnen: <strong>Wir sind Helden</strong> mit Judith Holofernes, <strong>Juli</strong> mit Eva Briegel und <strong>Silbermond</strong> mit Stefanie Kloß. <strong>Tokio Hotel</strong> aus Magdeburg werden als Teenager-Band sogar international bekannt. <strong>Die Sportfreunde Stiller</strong> schreiben zur Fußball-Weltmeisterschaft 2006 in Deutschland eine Fußballhymne.</p></div>

<h2>Technische Entwicklungen</h2>
{technik(
 ("2001", "MP3-Player und iPod", "Tragbare Geräte speichern tausende Songs. Die CD-Sammlung passt plötzlich in die Hosentasche."),
 ("2003", "Musik zum Herunterladen", "Im iTunes Store kann man einzelne Songs legal für wenig Geld herunterladen. Viele Menschen kaufen nun einzelne Songs statt ganzer Alben."),
 ("2003", "MySpace", "In diesem sozialen Netzwerk stellen Bands ihre Songs online und sprechen direkt mit ihren Fans, auch ohne Plattenfirma."),
 ("2005", "YouTube", "Musikvideos sind jederzeit im Internet abrufbar. Fans laden auch eigene Videos hoch, etwa Mitschnitte von Konzerten oder Coverversionen."),
 ("2007", "Das Smartphone", "Musik hören, Videos schauen und im Internet surfen geht jetzt mit einem einzigen Gerät."),
 ("2008", "Streaming", "Dienste wie Spotify spielen Musik direkt aus dem Internet ab, ohne dass man sie kaufen oder speichern muss. Damit beginnt eine neue Zeit des Musikhörens."),
 ("ab 2000", "Aufnehmen am Laptop", "Programme wie GarageBand (2004) machen es einfach, zu Hause Musik aufzunehmen. Ein eigenes Tonstudio braucht man dafür nicht mehr."),
 ("2005", "Musik-Videospiele", "In Spielen wie Guitar Hero spielen Jugendliche Rocksongs auf einer Plastikgitarre nach und entdecken dabei alte Rockklassiker."),
)}
<!--FIG:vertrieb-->
<!--FIG:tontraeger-->

<div class="merke"><strong>Merke</strong>
<p>In den 2000ern kehrt der Rock mit dem Garage-Rock-Revival und dem Indie-Rock zu einem rohen, einfachen Sound zurück. Nu Metal, Pop-Punk und Emo sind bei Jugendlichen beliebt, große Bands wie Coldplay verbinden Rock und Pop. In Deutschland sind Bands wie Wir sind Helden und Silbermond erfolgreich. Das Internet verändert alles: MP3-Player, Downloads, MySpace, YouTube und Streaming. Bands können ihre Musik jetzt ohne Plattenfirma direkt zu den Fans bringen.</p></div>

<h2>Hörtipps</h2>
{hoeren(
 ("Linkin Park", "In the End", "2001"),
 ("The Strokes", "Last Nite", "2001"),
 ("Avril Lavigne", "Complicated", "2002"),
 ("Wir sind Helden", "Guten Tag", "2002"),
 ("The White Stripes", "Seven Nation Army", "2003"),
 ("Evanescence", "Bring Me to Life", "2003"),
 ("Franz Ferdinand", "Take Me Out", "2004"),
 ("Green Day", "American Idiot", "2004"),
 ("Silbermond", "Symphonie", "2004"),
 ("Arctic Monkeys", "I Bet You Look Good on the Dancefloor", "2005"),
 ("Paramore", "Misery Business", "2007"),
 ("Kings of Leon", "Use Somebody", "2008"),
)}
{HOER_HINWEIS}
"""
},
# ===================================================================== 2010er
{
"jahrzehnt": "2010",
"slug": "07-die-2010er",
"titel": "Die 2010er: Rock im Zeitalter von Streaming",
"kurz": "Rock ist nicht mehr die Musik Nummer eins, aber vielfältiger als je zuvor.",
"inhalt": f"""
<p class="lead">2017 passiert in den USA etwas, das es seit den 1950ern nicht gegeben hat: Hip-Hop und R&amp;B werden zur meistgehörten Musik, noch vor dem Rock. Rock ist nicht mehr automatisch die Musik der Jugend. Doch er verschwindet nicht, er verändert sich.</p>

<h2>Die Stilrichtungen der 2010er</h2>
{stil("Pop-Rock und Stadionrock", "ab ca. 2010", '''
<p>Bands wie Imagine Dragons, Twenty One Pilots und Coldplay verbinden Rock mit Pop, Elektronik und Hip-Hop. Statt verzerrter Gitarren stehen oft Synthesizer, wuchtige Trommeln, Stampfen und Klatschen im Vordergrund. Die Refrains sind groß und zum Mitsingen gemacht, oft mit „Oh-oh“-Chören. Imagine Dragons stellten mit <em>Radioactive</em> einen Rekord auf: Der Song war 87 Wochen in den US-Charts, länger als jeder Song zuvor. Twenty One Pilots sind ein Duo aus Gesang mit Keyboard und Schlagzeug, der Sänger rappt und singt.</p>''')}
<!--BEAT:2010-->
{stil("Indie und Retro-Psychedelic", "ab ca. 2010", '''
<p>Viele Indie-Bands greifen Klänge vergangener Jahrzehnte auf und mischen sie neu. Die Arctic Monkeys werden mit dem Album <em>AM</em> (2013) langsamer, bluesiger und wuchtiger. Tame Impala aus Australien verbinden Psychedelic Rock der 1960er mit Synthesizern und Tanzmusik. Hinter dem Bandnamen steckt vor allem ein Musiker, Kevin Parker, der fast alle Instrumente selbst einspielt.</p>''')}
{stil("Blues- und Retro-Rock", "ab ca. 2010", '''
<p>Andere Bands kehren zum handgemachten Rock zurück. The Black Keys spielen rauen Bluesrock. Royal Blood aus England sind ein Duo aus E-Bass und Schlagzeug, ganz ohne Gitarre: Der Bass wird mit Effekten so verfremdet, dass er wie Bass und Gitarre gleichzeitig klingt. Greta Van Fleet aus den USA klingen so sehr nach Led Zeppelin, dass viele Hörer*innen sie zunächst für eine Band aus den 1970ern halten. 2019 gewinnen sie einen Grammy für das beste Rockalbum.</p>''')}
{stil("Metal", "ab ca. 2010", '''
<p>Metal bleibt eine große, weltweite Szene mit eigenen Festivals, zum Beispiel dem Wacken Open Air in Schleswig-Holstein. Bring Me the Horizon aus England entwickeln sich vom harten <span class="fachwort">Metalcore</span> (Metal mit Hardcore-Punk und Brüllgesang) zu einem Mix aus Metal, Pop und Elektronik. Die schwedische Band Ghost tritt mit Masken und Kostümen auf. Babymetal aus Japan verbinden Heavy Metal mit japanischer Popmusik.</p>''')}

<h2>Musikalische Merkmale der 2010er</h2>
<ul>
  <li><strong>Mischung:</strong> Die Grenzen zwischen Rock, Pop, Elektronik und Hip-Hop verschwimmen. Viele Rocksongs haben kaum noch E-Gitarren.</li>
  <li><strong>Retro:</strong> Viele Bands greifen bewusst Klänge der 1960er und 1970er auf, mischen sie aber mit moderner Technik.</li>
  <li><strong>Stampfen und Klatschen:</strong> Einfache, wuchtige Rhythmen statt aufwendiger Schlagzeugbegleitung.</li>
  <li><strong>Kleine Besetzungen:</strong> Duos wie Royal Blood oder Twenty One Pilots klingen dank Effekten und Elektronik wie eine ganze Band.</li>
  <li><strong>Kürzere Einleitungen:</strong> Beim Streaming zählt ein Song erst als gehört, wenn er mindestens 30 Sekunden lief. Deshalb beginnen viele Songs schnell mit Gesang oder Refrain, lange Gitarren-Intros werden seltener.</li>
  <li><strong>Persönliche Texte:</strong> Viele Songs handeln von Ängsten, Druck und psychischer Gesundheit.</li>
</ul>

<h2>Wichtige Vertreter*innen</h2>
{leute(
 ("Imagine Dragons", "US-Band mit großen, stampfenden Refrains, eine der erfolgreichsten Rockbands des Jahrzehnts."),
 ("Twenty One Pilots", "Duo, das Rock, Pop, Rap und Elektronik mischt. Ihr Song <em>Stressed Out</em> erzählt vom Druck, erwachsen zu werden."),
 ("Arctic Monkeys", "Die britische Band aus den 2000ern bleibt erfolgreich und erfindet ihren Klang immer wieder neu."),
 ("Tame Impala", "Projekt von Kevin Parker aus Australien: Psychedelic Rock mit Synthesizern."),
 ("The Black Keys", "US-Duo aus Gitarre und Schlagzeug mit rauem Bluesrock."),
 ("Royal Blood", "Britisches Duo aus E-Bass und Schlagzeug, ganz ohne Gitarre."),
 ("Paramore", "Die Band um Hayley Williams wechselt vom Pop-Punk zu tanzbarem Pop-Rock mit Synthesizern."),
 ("St. Vincent", "Gitarristin und Sängerin Annie Clark. Sie gewann als eine der wenigen Frauen einen Grammy in einer Rock-Kategorie."),
 ("Wolf Alice", "Britische Band mit der Sängerin Ellie Rowsell. 2018 gewann sie den Mercury Prize für das beste britische Album."),
 ("Ghost", "Schwedische Metal-Band, die mit Masken, Kostümen und eingängigen Melodien auftritt."),
)}

<div class="wusstest"><strong>Rock in Deutschland</strong>
<ul>
  <li><strong>Die Toten Hosen</strong> landen 2012 mit <em>Tage wie diese</em> einen ihrer größten Hits. Das Lied wird in Fußballstadien und auf Feiern gesungen.</li>
  <li><strong>Kraftklub</strong> aus Chemnitz verbinden Indie-Rock, Punk und Sprechgesang auf Deutsch.</li>
  <li><strong>AnnenMayKantereit</strong> aus Köln werden durch Straßenmusik und YouTube-Videos bekannt, ohne Plattenfirma.</li>
  <li><strong>Jennifer Rostock</strong> mit der Sängerin Jennifer Weist verbinden Rock, Punk und Elektronik.</li>
  <li><strong>Rammstein</strong> bleiben weltweit eine der größten Livebands. Ihre Konzerte sind riesige Shows mit Feuer und Pyrotechnik.</li>
</ul></div>

<h2>Technische Entwicklungen</h2>
{technik(
 ("ab 2010", "Streaming setzt sich durch", "Dienste wie Spotify (in Deutschland seit 2012), Apple Music und YouTube werden zur wichtigsten Art, Musik zu hören. Im Jahr 2018 verdient die Musikbranche in Deutschland zum ersten Mal mit Streaming mehr Geld als mit CDs und Schallplatten zusammen. Musikerinnen und Musiker bekommen pro gehörtem Song allerdings nur sehr wenig Geld."),
 ("ab 2010", "Playlists und Algorithmen", "Streamingdienste stellen Playlists zusammen und schlagen Songs vor, die zum eigenen Geschmack passen sollen. Ein Computerprogramm (Algorithmus) entscheidet mit, welche Musik viele Menschen entdecken."),
 ("2010", "Soziale Medien", "Über Instagram (ab 2010), YouTube und später TikTok zeigen Bands ihren Alltag, kündigen Konzerte an und sprechen direkt mit Fans. Ein kurzer Ausschnitt, der sich viral verbreitet, kann einen Song berühmt machen."),
 ("2011", "Digitale Gitarrenverstärker", "Geräte wie der Kemper Profiler aus Deutschland ahmen den Klang echter Röhrenverstärker digital nach. Gitarrist*innen können so mit einem kleinen Gerät viele berühmte Verstärkerklänge nutzen."),
 ("ab 2010", "Crowdfunding", "Bands sammeln über Internetplattformen Geld von ihren Fans, um ein Album oder eine Tour zu bezahlen, ohne Plattenfirma."),
 ("ab 2010", "Comeback der Schallplatte", "Obwohl fast alle streamen, kaufen wieder mehr Menschen Schallplatten. Viele Fans wollen ein Album zum Anfassen, mit großem Cover."),
)}

<div class="merke"><strong>Merke</strong>
<p>In den 2010ern verliert Rock seine Stellung als wichtigste Jugendmusik, Hip-Hop und Pop werden beliebter. Rock mischt sich mit Pop, Elektronik und Hip-Hop (zum Beispiel Imagine Dragons, Twenty One Pilots) oder greift Klänge der 1960er und 1970er neu auf (zum Beispiel Tame Impala, Greta Van Fleet). Streaming, Playlists und soziale Medien bestimmen, wie Musik gehört und bekannt wird. Gleichzeitig erlebt die Schallplatte ein Comeback.</p></div>

<h2>Hörtipps</h2>
{hoeren(
 ("The Black Keys", "Lonely Boy", "2011"),
 ("Kraftklub", "Songs für Liam", "2012"),
 ("Die Toten Hosen", "Tage wie diese", "2012"),
 ("Imagine Dragons", "Radioactive", "2012"),
 ("Arctic Monkeys", "Do I Wanna Know?", "2013"),
 ("Royal Blood", "Figure It Out", "2014"),
 ("Twenty One Pilots", "Stressed Out", "2015"),
 ("Tame Impala", "The Less I Know the Better", "2015"),
 ("AnnenMayKantereit", "Pocahontas", "2016"),
 ("Paramore", "Hard Times", "2017"),
 ("Greta Van Fleet", "Highway Tune", "2017"),
 ("Wolf Alice", "Don’t Delete the Kisses", "2017"),
)}
{HOER_HINWEIS}
"""
},
]


# Schlagzeug-Hörbeispiele: 16 Schritte = 16tel eines 4/4-Takts (x = Schlag)
BEATS = {
"1950": {"titel": "Rock ’n’ Roll-Shuffle", "bpm": 168, "swing": 0.66,
         "text": "Achte auf die Snare auf 2 und 4 (Backbeat) und den hüpfenden Shuffle-Rhythmus der Hi-Hat.",
         "spuren": {"Hi-Hat": "x.x.x.x.x.x.x.x.", "Snare": "....x.......x...", "Bassdrum": "x.......x......."}},
"1960": {"titel": "Beat", "bpm": 138, "swing": 0,
         "text": "Gerade Achtel auf der Hi-Hat, die Bassdrum treibt etwas mehr an als im Rock ’n’ Roll.",
         "spuren": {"Hi-Hat": "x.x.x.x.x.x.x.x.", "Snare": "....x.......x...", "Bassdrum": "x.......x.x....."}},
"1970": {"titel": "Hard Rock gegen Punk", "bpm": 100, "swing": 0, "varianten": {
             "Hard Rock": {"bpm": 100, "spuren": {"Crash": "x...............", "Hi-Hat": "..x.x.x.x.x.x.x.", "Snare": "....x.......x...", "Bassdrum": "x.x.....x.x....."}},
             "Punk": {"bpm": 184, "spuren": {"Crash": "x...............", "Hi-Hat": "x.x.x.x.x.x.x.x.", "Snare": "..x...x...x...x.", "Bassdrum": "x...x...x...x..."}}},
         "text": "Schalte um: Hard Rock ist schwer und mittelschnell, Punk sehr schnell. Beim Punk wechseln Bassdrum und Snare auf jedem Achtel."},
"1980": {"titel": "Drumcomputer mit Hall-Snare", "bpm": 118, "swing": 0, "gated": True,
         "text": "Ein Drumcomputer spielt völlig gleichmäßig. Die Snare klingt groß und hallig und wird dann plötzlich abgeschnitten (Gated Reverb). Die Hi-Hat spielt Sechzehntel.",
         "spuren": {"Hi-Hat": "xxxxxxxxxxxxxxxx", "Snare": "....x.......x...", "Bassdrum": "x.......x.x....."}},
"1990": {"titel": "Grunge: leise Strophe, lauter Refrain", "bpm": 116, "swing": 0, "varianten": {
             "Strophe (leise)": {"bpm": 116, "laut": 0.45, "spuren": {"Hi-Hat": "x.x.x.x.x.x.x.x.", "Snare": "....x.......x...", "Bassdrum": "x.......x......."}},
             "Refrain (laut)": {"bpm": 116, "laut": 1.0, "spuren": {"Crash": "x.......x.......", "Hi-Hat": "", "Snare": "....x.......x...", "Bassdrum": "x.x.....x.xx...."}}},
         "text": "Schalte zwischen Strophe und Refrain um und höre, wie sich Lautstärke und Spielweise ändern."},
"2000": {"titel": "Indie-Rock zum Tanzen", "bpm": 126, "swing": 0,
         "text": "Die Bassdrum spielt auf jeder Zählzeit (Four-on-the-floor), die offene Hi-Hat jeweils dazwischen.",
         "spuren": {"Hi-Hat offen": "..x...x...x...x.", "Snare": "....x.......x...", "Bassdrum": "x...x...x...x..."}},
"2010": {"titel": "Stampfen und Klatschen", "bpm": 92, "swing": 0,
         "text": "Viele Rocksongs der 2010er setzen auf einfache, wuchtige Rhythmen: tiefe Trommeln und Klatschen auf 2 und 4, kaum Becken.",
         "spuren": {"Klatschen": "....x.......x...", "Tom": "x.....x.x.....x.", "Bassdrum": "x.....x.x......."}},
}
