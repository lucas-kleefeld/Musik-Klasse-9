"""Eigene Zeichnungen (Skizzenheft-Stil): Instrumente, Geräte, Schaubilder."""
import hashlib, math


def deko(viewbox, inhalt, klasse="ill"):
    return f'<svg class="{klasse}" viewBox="{viewbox}" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg">{inhalt}</svg>'


def svg(viewbox, inhalt, titel, beschreibung="", klasse="ill"):
    vid = "i" + hashlib.md5(titel.encode()).hexdigest()[:8]
    desc = f'<desc id="{vid}d">{beschreibung}</desc>' if beschreibung else ""
    return (f'<svg class="{klasse}" viewBox="{viewbox}" role="img" aria-labelledby="{vid}t{" " + vid + "d" if desc else ""}" xmlns="http://www.w3.org/2000/svg">'
            f'<title id="{vid}t">{titel}</title>{desc}{inhalt}</svg>')


def text(x, y, t, klasse="h", anker="middle", drehung=0):
    rot = f' transform="rotate({drehung} {x} {y})"' if drehung else ""
    return f'<text class="{klasse}" x="{x}" y="{y}" text-anchor="{anker}"{rot}>{t}</text>'


def pfeil(x1, y1, x2, y2, klasse="s2", bogen=0):
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2 - bogen
    ang = math.atan2(y2 - my, x2 - mx)
    a1 = (x2 - 9 * math.cos(ang - 0.45), y2 - 9 * math.sin(ang - 0.45))
    a2 = (x2 - 9 * math.cos(ang + 0.45), y2 - 9 * math.sin(ang + 0.45))
    return (f'<path class="{klasse}" fill="none" d="M{x1} {y1} Q {mx} {my} {x2} {y2}"/>'
            f'<path class="{klasse}" fill="none" d="M{a1[0]:.1f} {a1[1]:.1f} L {x2} {y2} L {a2[0]:.1f} {a2[1]:.1f}"/>')


def blob(x, y, rx, ry, fill, drehung=0):
    return (f'<path transform="translate({x} {y}) rotate({drehung})" class="{fill}" '
            f'd="M{-rx} 0 C {-rx} {-ry * 0.9:.1f}, {-rx * 0.3:.1f} {-ry}, {rx * 0.2:.1f} {-ry} C {rx * 0.9:.1f} {-ry}, {rx} {-ry * 0.4:.1f}, {rx} {ry * 0.1:.1f} '
            f'C {rx} {ry * 0.8:.1f}, {rx * 0.4:.1f} {ry}, {-rx * 0.1:.1f} {ry} C {-rx * 0.8:.1f} {ry}, {-rx} {ry * 0.6:.1f}, {-rx} 0 Z"/>')


def funkeln(x, y, s=1.0, klasse="k-bernstein"):
    return f'<path transform="translate({x} {y}) scale({s})" class="s2 {klasse}" d="M0 -8 V8 M-8 0 H8 M-5 -5 L5 5 M5 -5 L-5 5" fill="none"/>'


def _g(x, y, s, inhalt, drehung=0):
    return f'<g transform="translate({x} {y}) rotate({drehung}) scale({s})">{inhalt}</g>'


def note8(x, y, s=1.0):
    """Achtelnote als Deko"""
    return _g(x, y, s, '<ellipse class="d" cx="0" cy="0" rx="7" ry="5" transform="rotate(-20)"/>'
                       '<path class="s" fill="none" d="M6 -2 V -34 q 4 10 14 14"/>')


# ---------------------------------------------------------------- Instrumente und Geräte
def gitarre(x, y, s=1.0, farbe="f-rosa-tief", drehung=-30):
    """E-Gitarre mit Massivkorpus (eigene, allgemeine Form)"""
    i = (f'<path class="s {farbe}" d="M-40 10 C -62 -18, -38 -46, -12 -34 C 0 -46, 18 -44, 22 -30 C 40 -40, 60 -24, 52 2 '
         f'C 46 34, 10 48, -14 42 C -36 38, -26 26, -40 10 Z"/>'
         f'<path class="s2 f-weiss" d="M-24 4 C -20 -10, 4 -16, 16 -6 C 22 8, 8 22, -8 22 C -20 22, -26 14, -24 4 Z"/>'
         f'<rect class="s2 f-sand" x="-4" y="-150" width="16" height="140" rx="3"/>'
         + "".join(f'<line class="s2" x1="-4" y1="{-140 + k * 16}" x2="12" y2="{-140 + k * 16}"/>' for k in range(8)) +
         f'<path class="s f-sand" d="M-8 -150 L -6 -186 L 18 -186 L 16 -150 Z"/>'
         + "".join(f'<circle class="s2 f-weiss" cx="{-12 if k < 3 else 24}" cy="{-178 + (k % 3) * 11}" r="3.5"/>' for k in range(6)) +
         f'<rect class="d" x="-10" y="-8" width="28" height="6" rx="2"/><rect class="d" x="-10" y="6" width="28" height="6" rx="2"/>'
         f'<rect class="s2 f-papier" x="-8" y="22" width="24" height="5" rx="2"/>'
         f'<circle class="s2 f-papier" cx="30" cy="16" r="5"/><circle class="s2 f-papier" cx="22" cy="30" r="5"/>'
         + "".join(f'<line class="s2" stroke-width="0.9" x1="{-1 + k * 2}" y1="-182" x2="{-1 + k * 2}" y2="25"/>' for k in range(6)))
    return _g(x, y, s, i, drehung)


