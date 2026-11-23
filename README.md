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

## Lerntexte freischalten (für Lehrkräfte)

In [`freigabe.json`](freigabe.json) steht für jeden Lerntext `true` (sichtbar) oder `false` (gesperrt). Datei auf GitHub öffnen, auf den Stift klicken, Wert ändern, „Commit changes“ klicken. Nach etwa zwei Minuten ist die Website aktualisiert.

## Für die Bearbeitung

- `werkzeug/texte.py`: Lerntexte und Schlagzeug-Rhythmen
- `werkzeug/zeichnungen.py`: alle Zeichnungen und Schaubilder
- `werkzeug/bauen.py`: erzeugt die Seiten (`cd werkzeug && python3 bauen.py`)
- `assets/rock.js`: Schlagzeug-Hörbeispiele
- `assets/style.css`: Design (wie Musik Klasse 10)

Schriften: Atkinson Hyperlegible, Bricolage Grotesque und Caveat (SIL Open Font License, siehe `assets/fonts`).
