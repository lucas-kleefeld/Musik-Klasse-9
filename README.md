# Musik Klasse 9 – Rockgeschichte

Lerntexte zur Entwicklung der Rockmusik von den 1950ern bis zu den 2010ern. Jeder Lerntext stellt ein Jahrzehnt vor:

- die wichtigsten **Stilrichtungen** und ihre **musikalischen Merkmale**,
- bekannte **Vertreter*innen**, auch aus Deutschland,
- **technische Entwicklungen** (Instrumente, Studiotechnik, Tonträger, Medien),
- **Hörtipps** (nur Titel, die Seite spielt keine Aufnahmen ab),
- ein **Schlagzeug-Hörbeispiel** mit dem typischen Rhythmus des Jahrzehnts. Die Klänge erzeugt der Browser selbst.

| Nr. | Lerntext | Stilrichtungen |
|---|---|---|
| 1 | Die 1950er | Rock ’n’ Roll |
| 2 | Die 1960er | Beat, Folk-Rock, Psychedelic Rock |
| 3 | Die 1970er | Hard Rock, Heavy Metal, Progressive Rock, Glam Rock, Punk, Krautrock |
| 4 | Die 1980er | New Wave, Thrash und Hair Metal, Neue Deutsche Welle |
| 5 | Die 1990er | Grunge, Alternative, Britpop, Crossover und Nu Metal, Pop-Punk |
| 6 | Die 2000er | Garage-Rock-Revival, Indie, Pop-Punk und Emo, Rock im Internet |
| 7 | Die 2010er | Pop-Rock und Stadionrock, Indie und Retro-Psychedelic, Blues- und Retro-Rock, Metal, Rock im Streaming-Zeitalter |

Die Website: `index.html` (über GitHub Pages veröffentlicht). Keine Anmeldung, keine Datenübertragung, keine Inhalte von fremden Servern. Alle Zeichnungen sind selbst erstellt.

## Übungen und Probearbeit

- **Üben zu jedem Jahrzehnt** (`uebungen/1950er.html` bis `uebungen/2010er.html`): ein Quiz mit 8 Single-Choice-Fragen, eine Aufgabe zum Nennen von Bands und Musiker*innen (die Eingaben werden mit den Namen aus dem Lerntext verglichen) und eine Schreibübung „Das Jahrzehnt beschreiben“ mit Checkliste und Mustertext. Rückmeldung und Lösungen gibt es erst, wenn eine Übung vollständig bearbeitet ist.
- **Alle Jahrzehnte gemischt** (`uebungen/gemischt.html`): Aussagen und Namen dem richtigen Jahrzehnt zuordnen, zu jedem Jahrzehnt einen Namen nennen.
- **Probearbeit** (`kursarbeit/probearbeit.html`, 30 Minuten, 30 Punkte, zwei A4-Seiten): Single Choice (12 P.), Bands und Musiker*innen nennen (8 P.), ein Jahrzehnt beschreiben (10 P., Wahl zwischen den 1950ern und den 1980ern). Lösung mit Erwartungshorizont: `kursarbeit/probearbeit-loesung.html`.
- **Probearbeit online** (`kursarbeit/probearbeit-online.html`): dieselben Aufgaben am Gerät. Aufgabe 1 und 2 werden automatisch ausgewertet, Aufgabe 3 bewerten die Schüler*innen nach dem Erwartungshorizont selbst. Am Ende steht die Gesamtpunktzahl. Eine 30-Minuten-Uhr lässt sich starten. Nichts wird gespeichert oder übertragen.

Übungen gibt es nur zu freigeschalteten Lerntexten. Inhalte: `werkzeug/uebungen_daten.py` und `werkzeug/probearbeit.py`, Logik: `assets/uebungen.js`.

## Lerntexte freischalten (für Lehrkräfte)

In [`freigabe.json`](freigabe.json) steht für jeden Lerntext `true` (sichtbar) oder `false` (gesperrt). Datei auf GitHub öffnen, auf den Stift klicken, Wert ändern, „Commit changes“ klicken. Nach etwa zwei Minuten ist die Website aktualisiert.

## Bewertungsbögen für die Vorträge (für Lehrkräfte)

[`bewertungsbogen.html`](bewertungsbogen.html) enthält einen Bogen zum Ankreuzen pro Jahrzehnt (je eine A4-Seite): oben zum Abhaken, was genannt wird, unten die Kriterien aus dem Arbeitsauftrag mit 0 bis 3 Punkten (max. 54). Auf der Website: `…/bewertungsbogen.html` öffnen und „Alle Bögen drucken“. Die Seite ist nicht verlinkt.

**Am Gerät bewerten:** [`bewertung.html`](bewertung.html) öffnen. Pro Schüler*in Jahrzehnt wählen, abhaken, Kriterien antippen; die Punkte werden zusammengezählt. Jede Bewertung lässt sich als ausgefüllter Bogen drucken, alle zusammen als CSV-Tabelle herunterladen. Gespeichert wird nur im Browser des Geräts (nichts wird übertragen); deshalb ab und zu „Sicherung herunterladen“.

## Für die Bearbeitung

- `werkzeug/texte.py`: Lerntexte und Schlagzeug-Rhythmen
- `werkzeug/zeichnungen.py`: alle Zeichnungen und Schaubilder
- `werkzeug/bewertungsbogen.py`: erzeugt die Bewertungsbögen und die Lehrerseite `bewertung.html` (Logik in `assets/bewertung.js`) (`python3 bewertungsbogen.py`)
- `werkzeug/bauen.py`: erzeugt die Seiten (`cd werkzeug && python3 bauen.py`)
- `assets/rock.js`: Schlagzeug-Hörbeispiele
- `assets/style.css`: Design (wie Musik Klasse 10)

Schriften: Atkinson Hyperlegible, Bricolage Grotesque und Caveat (SIL Open Font License, siehe `assets/fonts`).