def single(x, y, s=1.0, etikett="f-gelb"):
    """Schallplatte (Single)"""
    i = (f'<circle class="s d" cx="0" cy="0" r="50"/>'
         + "".join(f'<circle fill="none" stroke="var(--tinte-weich)" stroke-width="0.8" cx="0" cy="0" r="{r}"/>' for r in (44, 38, 32, 26)) +
         f'<circle class="s2 {etikett}" cx="0" cy="0" r="19"/><circle class="s2 f-papier" cx="0" cy="0" r="7"/>')
    return _g(x, y, s, i)


def jukebox(x, y, s=1.0):
    i = ('<path class="s f-rosa" d="M-55 70 V -20 C -55 -80, 55 -80, 55 -20 V 70 Z"/>'
         '<path class="s2 f-gelb" d="M-40 -18 C -40 -60, 40 -60, 40 -18 Z"/>'
         + "".join(f'<path class="s2" fill="none" d="M{-30 + k * 15} -20 V -{44 - abs(k - 2) * 5}"/>' for k in range(5)) +
         '<rect class="s2 f-weiss" x="-38" y="-6" width="76" height="34" rx="4"/>'
         + "".join(f'<rect class="s2 f-gelb-weich" x="{-34 + k * 18}" y="0" width="14" height="10" rx="2"/>' for k in range(4))
         + "".join(f'<rect class="s2 f-gelb-weich" x="{-34 + k * 18}" y="14" width="14" height="10" rx="2"/>' for k in range(4)) +
         '<rect class="s2 f-papier" x="-38" y="36" width="76" height="26" rx="6"/>'
         + "".join(f'<line class="s2" x1="-30" y1="{42 + k * 7}" x2="30" y2="{42 + k * 7}"/>' for k in range(3)))
    return _g(x, y, s, i)


def verstaerker(x, y, s=1.0, farbe="f-sand", turm=True):
    """Röhrenverstärker-Turm: Topteil und Box"""
    i = ""
    if turm:
        i += ('<rect class="s f-blau-weich" x="-60" y="-10" width="120" height="110" rx="6"/>'
              '<rect class="s2 f-papier" x="-52" y="-2" width="104" height="94" rx="4"/>'
              + "".join(f'<circle class="s2 f-weiss" cx="{-26 + 52 * (k % 2)}" cy="{22 + 46 * (k // 2)}" r="20"/>'
                        f'<circle class="s2 d" cx="{-26 + 52 * (k % 2)}" cy="{22 + 46 * (k // 2)}" r="6"/>' for k in range(4)))
    i += (f'<rect class="s {farbe}" x="-60" y="-50" width="120" height="38" rx="6"/>'
          f'<rect class="s2 f-gelb" x="-52" y="-44" width="104" height="10" rx="3"/>'
          + "".join(f'<circle class="s2 f-weiss" cx="{-42 + k * 16}" cy="-22" r="5"/>' for k in range(6)))
    return _g(x, y, s, i)


def mikrofon(x, y, s=1.0):
    i = ('<line class="s" x1="0" y1="0" x2="0" y2="140"/><path class="s" fill="none" d="M-30 140 H 30"/>'
         '<rect class="s f-sand" x="-9" y="-20" width="18" height="30" rx="4"/>'
         '<circle class="s f-papier" cx="0" cy="-34" r="18"/>'
         + "".join(f'<line class="s2" x1="-14" y1="{-42 + k * 8}" x2="14" y2="{-42 + k * 8}"/>' for k in range(3)))
    return _g(x, y, s, i)


def synthesizer(x, y, s=1.0):
    weiss = "".join(f'<rect class="s2 f-weiss" x="{-110 + k * 20}" y="0" width="20" height="44"/>' for k in range(11))
    schwarz = "".join(f'<rect class="d" x="{-110 + k * 20 + 13}" y="0" width="13" height="27"/>' for k in range(10) if k % 7 not in (2, 6))
    knoepfe = "".join(f'<circle class="s2 f-gelb" cx="{-96 + k * 24}" cy="-30" r="7"/><line class="s2" x1="{-96 + k * 24}" y1="-30" x2="{-96 + k * 24 + 4}" y2="-35"/>' for k in range(9))
    i = ('<path class="s f-sand" d="M-120 -10 L -116 -60 H 116 L 120 -10 Z"/>'
         '<rect class="s f-sand" x="-122" y="-10" width="244" height="62" rx="5"/>'
         + knoepfe + weiss + schwarz +
         '<rect class="s2 f-blau" x="-118" y="-56" width="40" height="12" rx="2"/>')
    return _g(x, y, s, i)


def kassette(x, y, s=1.0, farbe="f-blau"):
    i = (f'<rect class="s {farbe}" x="-60" y="-38" width="120" height="76" rx="7"/>'
         '<rect class="s2 f-weiss" x="-48" y="-28" width="96" height="40" rx="5"/>'
         '<rect class="s2 f-papier" x="-28" y="-18" width="56" height="20" rx="8"/>'
         '<circle class="s2 f-weiss" cx="-17" cy="-8" r="7"/><circle class="s2 f-weiss" cx="17" cy="-8" r="7"/>'
         '<path class="s2 f-papier" d="M-36 38 L -30 20 H 30 L 36 38"/>'
         '<line class="s2" x1="-40" y1="-22" x2="-14" y2="-22"/>')
    return _g(x, y, s, i)


def walkman(x, y, s=1.0):
    i = ('<rect class="s f-blau-tief" x="-44" y="-62" width="88" height="124" rx="10"/>'
         '<rect class="s2 f-papier" x="-34" y="-46" width="68" height="46" rx="5"/>'
         '<circle class="s2 f-weiss" cx="-14" cy="-24" r="6"/><circle class="s2 f-weiss" cx="14" cy="-24" r="6"/>'
         + "".join(f'<rect class="s2 f-sand" x="{-34 + k * 18}" y="12" width="14" height="10" rx="2"/>' for k in range(4)) +
         '<path class="s" fill="none" d="M44 -40 C 90 -40, 90 -110, 40 -120 C -10 -130, -40 -110, -50 -80"/>'
         '<rect class="s f-rosa" x="-62" y="-90" width="18" height="26" rx="8"/>')
    return _g(x, y, s, i)


def fernseher(x, y, s=1.0, bild=""):
    i = ('<rect class="s f-sand" x="-80" y="-60" width="160" height="120" rx="14"/>'
         '<rect class="s2 f-blau-weich" x="-66" y="-48" width="104" height="90" rx="16"/>'
         '<circle class="s2 f-weiss" cx="60" cy="-30" r="8"/><circle class="s2 f-weiss" cx="60" cy="-4" r="8"/>'
         + "".join(f'<line class="s2" x1="52" y1="{20 + k * 7}" x2="68" y2="{20 + k * 7}"/>' for k in range(3)) +
         '<path class="s" fill="none" d="M-20 -60 L -44 -100 M 20 -60 L 44 -100"/>'
         '<path class="s" fill="none" d="M-50 60 L -56 74 M 50 60 L 56 74"/>' + bild)
    return _g(x, y, s, i)


def cd(x, y, s=1.0):
    i = ('<circle class="s f-blau-weich" cx="0" cy="0" r="48"/>'
         '<path fill="none" stroke="var(--ill-rosa-tief)" stroke-width="7" opacity="0.7" d="M-30 -30 A 42 42 0 0 1 28 -32"/>'
         '<path fill="none" stroke="var(--ill-gelb)" stroke-width="7" opacity="0.9" d="M-36 -18 A 40 40 0 0 1 -26 -32"/>'
         '<path fill="none" stroke="var(--ill-gruen)" stroke-width="7" opacity="0.9" d="M30 28 A 42 42 0 0 1 -20 38"/>'
         '<circle class="s2 f-weiss" cx="0" cy="0" r="15"/><circle class="s2 f-papier" cx="0" cy="0" r="6"/>')
    return _g(x, y, s, i)


def keytar(x, y, s=1.0):
    weiss = "".join(f'<rect class="s2 f-weiss" x="{-80 + k * 14}" y="-14" width="14" height="30"/>' for k in range(10))
    schwarz = "".join(f'<rect class="d" x="{-80 + k * 14 + 9}" y="-14" width="9" height="18"/>' for k in range(9) if k % 7 not in (2, 6))
    i = ('<path class="s f-rosa-tief" d="M-96 -24 H 70 L 130 -40 L 140 -20 L 80 24 H -96 Z"/>' + weiss + schwarz +
         '<circle class="s2 f-gelb" cx="100" cy="-14" r="5"/><circle class="s2 f-gelb" cx="116" cy="-20" r="5"/>')
    return _g(x, y, s, i, -12)


def computer(x, y, s=1.0, bild=""):
    i = ('<rect class="s f-sand" x="-80" y="-80" width="160" height="120" rx="10"/>'
         '<rect class="s2 f-blau-weich" x="-66" y="-68" width="132" height="92" rx="4"/>'
         '<path class="s f-sand" d="M-24 40 L -32 62 H 32 L 24 40 Z"/>'
         '<rect class="s f-sand" x="-100" y="66" width="200" height="22" rx="4"/>'
         + "".join(f'<line class="s2" x1="{-90 + k * 12}" y1="72" x2="{-84 + k * 12}" y2="72"/>' for k in range(15)) +
         "".join(f'<line class="s2" x1="{-90 + k * 12}" y1="80" x2="{-84 + k * 12}" y2="80"/>' for k in range(15)) + bild)
    return _g(x, y, s, i)


def wellenform(x, y, breite, hoehe, klasse="k-blau", n=60, seed=3):
    pts = []
    for k in range(n + 1):
        t = k / n
        a = hoehe * (0.35 + 0.65 * abs(math.sin(t * 7.3 + seed))) * (0.6 + 0.4 * math.sin(t * 23 + seed * 2))
        pts.append((x + t * breite, a))
    oben = " ".join(f"L {px:.1f} {y - a:.1f}" for px, a in pts)
    unten = " ".join(f"L {px:.1f} {y + a:.1f}" for px, a in reversed(pts))
    return f'<path class="s2 {klasse}" fill="none" d="M{x} {y} {oben} {unten} Z"/>'


def pedal(x, y, s=1.0, farbe="f-gruen", schrift=""):
    i = (f'<rect class="s {farbe}" x="-34" y="-50" width="68" height="100" rx="8"/>'
         '<circle class="s2 f-weiss" cx="-14" cy="-32" r="8"/><circle class="s2 f-weiss" cx="14" cy="-32" r="8"/>'
         '<circle class="s2 f-papier" cx="0" cy="26" r="12"/><circle class="d" cx="0" cy="-8" r="3"/>'
         + (text(0, 6, schrift, "hk") if schrift else ""))
    return _g(x, y, s, i)


def mp3player(x, y, s=1.0):
    i = ('<rect class="s f-weiss" x="-40" y="-70" width="80" height="140" rx="12"/>'
         '<rect class="s2 f-blau-weich" x="-30" y="-58" width="60" height="50" rx="4"/>'
         + "".join(f'<line class="s2" x1="-22" y1="{-46 + k * 10}" x2="{14 - k * 8}" y2="{-46 + k * 10}"/>' for k in range(4)) +
         '<rect class="s2 f-sand" x="-26" y="6" width="52" height="16" rx="8"/>'
         '<rect class="s2 f-sand" x="-26" y="30" width="22" height="16" rx="5"/><rect class="s2 f-sand" x="4" y="30" width="22" height="16" rx="5"/>'
         '<path class="d" d="M-19 33 V 43 L -11 38 Z"/><path class="d" d="M11 33 H 14 V 43 H 11 Z M17 33 H 20 V 43 H 17 Z"/>'
         '<path class="s" fill="none" d="M-10 70 C -14 100, -60 100, -70 80 M 10 70 C 14 100, 60 106, 74 84"/>'
         '<circle class="s2 f-weiss" cx="-72" cy="78" r="7"/><circle class="s2 f-weiss" cx="76" cy="82" r="7"/>')
    return _g(x, y, s, i)


def smartphone(x, y, s=1.0, bild=""):
    i = ('<rect class="s f-sand" x="-38" y="-72" width="76" height="144" rx="12"/>'
         '<rect class="s2 f-blau-weich" x="-30" y="-58" width="60" height="110" rx="4"/>'
         '<circle class="s2 f-weiss" cx="0" cy="62" r="5"/>' + bild)
    return _g(x, y, s, i)


def laptop(x, y, s=1.0, bild=""):
    i = ('<path class="s f-sand" d="M-90 -66 H 90 V 40 H -90 Z"/>'
         '<rect class="s2 f-blau-weich" x="-80" y="-58" width="160" height="90" rx="3"/>'
         '<path class="s f-sand" d="M-100 40 H 100 L 112 56 H -112 Z"/>' + bild)
    return _g(x, y, s, i)


def schlagzeug(x, y, s=1.0):
    i = ('<ellipse class="s f-rosa" cx="0" cy="20" rx="44" ry="44"/><ellipse class="s2 f-weiss" cx="0" cy="20" rx="30" ry="30"/>'
         '<rect class="s f-rosa" x="-90" y="-10" width="40" height="30" rx="4"/><ellipse class="s2 f-weiss" cx="-70" cy="-10" rx="20" ry="6"/>'
         '<rect class="s f-rosa" x="54" y="0" width="40" height="40" rx="4"/><ellipse class="s2 f-weiss" cx="74" cy="0" rx="20" ry="6"/>'
         '<line class="s" x1="-110" y1="-40" x2="-110" y2="64"/><ellipse class="s2 f-gelb" cx="-110" cy="-42" rx="26" ry="6"/>'
         '<line class="s" x1="110" y1="-60" x2="110" y2="64"/><ellipse class="s2 f-gelb" cx="110" cy="-62" rx="30" ry="7"/>')
    return _g(x, y, s, i)


def bass(x, y, s=1.0, farbe="f-blau-tief", drehung=-30):
    """E-Bass: langer Hals, vier Saiten"""
    i = (f'<path class="s {farbe}" d="M-36 14 C -56 -14, -40 -40, -14 -32 C -2 -54, 26 -50, 22 -30 C 44 -34, 56 -14, 48 8 '
         'C 42 36, 8 48, -14 44 C -34 40, -24 28, -36 14 Z"/>'
         '<rect class="s2 f-sand" x="-4" y="-190" width="16" height="182" rx="3"/>'
         + "".join(f'<line class="s2" x1="-4" y1="{-180 + k * 20}" x2="12" y2="{-180 + k * 20}"/>' for k in range(9)) +
         '<path class="s f-sand" d="M-6 -190 L -4 -226 L 16 -226 L 14 -190 Z"/>'
         '<rect class="d" x="-10" y="0" width="28" height="7" rx="2"/>'
         + "".join(f'<line class="s2" stroke-width="0.9" x1="{0 + k * 3}" y1="-222" x2="{0 + k * 3}" y2="24"/>' for k in range(4)))
    return _g(x, y, s, i, drehung)


def blume(x, y, s=1.0):
    i = "".join(f'<ellipse class="s2 f-rosa" cx="0" cy="-26" rx="13" ry="22" transform="rotate({k * 60})"/>' for k in range(6))
    return _g(x, y, s, i + '<circle class="s2 f-gelb" cx="0" cy="0" r="14"/>')


def kopfhoerer(x, y, s=1.0, farbe="f-rosa-tief"):
    i = ('<path class="s" fill="none" stroke-width="7" d="M-52 10 C -56 -70, 56 -70, 52 10"/>'
         f'<rect class="s {farbe}" x="-66" y="-6" width="26" height="50" rx="12"/><rect class="s {farbe}" x="40" y="-6" width="26" height="50" rx="12"/>'
         '<rect class="s2 f-papier" x="-48" y="2" width="10" height="34" rx="5"/><rect class="s2 f-papier" x="38" y="2" width="10" height="34" rx="5"/>')
    return _g(x, y, s, i)


def wiedergabe(breite=60):
    """Streaming-App auf dem Smartphone-Bildschirm"""
    return ('<rect class="s2 f-gelb" x="-24" y="-50" width="48" height="44" rx="4"/>'
            '<path class="d" d="M-6 -38 V -18 L 10 -28 Z"/>'
            '<line class="s2" x1="-24" y1="6" x2="24" y2="6"/><line class="s2 k-rosa" stroke-width="3" x1="-24" y1="6" x2="2" y2="6"/>'
            + "".join(f'<rect class="s2 f-weiss" x="-24" y="{16 + k * 11}" width="48" height="7" rx="3"/>' for k in range(3)))


# ---------------------------------------------------------------- Logo, Symbole, Köpfe
LOGO = deko("0 0 40 40", '<circle class="s2 f-gelb" cx="20" cy="20" r="17"/>'
            '<path class="d" d="M12 30 L 22 9 L 25 10 L 15 31 Z"/><circle class="s2 f-rosa-tief" cx="13" cy="29" r="6"/>')

SYMBOLE = {
    "1950": lambda: single(32, 32, 0.52),
    "1960": lambda: verstaerker(32, 30, 0.38),
    "1970": lambda: kassette(32, 32, 0.42, "f-gruen"),
    "1980": lambda: cd(32, 32, 0.56),
    "1990": lambda: pedal(32, 32, 0.5, "f-rosa"),
    "2000": lambda: mp3player(32, 28, 0.34),
    "2010": lambda: kopfhoerer(32, 34, 0.42),
}


def symbol(name):
    return deko("0 0 64 64", SYMBOLE[name]())


def kopf(jahrzehnt):
    k = {
        "1950": single(150, 130, 1.3) + jukebox(330, 120, 1.25) + gitarre(500, 190, 0.85, "f-rosa-tief", -25)
                + note8(240, 60, 1.1) + note8(420, 40, 0.9) + funkeln(600, 50),
        "1960": verstaerker(150, 150, 0.95) + gitarre(300, 210, 0.85, "f-gelb", 20) + mikrofon(430, 90, 0.95)
                + blume(560, 120, 1.2) + blume(600, 210, 0.6) + funkeln(520, 40),
        "1970": synthesizer(190, 160, 1.05) + kassette(470, 110, 1.15) + funkeln(600, 200) + note8(380, 210, 0.9),
        "1980": fernseher(150, 135, 1.0, wellenform(-58, -3, 80, 14, "k-rosa", 30, 2)) + cd(330, 120, 1.15)
                + keytar(510, 140, 0.85) + funkeln(260, 40) + funkeln(610, 60),
        "1990": computer(160, 120, 0.95, wellenform(-56, -24, 112, 26, "k-blau", 50)) + pedal(330, 160, 1.0, "f-rosa", "")
                + gitarre(470, 220, 0.85, "f-blau", 18) + cd(590, 90, 0.7),
        "2000": laptop(160, 140, 1.0, wellenform(-70, -14, 140, 22, "k-gruen", 50, 5)) + mp3player(360, 110, 0.95)
                + smartphone(520, 130, 1.05, ''.join(f'<rect class="s2 f-gelb" x="-22" y="{-48 + k * 24}" width="44" height="16" rx="3"/>' for k in range(4))),
        "2010": smartphone(150, 130, 1.1, wiedergabe()) + kopfhoerer(150, 70, 1.15) + single(350, 125, 1.25, "f-rosa")
                + pedal(510, 150, 1.05, "f-blau-weich") + note8(440, 50, 1.0) + funkeln(600, 60) + funkeln(260, 30),
    }[jahrzehnt]
    return deko("0 0 640 260", k)


def hero_bild():
    i = (verstaerker(110, 190, 0.85) + gitarre(250, 250, 0.95, "f-rosa-tief", -18) + single(400, 110, 0.95)
         + kassette(520, 230, 0.75) + cd(560, 100, 0.8) + note8(320, 80, 1.1) + note8(470, 50, 0.9) + funkeln(60, 60) + funkeln(620, 180))
    return '<div class="hero-bild">' + deko("0 0 660 320", i) + '</div>'


# ---------------------------------------------------------------- Schaubilder
def zeitstrahl():
    """Stammbaum der Rockmusik 1950 bis 2020"""
    x0, x1 = 70, 930
    def xj(j): return x0 + (j - 1950) / 70 * (x1 - x0)
    i = f'<line class="s" x1="{x0}" y1="40" x2="{x1}" y2="40"/>'
    for j in range(1950, 2021, 10):
        i += f'<line class="s2" x1="{xj(j):.0f}" y1="32" x2="{xj(j):.0f}" y2="48"/>' + text(xj(j), 26, f"{j}", "hk")
        if j < 2020:
            i += f'<line class="s2 gestrichelt" stroke="var(--linie)" x1="{xj(j):.0f}" y1="50" x2="{xj(j):.0f}" y2="470"/>'
    stile = [
        # Name, von, bis, Zeile, Farbe
        ("Rock ’n’ Roll", 1954, 1962, 0, "f-gelb"),
        ("Beat", 1960, 1967, 1, "f-rosa"),
        ("Folk-Rock", 1965, 1972, 2, "f-gruen-weich"),
        ("Psychedelic Rock", 1966, 1972, 0, "f-blau"),
        ("Hard Rock", 1968, 1990, 3, "f-sand"),
        ("Heavy Metal", 1970, 2020, 4, "f-blau-tief"),
        ("Progressive Rock", 1969, 1978, 1, "f-gruen"),
        ("Glam Rock", 1971, 1976, 2, "f-rosa-tief"),
        ("Punk", 1975, 1980, 5, "f-rosa"),
        ("New Wave", 1978, 1986, 6, "f-gelb"),
        ("Neue Deutsche Welle", 1979, 1984, 7, "f-gelb-weich"),
        ("Hair Metal", 1982, 1991, 2, "f-rosa-tief"),
        ("Alternative und Indie", 1985, 2020, 0, "f-gruen-weich"),
        ("Grunge", 1989, 1996, 5, "f-sand"),
        ("Britpop", 1993, 1998, 6, "f-blau"),
        ("Nu Metal", 1996, 2004, 3, "f-blau"),
        ("Pop-Punk", 1994, 2008, 7, "f-rosa"),
        ("Garage-Revival", 2001, 2008, 1, "f-gelb"),
        ("Stadion-Pop-Rock", 2009, 2020, 1, "f-rosa"),
        ("Retro-Rock", 2011, 2020, 2, "f-sand"),
    ]
    zeilen_ende = []
    for name, a, b, z, f in sorted(stile, key=lambda t: t[1]):
        x = xj(a); w = xj(b) - x
        ende = max(x + w, x + 12 + len(name) * 8.6) + 8
        for z, e in enumerate(zeilen_ende):
            if e <= x:
                zeilen_ende[z] = ende; break
        else:
            z = len(zeilen_ende); zeilen_ende.append(ende)
        y = 64 + z * 46
        i += f'<rect class="s2 {f}" x="{x:.0f}" y="{y}" width="{w:.0f}" height="34" rx="10"/>'
        i += f'<text class="tz" x="{x + 10:.0f}" y="{y + 23}">{name}</text>'
    hoehe = 64 + len(zeilen_ende) * 46 + 10
    i = i.replace('y2="470"', f'y2="{hoehe - 10}"')
    return svg(f"0 0 960 {hoehe}", i, "Zeitstrahl der Rockmusik",
               "Die wichtigsten Stilrichtungen der Rockmusik von 1950 bis 2020 als Balken auf einem Zeitstrahl: Rock ’n’ Roll in den 1950ern, Beat, Folk-Rock und Psychedelic Rock in den 1960ern, Hard Rock, Heavy Metal, Progressive Rock, Glam Rock und Punk in den 1970ern, New Wave, Neue Deutsche Welle und Hair Metal in den 1980ern, Grunge, Britpop, Nu Metal und Pop-Punk in den 1990ern, Garage-Revival in den 2000ern, Pop-Rock, Stadionrock und Retro-Rock in den 2010ern.",
               "ill zeitstrahl")


def bluesschema():
    akk = ["C", "C", "C", "C", "F", "F", "C", "C", "G", "F", "C", "C"]
    stufe = {"C": "I", "F": "IV", "G": "V"}
    farbe = {"C": "f-gelb", "F": "f-rosa", "G": "f-blau"}
    i = ""
    for k, a in enumerate(akk):
        x, y = 45 + (k % 4) * 140, 20 + (k // 4) * 80
        i += f'<rect class="s2 {farbe[a]}" x="{x}" y="{y}" width="130" height="64" rx="10"/>'
        i += text(x + 18, y + 22, f"Takt {k + 1}", "tk", "start")
        i += text(x + 65, y + 52, f'{a} <tspan class="tk">({stufe[a]})</tspan>', "tg")
    return svg("0 0 640 264", i, "Das 12-taktige Bluesschema",
               "Zwölf Kästen in drei Reihen. Reihe 1: viermal C. Reihe 2: zweimal F, zweimal C. Reihe 3: G, F, C, C. In Stufen: I, IV und V.")


def backbeat():
    zz = ["1", "+", "2", "+", "3", "+", "4", "+"]
    i = ""
    for k, z in enumerate(zz):
        i += text(150 + k * 60, 30, z, "tg")
    reihen = [("Hi-Hat", [1] * 8, "f-gelb"), ("Snare", [0, 0, 1, 0, 0, 0, 1, 0], "f-rosa-tief"), ("Bassdrum", [1, 0, 0, 0, 1, 0, 0, 0], "f-blau-tief")]
    for r, (name, muster, f) in enumerate(reihen):
        y = 52 + r * 52
        i += text(20, y + 26, name, "tz", "start")
        for k, m in enumerate(muster):
            i += f'<rect class="s2 {f if m else "f-papier"}" x="{126 + k * 60}" y="{y}" width="48" height="40" rx="8"/>'
    i += f'<path class="s k-rosa" fill="none" d="M246 214 V 202 H 296 V 214 M 486 214 V 202 H 536 V 214"/>' + text(392, 240, "Backbeat: Betonung auf 2 und 4", "h")
    return svg("0 0 640 252", i, "Der Backbeat",
               "Raster mit den Zählzeiten 1 bis 4 und den Achteln dazwischen. Die Hi-Hat spielt alle Achtel, die Bassdrum auf 1 und 3, die Snare auf 2 und 4.")


def signalkette():
    i = gitarre(100, 200, 0.6, "f-rosa-tief", -35) + pfeil(150, 120, 225, 120) + pedal(275, 120, 0.9, "f-gruen")
    i += pfeil(320, 120, 395, 120) + verstaerker(470, 120, 0.8, turm=True)
    i += text(100, 236, "E-Gitarre", "h") + text(275, 236, "Verzerrer", "h") + text(470, 236, "Verstärker und Box", "h")
    i += text(100, 30, "schwaches Signal", "hk") + text(275, 30, "verformt den Klang", "hk") + text(470, 30, "laut", "hk")
    return svg("0 0 600 250", i, "Vom Gitarrenton zum Rocksound",
               "Die E-Gitarre erzeugt ein schwaches elektrisches Signal. Ein Verzerrer verändert den Klang. Verstärker und Lautsprecherbox machen ihn laut.")


def mehrspur():
    spuren = [("Schlagzeug", "f-rosa"), ("E-Bass", "f-blau"), ("Gitarren", "f-gelb"), ("Gesang", "f-gruen")]
    i = text(150, 30, "1950er: eine Spur", "h") + text(470, 30, "ab 1960er: mehrere Spuren", "h")
    i += f'<rect class="s2 f-sand" x="40" y="60" width="220" height="40" rx="8"/>' + text(150, 86, "alle zusammen, live", "tz")
    for k, (n, f) in enumerate(spuren):
        y = 50 + k * 46
        i += f'<rect class="s2 {f}" x="340" y="{y}" width="260" height="38" rx="8"/>' + text(352, y + 25, f"Spur {k + 1}: {n}", "tz", "start")
    i += pfeil(270, 80, 330, 80)
    i += text(470, 250, "einzeln aufnehmen, später mischen", "hk")
    i += text(150, 140, "Fehler? Alles nochmal!", "hk")
    return svg("0 0 640 264", i, "Mehrspuraufnahme",
               "Links: In den 1950ern nahm die Band oft gemeinsam auf eine einzige Spur auf. Rechts: Mit Mehrspurgeräten werden Schlagzeug, Bass, Gitarren und Gesang auf getrennte Spuren aufgenommen und später gemischt.")


def prog_punk():
    i = ""
    for x, titel, f, zeilen in [
        (20, "Progressive Rock", "f-gruen", ["Stücke oft über 10 Minuten", "schwierige Taktarten", "Synthesizer, Orgel, Orchester", "Konzeptalben", "virtuose Soli"]),
        (330, "Punk", "f-rosa", ["Songs oft unter 3 Minuten", "schnell, laut, einfach", "drei Akkorde reichen", "selbst gemacht (Do it yourself)", "wütende Texte"])]:
        i += f'<rect class="s2 {f}" x="{x}" y="20" width="290" height="240" rx="16"/>' + text(x + 145, 56, titel, "h")
        for k, z in enumerate(zeilen):
            i += text(x + 20, 96 + k * 34, "• " + z, "tz", "start")
    i += text(320, 290, "zwei Gegensätze der 1970er", "hk")
    return svg("0 0 640 300", i, "Progressive Rock und Punk im Vergleich",
               "Progressive Rock: lange Stücke, schwierige Taktarten, Synthesizer, Konzeptalben, virtuose Soli. Punk: kurze, schnelle, einfache Songs mit drei Akkorden, selbst gemacht, mit wütenden Texten.")


def midi():
    i = synthesizer(140, 120, 0.85) + pfeil(250, 110, 350, 110) + text(300, 92, "MIDI-Kabel", "hk")
    drum = ('<rect class="s f-blau-weich" x="-80" y="-50" width="160" height="100" rx="8"/>'
            + "".join(f'<rect class="s2 {"f-rosa-tief" if k in (0, 4, 10) else "f-weiss"}" x="{-70 + (k % 8) * 18}" y="{4 + (k // 8) * 20}" width="14" height="14" rx="3"/>' for k in range(16)) +
            '<rect class="s2 f-papier" x="-70" y="-40" width="70" height="26" rx="3"/>'
            + "".join(f'<circle class="s2 f-gelb" cx="{16 + k * 20}" cy="-27" r="7"/>' for k in range(3)))
    i += _g(440, 110, 1, drum)
    i += text(140, 214, "Synthesizer", "h") + text(440, 214, "Drumcomputer", "h")
    i += text(300, 246, "Geräte verschiedener Hersteller verstehen sich", "hk")
    return svg("0 0 600 260", i, "MIDI verbindet elektronische Instrumente",
               "Ein Synthesizer ist über ein MIDI-Kabel mit einem Drumcomputer verbunden. So können Geräte verschiedener Hersteller zusammenspielen.")


def lautleise():
    teile = [("Strophe", 0.35), ("Refrain", 1.0), ("Strophe", 0.35), ("Refrain", 1.0), ("Bridge", 0.55), ("Refrain", 1.0)]
    i = f'<line class="s" x1="60" y1="210" x2="610" y2="210"/><line class="s" x1="60" y1="210" x2="60" y2="30"/>'
    i += text(36, 120, "Lautstärke", "hk", "middle", -90)
    for k, (n, h) in enumerate(teile):
        x = 72 + k * 90
        hh = 160 * h
        f = "f-rosa-tief" if h == 1.0 else "f-blau-weich" if h < 0.5 else "f-gelb"
        i += f'<rect class="s2 {f}" x="{x}" y="{210 - hh:.0f}" width="80" height="{hh:.0f}" rx="6"/>' + text(x + 40, 234, n, "tz")
    i += text(560, 40, "leise", "hk", "end")
    i = i.replace(text(560, 40, "leise", "hk", "end"), "")
    i += text(112, 140, "leise", "hk") + text(202, 38, "laut", "hk")
    return svg("0 0 640 250", i, "Laut-leise-Prinzip im Grunge",
               "Balkendiagramm eines Songs: Strophen sind leise, Refrains sehr laut, die Bridge liegt dazwischen.")


def tontraeger():
    eintraege = [
        (1949, "Single (45 U/min)", lambda x: single(x, 0, 0.62)),
        (1963, "Musikkassette", lambda x: kassette(x, 0, 0.6, "f-gruen")),
        (1979, "Walkman", lambda x: walkman(x, 14, 0.5)),
        (1982, "CD", lambda x: cd(x, 0, 0.64)),
        (1995, "MP3-Datei", lambda x: _g(x, 0, 1.4, '<path class="s f-weiss" d="M-18 -24 H 8 L 18 -14 V 24 H -18 Z"/>' + text(0, 8, "mp3", "tk"))),
        (2001, "MP3-Player", lambda x: mp3player(x, -6, 0.42)),
        (2008, "Streaming", lambda x: smartphone(x, 0, 0.48, '<path class="d" d="M-10 -20 V 20 L 22 0 Z"/>')),
    ]
    i = '<line class="s" x1="30" y1="170" x2="930" y2="170"/>'
    for k, (j, n, f) in enumerate(eintraege):
        x = 75 + k * 135
        i += _g(0, 82, 1, f(x)) + f'<circle class="s2 f-gelb" cx="{x}" cy="170" r="6"/>'
        i += text(x, 202, str(j), "tg") + text(x, 230, n, "tz")
    return svg("0 0 960 250", i, "Wie Musik zu den Hörenden kommt",
               "Zeitleiste der Tonträger: Single 1949, Musikkassette 1963, Walkman 1979, CD 1982, MP3-Datei um 1995, MP3-Player um 2001, Streaming ab etwa 2008.", "ill zeitleiste")


def vertrieb():
    def kasten(x, y, t, f, w=150):
        return f'<rect class="s2 {f}" x="{x - w / 2}" y="{y - 22}" width="{w}" height="44" rx="10"/>' + text(x, y + 6, t, "tz")
    i = text(320, 26, "früher", "h")
    i += kasten(80, 60, "Band", "f-gelb", 110) + pfeil(138, 60, 178, 60) + kasten(260, 60, "Plattenfirma", "f-sand") + pfeil(338, 60, 378, 60)
    i += kasten(450, 60, "Plattenladen", "f-sand", 130) + pfeil(518, 60, 548, 60) + kasten(590, 60, "Fans", "f-blau", 80)
    i += text(320, 132, "ab den 2000ern", "h")
    i += kasten(80, 170, "Band", "f-gelb", 110) + pfeil(138, 170, 228, 170) + kasten(320, 170, "Internet", "f-gruen", 170) + pfeil(408, 170, 548, 170) + kasten(590, 170, "Fans", "f-blau", 80)
    i += text(320, 222, "MySpace, YouTube, Download, Streaming", "hk")
    return svg("0 0 660 240", i, "Der Weg der Musik früher und heute",
               "Früher: Band, Plattenfirma, Plattenladen, Fans. Ab den 2000ern: Die Band kann ihre Musik direkt über das Internet zu den Fans bringen, zum Beispiel über MySpace, YouTube, Downloads und Streaming.")


def beatband():
    i = (mikrofon(130, 70, 0.55) + gitarre(80, 190, 0.6, "f-gelb", -8) + gitarre(250, 190, 0.6, "f-rosa-tief", -8)
         + bass(400, 196, 0.5, "f-blau-tief", -8) + schlagzeug(545, 150, 0.7))
    i += text(100, 246, "Rhythmusgitarre, Gesang", "tz") + text(255, 246, "Leadgitarre", "tz") + text(400, 246, "E-Bass", "tz") + text(545, 246, "Schlagzeug", "tz")
    return svg("0 0 640 260", i, "Die Besetzung einer Beatband",
               "Rhythmusgitarre mit Gesang, Leadgitarre, E-Bass und Schlagzeug. Oft singen mehrere Bandmitglieder.")


FIGUREN = {
    "zeitstrahl": (zeitstrahl, "Die wichtigsten Stilrichtungen der Rockmusik. Die Balken zeigen ungefähr, wann ein Stil besonders wichtig war. Viele Stile gibt es bis heute."),
    "bluesschema": (bluesschema, "Das 12-taktige Bluesschema in C-Dur. Die römischen Ziffern geben die Stufe an: I = Tonika, IV = Subdominante, V = Dominante."),
    "backbeat": (backbeat, "Der typische Rock-Rhythmus: Die Snare betont die Zählzeiten 2 und 4."),
    "signalkette": (signalkette, "Der Weg des Gitarrensignals: Erst der Verstärker macht die E-Gitarre laut, der Verzerrer macht den Klang rau."),
    "beatband": (beatband, "Die klassische Besetzung einer Rockband seit den 1960ern."),
    "mehrspur": (mehrspur, "Mehrspuraufnahme: Jedes Instrument kann einzeln aufgenommen und später verändert werden."),
    "prog_punk": (prog_punk, "Progressive Rock und Punk: zwei Gegensätze der 1970er."),
    "midi": (midi, "MIDI (ab 1983): ein gemeinsamer Standard, mit dem elektronische Instrumente Daten austauschen."),
    "lautleise": (lautleise, "Typischer Aufbau eines Grunge-Songs: leise Strophen, laute Refrains."),
    "tontraeger": (tontraeger, "Vom Vinyl bis zum Streaming: wie sich die Tonträger verändert haben. Die Jahreszahlen geben an, wann sie auf den Markt kamen."),
    "vertrieb": (vertrieb, "Das Internet verändert, wie Musik zu den Fans kommt."),
}


BREIT = {"zeitstrahl", "tontraeger"}


def figur(name):
    f, unterschrift = FIGUREN[name]
    breit = " bild-breit" if name in BREIT else ""
    return f'<figure><div class="bild{breit}">{f()}</div><figcaption>{unterschrift}</figcaption></figure>'
