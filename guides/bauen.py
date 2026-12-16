#!/usr/bin/env python3
# Erzeugt die drei Guides als HTML (A4 hochkant). Anschliessend:  node tools/guides.js
# Texte stehen hier, Gestaltung in guide.css. Eigene Texte von Aaron, keine Fremdtexte.
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TEL = "+49 1573 9313893"
MAIL = "personalcoach.aaron@gmail.com"
INSTA = "@coach.aaron.hannig"

# ----------------------------------------------------------------------------
# Naehrwerte je 100 g (gerundete Richtwerte aus gaengigen Tabellen): kcal, Eiweiss
# ----------------------------------------------------------------------------
N = {
 "skyr": (63, 11), "magerquark": (67, 12), "hafer": (370, 13), "heidel": (42, .7),
 "walnuss": (650, 15), "mandeln": (580, 21), "milch": (47, 3.4), "chia": (490, 17),
 "ei": (140, 12.5), "spinat": (23, 2.5), "tomate": (18, 1), "brot": (210, 8),
 "gurke": (12, .6), "oel": (880, 0), "haehnchen": (105, 23), "zucchini": (20, 1.5),
 "paprika": (28, 1), "kartoffel": (70, 2), "zwiebel": (30, 1), "linsen": (115, 9),
 "feta": (260, 17), "lachs": (200, 20), "reis": (350, 7), "brokkoli": (34, 3),
 "thunfisch": (110, 25), "kichererbsen": (120, 8), "pute": (105, 24), "tkgemuese": (35, 2),
 "hack": (150, 20), "apfel": (52, .3), "joghurt": (50, 4), "huettenkaese": (95, 12),
 "putenaufschnitt": (100, 19),
}

def macro(items):
    kcal = sum(N[k][0] * g / 100 for k, g in items)
    prot = sum(N[k][1] * g / 100 for k, g in items)
    return int(round(kcal / 5.0) * 5), int(round(prot))

# ----------------------------------------------------------------------------
# Bausteine
# ----------------------------------------------------------------------------
def head(run, num):
    nr = ('<b>%02d</b>' % num) if num else ''
    return ('<div class="head"><img src="../logo-mark.png" alt="" />'
            '<span class="run">%s%s</span></div>' % (run, nr))

def page(run, num, body, cls=""):
    return '<section class="page %s">%s<div class="body">%s</div></section>' % (cls, head(run, num), body)

def kicker(t): return '<p class="kicker">%s</p>' % t

def chap(n, kick, title, lead=""):
    return ('<div class="chap"><span class="n">%s</span>%s<h1>%s</h1>%s</div>'
            % (n, kicker(kick), title, ('<p class="lead">%s</p>' % lead) if lead else ""))

def tile(t, text, cls=""):
    return '<div class="tile %s"><span class="t">%s</span><p>%s</p></div>' % (cls, t, text)

def lst(items, cls=""):
    return '<ul class="list %s">%s</ul>' % (cls, "".join("<li>%s</li>" % i for i in items))

def pairs(items):
    return '<div class="pairs">%s</div>' % "".join(
        '<div class="pair"><b>%s</b><span>%s</span></div>' % (a, b) for a, b in items)

def steps(items, cols):
    return '<div class="steps c%d">%s</div>' % (cols, "".join(
        '<div class="step"><span class="n">%s</span><h3>%s</h3><p>%s</p></div>' % (n, t, p)
        for n, t, p in items))

def field(label, tall=False):
    return '<div class="field"><span>%s</span><i class="%s"></i></div>' % (label, "tall" if tall else "")

def cover(variant, run, title, sub, facts, by, tag):
    f = "".join('<div><span class="n">%s</span><span class="l">%s</span></div>' % x for x in facts)
    deco = ""
    if variant == "hero":
        deco = ('<div class="photo"><span class="shape"></span>'
                '<img src="../img/aaron-hero.jpg" alt="" style="object-position:48% 22%" /></div>')
    elif variant == "portrait":
        deco = ('<div class="photo"><span class="shape"></span>'
                '<img src="../img/aaron-portrait.jpg" alt="" style="object-position:50% 30%" /></div>')
    elif variant == "mark":
        deco = '<img class="mark" src="../logo-mark.png" alt="" />'
    cls = "cover" + (" alt" if variant == "portrait" else "") + (" noimg" if variant == "mark" else "")
    return ('<section class="page %s">%s<img class="logo" src="../logo.png" alt="Personal Coach Aaron" />'
            '<p class="tag">%s</p>'
            '<div class="title">%s<h1>%s</h1><span class="rule"></span><p class="sub">%s</p></div>'
            '<div class="band"></div><div class="facts">%s</div><p class="by">%s</p></section>'
            % (cls, deco, tag, kicker(run), title, sub, f, by))

def doc(titel, pages, big=False, mid=()):
    if big:
        pages = [p if 'class="page cover' in p else
                 p.replace('class="page ', 'class="page %s ' % ('m' if i + 1 in mid else 'l'), 1)
                 for i, p in enumerate(pages)]
    return ('<!DOCTYPE html>\n<html lang="de">\n<head>\n<meta charset="utf-8" />\n'
            '<meta name="robots" content="noindex" />\n<title>%s</title>\n'
            '<link rel="stylesheet" href="../fonts/fonts.css" />\n'
            '<link rel="stylesheet" href="guide.css" />\n</head>\n<body>\n%s\n</body>\n</html>\n'
            % (titel, "\n".join(pages)))

def write(name, html):
    with open(os.path.join(HERE, name), "w", encoding="utf-8") as f:
        f.write(html)

HINWEIS = ("Dieser Guide ersetzt keine ärztliche Beratung. Bei Vorerkrankungen, Beschwerden oder "
           "Medikamenten sprich Änderungen bei Ernährung und Bewegung vorher mit deiner Ärztin oder deinem Arzt ab.")

# ============================================================================
# GUIDE 1 — Wenn es länger dauert
# ============================================================================
def guide1():
    R = "Wenn es länger dauert"
    P = []
    P.append(cover("hero", "Guide für meine Coaching-Kunden",
        'Wenn es<br><span class="accent">länger</span> dauert',
        "Dein Leitfaden für den langen Weg: ein Tempo finden, Stillstand richtig lesen und nach einem Rückschlag wieder einsteigen.",
        [("5", "Kapitel zum Nachschlagen"), ("3", "Gänge für jede Art von Woche"), ("1", "Wochenblatt zum Ausfüllen")],
        "Aaron Hannig · 1:1 Online Coaching", "1:1 Online Coaching<br>Lösungen statt Ausreden"))

    # Seite 2 — Vorab, Inhalt
    P.append(page(R, 2,
        '<div style="display:grid;grid-template-columns:1fr 50mm;gap:9mm;align-items:start">'
        '<div>' + kicker("Vorab") +
        '<h1>Große Ziele brauchen Etappen.</h1>'
        '<p>Wenn viel zu verändern ist, hilft kein Sprint. Es hilft ein Rahmen, der auch in der schlechtesten Woche noch steht.</p>'
        '<p>Genau darum geht es hier: wie du ein Tempo findest, das du über Monate hältst. Wie du liest, was die Waage dir sagt und was nicht. '
        'Und wie du nach einem Rückschlag nicht bei null anfängst, sondern bei der nächsten Mahlzeit.</p>'
        '<p>Alles in diesem Guide ist so gebaut, dass du es in deinen Alltag setzt und in unserem wöchentlichen Call mit mir durchsprichst.</p>'
        '<p style="margin-top:3.4mm;font-family:var(--display);font-weight:800;color:var(--ink);font-size:12pt">Aaron</p></div>'
        '<div class="photo-cut" style="height:66mm"><span class="shape"></span><img src="../img/aaron-portrait.jpg" alt="" style="object-position:50% 26%" /></div>'
        '</div><div class="gap l"></div>' +
        kicker("Inhalt") +
        '<div class="rows">'
        '<div class="row"><span class="n">01</span><span class="tx">Dein Rahmen<br><span class="sd">Etappen, drei Gänge, Mindeststandard</span></span><span class="pg">3</span></div>'
        '<div class="row"><span class="n">02</span><span class="tx">Wenn die Waage stehen bleibt<br><span class="sd">Erst prüfen, dann ändern</span></span><span class="pg">5</span></div>'
        '<div class="row"><span class="n">03</span><span class="tx">Wenn das Gewicht zurückkommt<br><span class="sd">Einordnen und neu starten</span></span><span class="pg">6</span></div>'
        '<div class="row"><span class="n">04</span><span class="tx">Dein Wochenblatt<br><span class="sd">Zum Ausfüllen, jeden Sonntag</span></span><span class="pg">7</span></div>'
        '<div class="row"><span class="n">05</span><span class="tx">Zum Mitnehmen<br><span class="sd">Dein Rahmen auf einen Blick</span></span><span class="pg">8</span></div>'
        '</div><div class="gap l"></div>' +
        kicker("So nutzt du den Guide") +
        steps([("1", "Rahmen setzen", "Lies Kapitel 1 und leg fest, was in deiner schlechtesten Woche trotzdem stehen bleibt."),
               ("2", "Nur bei Bedarf", "Kapitel 2 und 3 schlägst du erst auf, wenn du sie brauchst. Nicht vorher grübeln."),
               ("3", "Jeden Sonntag", "Füll das Wochenblatt aus. Zehn Minuten. Dann bringst du es in unseren Call mit.")], 3)))

    # Seite 3 — Kapitel 1
    P.append(page(R, 3,
        chap("01", "Kapitel 1", "Dein Rahmen", "Du musst nicht jede Woche alles richtig machen. Du brauchst einen Rahmen, der auch in der schlechtesten Woche noch steht.") +
        '<span class="rule"></span>'
        '<h2>Etappen statt Endziel</h2>'
        '<p>Ein Ziel, das viele Monate entfernt liegt, trägt dich nicht durch einen grauen Dienstag. Teile den Weg in Etappen von vier bis sechs Wochen. '
        'Jede Etappe bekommt eine Aufgabe statt einer Zahl: erst den Alltag klären, dann das Essen stabilisieren, dann Bewegung aufbauen.</p>'
        '<div class="gap"></div>'
        '<h2>Drei Gänge für jede Art von Woche</h2>'
        '<p style="margin-bottom:3.4mm">Nicht jede Woche ist gleich. Deshalb hat dein Plan drei Gänge. Du wechselst nicht aus Schwäche, sondern mit Absicht.</p>'
        '<div class="cols3">' +
        tile("Gang 1 · Normalwoche", "Dein voller Plan. Mahlzeiten nach dem Teller-Prinzip, tägliche Schritte, zwei feste Kraft-Termine.") +
        tile("Gang 2 · Stresswoche", "Abgespeckt: Eiweiß zu jeder Hauptmahlzeit, ein Spaziergang am Tag, eine kurze Kraft-Einheit.") +
        tile("Gang 3 · Notfallwoche", "Das Minimum: eine Eiweißquelle pro Mahlzeit und zehn Minuten Gehen. Mehr nicht. Das ist kein Scheitern, das ist der Plan.", "deep") +
        '</div><div class="gap"></div>'
        '<div class="note cut"><b>Welcher Gang gilt, entscheidest du sonntags.</b> Nicht am Mittwochabend um 21 Uhr, wenn der Tag dich schon geschafft hat. '
        'Wer vorher festlegt, muss unterwegs nicht verhandeln.</div>'
        '<div class="gap"></div><h2>Woran du erkennst, welcher Gang gilt</h2><div class="gap s"></div>'
        '<div class="cols3">' +
        tile("Gang 1 passt, wenn", "du ausgeschlafen bist, deine Termine im Rahmen liegen und der Alltag ohne Überraschungen läuft.") +
        tile("Gang 2 passt, wenn", "ein Projekt, Besuch oder eine Erkältung die Woche enger macht und du abends müde bist.") +
        tile("Gang 3 passt, wenn", "mehrere Nächte kurz waren, Reisen oder Krankheit dazwischenkommen und nichts mehr planbar ist.") +
        '</div><div class="gap"></div>'
        '<p class="small">Die Beispiele sind Richtwerte. Deinen persönlichen Mindeststandard legen wir im Coaching gemeinsam fest, passend zu deiner echten Woche.</p>'))

    # Seite 4 — Mindeststandard
    P.append(page(R, 4,
        kicker("Kapitel 1 · Fortsetzung") +
        '<h1>So legst du deinen Mindeststandard fest</h1>'
        '<p class="lead">Vier Fragen. Beantworte sie schriftlich, am besten mit einem Kaffee und ohne Eile.</p>'
        '<div class="gap"></div>'
        '<div class="rows">'
        '<div class="row"><span class="n">1</span><span class="tx" style="font-size:10.4pt">Was habe ich selbst in der härtesten Woche der letzten Monate noch geschafft?<br>'
        '<span class="sd" style="font-family:var(--sans);font-weight:400">Das ist deine ehrliche Basis, nicht dein Wunschbild.</span></span><span></span></div>'
        '<div class="row"><span class="n">2</span><span class="tx" style="font-size:10.4pt">Was davon bringt am meisten?<br>'
        '<span class="sd" style="font-family:var(--sans);font-weight:400">Meist sind es Eiweiß bei den Mahlzeiten, etwas Gehen und genug Schlaf.</span></span><span></span></div>'
        '<div class="row"><span class="n">3</span><span class="tx" style="font-size:10.4pt">Wann und wo passiert es konkret?<br>'
        '<span class="sd" style="font-family:var(--sans);font-weight:400">Ein Vorsatz ohne Uhrzeit ist ein Wunsch. Trag es in den Kalender ein.</span></span><span></span></div>'
        '<div class="row"><span class="n">4</span><span class="tx" style="font-size:10.4pt">Woran merke ich, dass ich in den Notfall-Gang schalte?<br>'
        '<span class="sd" style="font-family:var(--sans);font-weight:400">Zum Beispiel: zwei Nächte unter sechs Stunden Schlaf oder ein Termin-Marathon.</span></span><span></span></div>'
        '</div><div class="gap l"></div>'
        '<h2>Was den Rahmen stabil hält</h2>'
        '<div class="cols2" style="margin-top:3mm">' +
        lst(["Zehn Minuten am Sonntag: Wo wird die Woche laut?",
             "Essen außer Haus vorher entscheiden, nicht am Tisch",
             "Eine Person einweihen, die nicht kommentiert, sondern nachfragt",
             "Schlaf wie einen Termin behandeln"]) +
        lst(["Nach einem lockeren Tag gilt: weiter mit der nächsten Mahlzeit",
             "Kein neuer Perfekt-Plan nach jedem Ausrutscher",
             "Dich mit deinem letzten Monat vergleichen, nicht mit anderen",
             "Jede geschaffte Etappe bewusst abschließen"]) +
        '</div><div class="gap l"></div>'
        '<div class="note"><b>Das richtige Tempo fühlt sich fast zu leicht an.</b> Wenn sich eine Woche nach Großprojekt anfühlt, ist das ein Zeichen, etwas herauszunehmen. '
        'Das besprechen wir im Call, bis es sich nach Alltag anfühlt.</div>'))

    # Seite 5 — Kapitel 2
    P.append(page(R, 5,
        chap("02", "Kapitel 2", "Wenn die Waage stehen bleibt", "Ein Stillstand ist eine Information, kein Urteil über dich.") +
        '<span class="rule"></span>'
        '<h2>Was die Waage tatsächlich misst</h2>'
        '<p>Die Zahl ist dein gesamtes Körpergewicht in genau diesem Moment. Darin stecken auch Wasser, Salz vom Vorabend, der Inhalt von Magen und Darm, '
        'der Zyklus, eine kurze Nacht oder eine harte Kraft-Einheit am Vortag. Jedes davon kann die Zahl um ein Kilo oder mehr verschieben, ohne dass Körperfett dazukommt.</p>'
        '<div class="gap s"></div>'
        '<div class="note"><b>Schau auf den Trend, nicht auf den Tag.</b> Wiege dich zu festen Zeiten unter gleichen Bedingungen und bewerte nur den Durchschnitt der Woche.</div>'
        '<div class="gap"></div>'
        '<h2>Erst prüfen, dann ändern</h2>'
        '<p style="margin-bottom:3.4mm">Bevor du am Plan drehst, gehst du diese vier Punkte durch. Meist liegt die Antwort schon in einem davon.</p>'
        '<div class="cols2">' +
        tile("Prüfung 1 · Messung", "Gleiche Waage, gleiche Uhrzeit, gleiche Bedingungen? Werten wir Wochenschnitte oder einzelne Tageswerte?") +
        tile("Prüfung 2 · Rahmen", "Was hat sich in den letzten zwei Wochen leise verschoben? Mehr Öl, Snacks im Büro, weniger Schritte, ein lockerer Freitag?") +
        tile("Prüfung 3 · Zeit", "Hast du mindestens zwei bis vier Wochen am Stück gleich gegessen und dich gleich viel bewegt? Sonst gibt es noch nichts zu bewerten.") +
        tile("Prüfung 4 · Körper", "Sitzt die Hose anders? Gehst du leichter Treppen? Hast du mehr Energie? Das zeigt Fortschritt, den die Waage nicht kennt.") +
        '</div><div class="gap"></div>'
        '<h2>Wenn nach der Prüfung wirklich nichts passiert</h2>'
        '<p>Dann ändern wir genau eine Sache, nie mehrere. Die Reihenfolge, in der wir drehen:</p>'
        '<div class="gap s"></div>' +
        steps([("1", "Schlaf", "und Stress"), ("2", "Bewegung", "im Alltag, etwa Schritte"), ("3", "Gewohnheiten", "beim Essen"), ("4", "Portionen", "ganz zuletzt")], 4)))

    # Seite 6 — Kapitel 3
    P.append(page(R, 6,
        chap("03", "Kapitel 3", "Wenn das Gewicht zurückkommt", "Ein Rückschritt zeigt dir, was in dieser Phase zusätzlich Aufmerksamkeit braucht. Mehr nicht.") +
        '<span class="rule"></span>'
        '<h2>Drei Schritte zurück in die Spur</h2><div class="gap s"></div>' +
        steps([("1", "Einordnen", "Was hat sich verändert? Job, Krankheit, Urlaub, Umzug, Familie? Schreib es sachlich auf, ohne Schuldfrage."),
               ("2", "Klein anfangen", "Zurück in Gang 2, nicht ins Extrem. Feste Mahlzeiten, Schritte, Schlaf. Kein Strafprogramm."),
               ("3", "Wochenweise lesen", "Nach 14 Tagen schauen wir auf Wochenschnitt, Hose und Energie. Erst dann wird gesteuert.")], 3) +
        '<div class="gap l"></div>'
        '<div class="cols2">'
        '<div><h2>Das hilft dir nicht</h2>' +
        lst(["Eine Crash-Diät, um „schnell wieder drin zu sein“",
             "Zusätzliche Einheiten als Bestrafung für das Essen",
             "Täglich wiegen und sich jedes Mal ärgern",
             "Vergleichen mit deinem Bestwert statt mit gestern"], "no") + '</div>'
        '<div><h2>Das hilft dir</h2>' +
        lst(["Weiter essen: die nächste Mahlzeit ist die nächste Chance",
             "Kraft-Einheiten behalten, sie schützen deine Form",
             "Etwas mehr essen in kleinen Schritten, etwa eine größere Beilage",
             "Mit mir im Call klären, was die Woche aus dem Takt gebracht hat"]) + '</div>'
        '</div><div class="gap l"></div>'
        '<div class="tile deep" style="padding:6mm 7mm">'
        '<span class="t">Ein Satz für den Kopf</span>'
        '<h3 style="font-size:16pt;line-height:1.15;margin-top:1mm;margin-bottom:2mm">Nicht „Ich habe versagt“, sondern „Diese Woche lief anders. Was hilft mir jetzt?“</h3>'
        '<p style="font-size:9.4pt">Rückschritte gehören zu jedem langen Weg. Sie sind kein Beweis gegen dich und kein Beweis gegen den Weg, sondern ein Hinweis, worauf du als Nächstes achten kannst.</p></div>'))

    # Seite 7 — Wochenblatt
    P.append(page(R, 7,
        chap("04", "Kapitel 4", "Dein Wochenblatt", "Jeden Sonntag in zehn Minuten ausfüllen. Mehr braucht es nicht.") +
        '<span class="rule"></span>'
        '<div class="cols2" style="gap:6mm 7mm">'
        '<div class="tile">' + '<span class="t">Wiegen</span>' +
        '<div class="cols3" style="gap:3mm">' + field("Montag") + field("Mittwoch") + field("Freitag") + '</div>' + field("Durchschnitt der Woche") + '</div>'
        '<div class="tile"><span class="t">Alltag</span><div class="cols2" style="gap:3mm">' + field("Schritte pro Tag (Schnitt)") + field("Kraft-Einheiten gemacht") + '</div>' +
        '<div class="cols2" style="gap:3mm">' + field("Schlaf (1–5)") + field("Stress (1–5)") + '</div></div>'
        '<div class="tile" style="grid-column:1/-1"><span class="t">Welcher Gang war diese Woche?</span>'
        '<p style="font-size:10pt;color:var(--ink)"><span class="box"></span>Gang 1 · Normal &nbsp;&nbsp;&nbsp; <span class="box"></span>Gang 2 · Stress &nbsp;&nbsp;&nbsp; <span class="box"></span>Gang 3 · Notfall</p></div>'
        '<div class="tile">' + field("Das lief gut", True) + field("Das hakte", True) + '</div>'
        '<div class="tile">' + field("Meine eine Änderung für nächste Woche", True) + field("Das will ich im Call besprechen", True) + '</div>'
        '</div><div class="gap"></div>'
        '<p class="small">Du kannst dieses Blatt ausdrucken oder jede Woche abfotografieren und mir schicken. Nach vier Wochen siehst du ein Muster, das keine einzelne Zahl zeigt.</p>'))

    # Seite 8 — Zum Mitnehmen
    def satz(n, t, s):
        return ('<div class="row"><span class="n">%s</span><span class="tx">%s<br><span class="sd">%s</span></span><span></span></div>' % (n, t, s))
    P.append(page(R, 8,
        chap("05", "Kapitel 5", "Zum Mitnehmen", "Das Wichtigste auf einer Seite.") +
        '<span class="rule"></span>'
        '<h2>Fünf Sätze, die bleiben</h2><div class="gap s"></div><div class="rows">' +
        satz("1", "Große Ziele brauchen Etappen.", "Jede Etappe bekommt eine Aufgabe, nicht nur eine Zahl.") +
        satz("2", "Du schaltest mit Absicht.", "Normal-, Stress- und Notfallwoche sind alle Teil des Plans.") +
        satz("3", "Ein Stillstand ist eine Information.", "Erst prüfen, dann ändern, und immer nur eine Sache.") +
        satz("4", "Nach einem Rückschritt zählt die nächste Mahlzeit.", "Klein anfangen, ohne Strafprogramm.") +
        satz("5", "Der Trend zählt, nicht der Tag.", "Wochenschnitt, Hose und Energie erzählen mehr als eine einzelne Zahl.") +
        '</div><div class="gap l"></div><h2>Mein persönlicher Rahmen</h2><div class="gap s"></div>'
        '<div class="cols3">'
        '<div class="tile"><span class="t">Gang 1 · Normal</span>' + field("Das mache ich", True) + field("Wann", False) + '</div>'
        '<div class="tile"><span class="t">Gang 2 · Stress</span>' + field("Das mache ich", True) + field("Wann", False) + '</div>'
        '<div class="tile"><span class="t">Gang 3 · Notfall</span>' + field("Das mache ich", True) + field("Wann", False) + '</div>'
        '</div><div class="gap l"></div>'
        '<p class="small soft">' + HINWEIS + '</p>', "back"))
    return doc("Wenn es länger dauert — Guide", P, big=True, mid=(2, 8))

# ============================================================================
# GUIDE 2 — Rezepte & Snacks
# ============================================================================
def recipe(title, items, labels, how, tip=""):
    k, p = macro(items)
    return ('<div class="recipe"><div><h3>%s</h3><span class="macro">ca. %d kcal · ca. %d g Eiweiß</span>'
            '<span class="lbl">Zutaten</span><ul>%s</ul></div>'
            '<div><span class="lbl" style="margin-top:7.6mm">So geht&rsquo;s</span><p class="how">%s</p>%s</div></div>'
            % (title, k, p, "".join("<li>%s</li>" % l for l in labels), how,
               ('<p class="tip">Tipp: <em>%s</em></p>' % tip) if tip else ""))

def guide2():
    R = "Rezepte &amp; Snacks"
    P = []
    P.append(cover("mark", "Guide für meine Coaching-Kunden",
        'Rezepte &amp;<br><span class="accent">Snacks</span>',
        "Einfach gekocht, sättigend und alltagstauglich. Für volle Wochen, in denen es schnell gehen muss.",
        [("4", "Frühstücke"), ("6", "Hauptgerichte"), ("10", "Snacks und ein Notfallplan")],
        "Aaron Hannig · 1:1 Online Coaching", "1:1 Online Coaching<br>Lösungen statt Ausreden"))

    P.append(page(R, 2,
        kicker("Vorab") + '<h1>Gut essen darf nicht kompliziert sein.</h1>'
        '<p class="lead">Wenige Zutaten, wenig Zeit, keine Spezialausrüstung.</p>'
        '<div class="gap s"></div>'
        '<p>Such dir zwei, drei Frühstücke und drei, vier Hauptgerichte aus, die dir wirklich schmecken, und wiederhole sie. '
        'Das ist kein Mangel an Abwechslung, sondern der Grund, warum es im Alltag klappt: Du musst nicht jeden Tag neu entscheiden.</p>'
        '<div class="gap"></div>'
        '<h2>Der Teller-Baukasten</h2>'
        '<p style="margin-bottom:3.4mm">Jede Hauptmahlzeit besteht aus vier Bausteinen. Wenn du sie kennst, kannst du fast alles daraus bauen.</p>'
        '<div class="cols4">' +
        tile("1 · Eiweiß", "Etwa eine Handfläche: Hähnchen, Fisch, Eier, Quark, Skyr, Linsen, Tofu.") +
        tile("2 · Gemüse", "Etwa die Hälfte des Tellers. Frisch, aus dem Ofen oder aus dem Frost.") +
        tile("3 · Sattmacher", "Eine Faust voll: Kartoffeln, Reis, Vollkornbrot oder Haferflocken.") +
        tile("4 · Genuss", "Ein Esslöffel Öl, eine kleine Handvoll Nüsse oder ein Stück Feta.") +
        '</div><div class="gap"></div>'
        '<div class="note"><b>Alle Mengen sind Richtwerte.</b> Deine persönlichen Mengen legen wir gemeinsam in deinem Plan fest, passend zu deinem Ziel und deinem Alltag.</div>'
        '<div class="gap l"></div>' + kicker("Inhalt") +
        '<div class="rows">'
        '<div class="row"><span class="n">01</span><span class="tx">Frühstück<br><span class="sd">4 Rezepte</span></span><span class="pg">3</span></div>'
        '<div class="row"><span class="n">02</span><span class="tx">Mittag &amp; Abend<br><span class="sd">6 Rezepte</span></span><span class="pg">4</span></div>'
        '<div class="row"><span class="n">03</span><span class="tx">Snacks mit Eiweiß<br><span class="sd">10 Ideen</span></span><span class="pg">6</span></div>'
        '<div class="row"><span class="n">04</span><span class="tx">Wenn der Heißhunger kommt<br><span class="sd">3 Regeln</span></span><span class="pg">7</span></div>'
        '<div class="row"><span class="n">05</span><span class="tx">Clever tauschen<br><span class="sd">statt verzichten</span></span><span class="pg">8</span></div>'
        '<div class="row"><span class="n">06</span><span class="tx">Einkaufsliste<br><span class="sd">zum Abhaken</span></span><span class="pg">9</span></div>'
        '</div>'
        '<p class="small soft" style="margin-top:4mm">Kalorien und Eiweiß sind gerundete Richtwerte pro Portion, berechnet aus gängigen Nährwerttabellen. Marken und Garart können abweichen.</p>'))

    fr = [
      recipe("Skyr-Bowl mit Röstflocken",
        [("skyr",200),("hafer",30),("heidel",100),("walnuss",10)],
        ["200 g Skyr natur","30 g Haferflocken","100 g Heidelbeeren","10 g Walnüsse"],
        "Haferflocken in einer trockenen Pfanne zwei bis drei Minuten rösten. Skyr in eine Schale geben, Beeren und Nüsse darauf verteilen, die warmen Flocken zuletzt darüberstreuen.",
        "Die Flocken gleich für drei Tage rösten."),
      recipe("Overnight Oats",
        [("hafer",50),("milch",150),("magerquark",100),("chia",5),("heidel",100)],
        ["50 g Haferflocken","150 ml Milch (1,5 %)","100 g Magerquark","1 TL Chiasamen","100 g Beeren, frisch oder TK"],
        "Alles bis auf die Beeren am Vorabend in einem Glas verrühren und über Nacht in den Kühlschrank stellen. Morgens mit den Beeren belegen.",
        "Drei Gläser auf einmal ansetzen, dann ist Montag bis Mittwoch erledigt."),
      recipe("Spinat-Rührei auf Vollkornbrot",
        [("ei",165),("spinat",50),("tomate",80),("brot",80),("oel",5)],
        ["3 Eier","50 g Spinat","1 Tomate","2 Scheiben Vollkornbrot","1 TL Öl"],
        "Spinat und Tomate mit dem Öl kurz in der Pfanne anbraten. Die verquirlten Eier dazugeben und stocken lassen. Mit dem Brot servieren.",
        "Mit TK-Spinat dauert das fünf Minuten."),
      recipe("Herzhafter Quark-Teller",
        [("magerquark",250),("gurke",100),("tomate",100),("brot",40),("oel",5)],
        ["250 g Magerquark","100 g Gurke","100 g Tomate","1 Scheibe Vollkornbrot","1 TL Olivenöl"],
        "Quark mit Salz, Pfeffer und Kräutern glatt rühren und in eine Schale geben. Gurke und Tomate würfeln, daraufsetzen und mit dem Öl beträufeln. Das Brot dazu.",
        "Dazu ein Ei, wenn du mehr Hunger hast."),
    ]
    P.append(page(R, 3, chap("01", "Kapitel 1", "Frühstück", "Mit Eiweiß am Morgen startest du stabil in den Tag und denkst am Vormittag nicht ständig ans Essen.") +
        '<span class="rule"></span>' + "".join(fr)))

    hg1 = [
      recipe("Ofengemüse mit Hähnchen",
        [("haehnchen",150),("zucchini",150),("paprika",150),("zwiebel",50),("kartoffel",200),("oel",10)],
        ["150 g Hähnchenbrust","150 g Zucchini","150 g Paprika","1 kleine rote Zwiebel","200 g Kartoffeln","1 EL Olivenöl, Paprikapulver, Salz"],
        "Kartoffeln in Spalten, Gemüse und Hähnchen in Stücke schneiden. Alles mit Öl und Gewürzen mischen, auf einem Blech verteilen und 30 bis 35 Minuten bei 200 °C backen. Einmal wenden.",
        "Die doppelte Menge backen, am nächsten Tag ist es dein Mittagessen."),
      recipe("Linsen-Pfanne mit Feta",
        [("linsen",200),("paprika",100),("zucchini",100),("zwiebel",50),("tomate",200),("feta",40),("oel",5)],
        ["200 g gegarte Linsen (Glas oder Dose, abgetropft)","100 g Paprika","100 g Zucchini","1 kleine Zwiebel","200 g passierte Tomaten","40 g Feta","1 TL Öl"],
        "Zwiebel und Gemüse im Öl anbraten. Linsen und Tomaten zugeben, mit Kreuzkümmel, Paprikapulver, Salz und Pfeffer würzen und zehn Minuten köcheln lassen. Feta darüberbröseln.",
        "Pflanzlich, günstig und schnell: ideal für Tage mit wenig Zeit."),
      recipe("Lachs mit Reis und Brokkoli",
        [("lachs",150),("reis",60),("brokkoli",200),("oel",5)],
        ["150 g Lachsfilet","60 g Reis (ungekocht)","200 g Brokkoli","1 TL Öl, 1 Zitrone"],
        "Reis nach Packungsangabe kochen und den Brokkoli fünf bis sieben Minuten dämpfen. Lachs im heißen Öl drei bis vier Minuten pro Seite braten und mit Salz, Pfeffer und Zitronensaft abschmecken.",
        ""),
    ]
    P.append(page(R, 4, chap("02", "Kapitel 2", "Mittag &amp; Abend", "Sattmacher für den Feierabend. Alle mit einer ordentlichen Portion Eiweiß, damit du abends nicht auf dem Zahnfleisch gehst.") +
        '<span class="rule"></span>' + "".join(hg1)))

    hg2 = [
      recipe("Thunfisch-Kichererbsen-Salat",
        [("thunfisch",110),("kichererbsen",120),("gurke",100),("tomate",100),("oel",10)],
        ["110 g Thunfisch im eigenen Saft, abgetropft","120 g Kichererbsen (Dose, abgetropft)","100 g Gurke","100 g Tomate","1 EL Olivenöl, Zitronensaft"],
        "Gurke und Tomate würfeln und mit Thunfisch und Kichererbsen vermengen. Aus Öl, Zitronensaft, Salz und Pfeffer ein Dressing rühren und daruntermischen.",
        "Im Glas hält er zwei Tage im Kühlschrank, ideal fürs Büro."),
      recipe("Puten-Gemüse-Pfanne mit Reis",
        [("pute",150),("tkgemuese",250),("reis",60),("oel",5)],
        ["150 g Putenbrust","250 g TK-Gemüse (Pfannenmix)","60 g Reis (ungekocht)","1 TL Öl, Sojasauce"],
        "Reis kochen. Die Putenbrust in Streifen im Öl anbraten, das Gemüse zugeben und fünf bis acht Minuten mitbraten. Mit Sojasauce und Pfeffer abschmecken und auf dem Reis servieren.",
        "Auch aus dem Frost: In 15 Minuten steht das Essen."),
      recipe("Hack-Kartoffel-Pfanne",
        [("hack",150),("kartoffel",250),("zucchini",150),("zwiebel",50),("oel",5)],
        ["150 g Rinderhack, mager","250 g Kartoffeln, am Vortag gekocht","150 g Zucchini","1 kleine Zwiebel","1 TL Öl"],
        "Die Kartoffelscheiben im Öl knusprig anbraten. In einer zweiten Pfanne Hack mit Zwiebel krümelig braten, Zucchiniwürfel zugeben und fünf Minuten mitbraten. Alles mischen und würzen.",
        "Kartoffeln gleich in größerer Menge kochen."),
    ]
    P.append(page(R, 5, kicker("Kapitel 2 · Fortsetzung") + '<h1>Mittag &amp; Abend</h1><span class="rule"></span>' + "".join(hg2) +
        '<div class="gap l"></div><div class="note cut"><b>Wiederholen ist erlaubt.</b> Wer drei Hauptgerichte sicher kann, braucht keine dreißig. '
        'Koch am Wochenende doppelt, und die nächsten zwei Tage sind erledigt.</div>'))

    sn = [
      ("Skyr mit Beeren", [("skyr",150),("heidel",50)], "150 g Skyr, eine Handvoll Beeren"),
      ("Quark mit Apfel und Zimt", [("magerquark",150),("apfel",100)], "150 g Magerquark, ein kleiner Apfel in Stücken, Zimt"),
      ("Hüttenkäse mit Gurke", [("huettenkaese",150),("gurke",80)], "150 g Hüttenkäse, Gurkenscheiben, Pfeffer"),
      ("Zwei hartgekochte Eier", [("ei",110)], "Auf Vorrat kochen, hält sich ein paar Tage im Kühlschrank"),
      ("Putenaufschnitt mit Gurke", [("putenaufschnitt",60),("gurke",100)], "Eingerollt zu kleinen Röllchen"),
      ("Joghurt mit Mandeln", [("joghurt",200),("mandeln",10)], "200 g Joghurt (1,5 %), gehackte Mandeln, Zimt"),
      ("Geröstete Kichererbsen", [("kichererbsen",120),("oel",5)], "Mit Öl und Paprikapulver 20 Minuten bei 200 °C backen"),
      ("Quark-Dip mit Gemüsesticks", [("magerquark",150),("paprika",150)], "Quark mit Kräutern, Paprikastreifen zum Dippen"),
      ("Thunfisch auf Vollkornbrot", [("thunfisch",55),("brot",40),("gurke",40)], "Eine Scheibe Brot, 55 g Thunfisch, Gurke"),
      ("Apfel mit Walnüssen", [("apfel",150),("walnuss",15)], "Wenig Eiweiß, aber ein guter Sattmacher zwischendurch"),
    ]
    cards = []
    for i, (t, it, d) in enumerate(sn, 1):
        k, p = macro(it)
        cards.append('<div class="snack"><span class="n">%02d</span><div><b>%s</b>'
                     '<span>%s<br><span style="color:var(--blue-deep);font-weight:600">ca. %d kcal · ca. %d g Eiweiß</span></span></div></div>' % (i, t, d, k, p))
    half = len(cards) // 2
    P.append(page(R, 6, chap("03", "Kapitel 3", "Snacks mit Eiweiß", "Wer zwei, drei Snacks griffbereit hat, greift nicht spontan zur falschen Option.") +
        '<span class="rule"></span>'
        '<div class="cols2" style="gap:0 8mm"><div>' + "".join(cards[:half]) + '</div><div>' + "".join(cards[half:]) + '</div></div>'
        '<div class="gap l"></div><h2>Dein Snack-Vorrat</h2><div class="gap s"></div><div class="cols3">' +
        tile("Fürs Büro", "Hüttenkäse und Gurke, Putenröllchen, ein gekochtes Ei. Alles hält sich im Kühlschrank oder in der Kühltasche.") +
        tile("Für unterwegs", "Geröstete Kichererbsen in der Dose, ein Apfel mit Walnüssen, ein Joghurt mit Mandeln zum Löffeln.") +
        tile("Für abends", "Skyr mit Beeren oder Quark mit Apfel und Zimt. Sättigt, ist süß genug und schnell gemacht.") +
        '</div><div class="gap l"></div><div class="note"><b>So planst du es:</b> Such dir drei Snacks aus und kauf sie in der nächsten Einkaufsrunde mit. '
        'Fünf Minuten Planung am Sonntag ersparen dir die Entscheidung am Mittwochnachmittag.</div>'))

    P.append(page(R, 7, chap("04", "Kapitel 4", "Wenn der Heißhunger kommt", "Heißhunger ist ein Muster, kein Charakterfehler. Mit einem Plan für den Moment hast du ihn im Griff.") +
        '<span class="rule"></span><h2>Drei Regeln für den Moment</h2><div class="gap s"></div>' +
        steps([("1", "Erst warten", "Ein großes Glas Wasser oder ein Tee. Dann zehn Minuten etwas anderes tun, zum Beispiel kurz an die Luft."),
               ("2", "Dann Eiweiß", "Greif zuerst zu etwas aus Kapitel 3. Eiweiß sättigt, und oft ist der Drang danach deutlich leiser."),
               ("3", "Danach bewusst genießen", "Willst du immer noch Süßes, nimm eine kleine Portion, setz dich hin und lass das Handy weg.")], 3) +
        '<div class="gap l"></div><h2>Acht schnelle Kombinationen</h2>'
        '<div class="cols2" style="margin-top:3mm">' +
        lst(["Skyr mit Zimt und einem Löffel Nussmus", "Quark mit Kakao und einer halben Banane", "Joghurt mit gefrorenen Beeren, die kurz antauen",
             "Apfelspalten mit Mandelmus"]) +
        lst(["Hüttenkäse mit einem Löffel Marmelade, einmal ohne Zucker nachgesüßt", "Zwei Eier und eine Scheibe Vollkornbrot",
             "Eine Handvoll Nüsse, abgezählt und in eine Schale gelegt", "Warmer Tee mit Milch und einem Keks, bewusst gegessen"]) +
        '</div><div class="gap l"></div>'
        '<div class="note cut"><b>Notiere die Muster.</b> Kommt der Heißhunger immer nachmittags? Nach Stress? Nach schlechtem Schlaf? '
        'Bring die Notiz in unseren Call mit. Dann suchen wir die Ursache, statt nur den Snack zu wechseln.</div>'
        '<div class="gap"></div><table class="fill"><thead><tr><th>Wann war es?</th><th>Was war davor?</th><th>Was hat geholfen?</th></tr></thead><tbody>' +
        "".join('<tr><td class="f" style="border-left:none;width:auto">&nbsp;</td><td class="f">&nbsp;</td><td class="f">&nbsp;</td></tr>' for _ in range(4)) +
        '</tbody></table>'))

    sw = [("Gesüßter Fruchtjoghurt","Naturjoghurt mit Beeren"),("Müsli mit Zuckerzusatz","Haferflocken mit Obst"),("Weißbrot","Vollkornbrot"),
          ("Sahnesauce","Sauce mit Joghurt oder passierten Tomaten"),("Chips am Abend","Geröstete Kichererbsen"),("Limonade","Wasser mit Zitrone"),
          ("Milchschokoladen-Riegel","Skyr mit Kakao"),("Mayonnaise","Quark mit Senf"),("Pommes","Ofenkartoffeln"),
          ("Croissant zum Frühstück","Vollkornbrot mit Rührei"),("Gummibärchen","Weintrauben oder Beeren"),("Flaschen-Dressing","Öl, Essig und Senf"),
          ("Latte mit Sirup","Cappuccino ohne Sirup"),("Eiscreme","Gefrorene Beeren mit Skyr"),("Cornflakes","Haferflocken"),("Salami-Brötchen","Putenaufschnitt auf Vollkornbrot")]
    sw_html = "".join('<div class="swap"><span class="a">%s</span><span class="ar">→</span><span class="b">%s</span></div>' % x for x in sw)
    P.append(page(R, 8, chap("05", "Kapitel 5", "Clever tauschen", "Du musst nichts verbieten. Oft reicht ein kleiner Tausch, damit das Essen mehr Eiweiß und mehr Sättigung hat.") +
        '<span class="rule"></span>' + sw_html +
        '<div class="gap l"></div><div class="note"><b>Ein Tausch pro Woche reicht.</b> Such dir die Zeile, die in deinem Alltag am häufigsten vorkommt, und fang damit an.</div>'))

    def shop(t, items):
        return '<div class="shop"><h3>%s</h3><ul>%s</ul></div>' % (t, "".join('<li><span class="box"></span>%s</li>' % i for i in items))
    P.append(page(R, 9, chap("06", "Kapitel 6", "Einkaufsliste", "Alles aus diesem Guide auf einen Blick. Streich durch, was du schon hast.") +
        '<span class="rule"></span><div class="cols2" style="gap:6mm 9mm">' +
        shop("Eiweiß", ["Skyr natur","Magerquark","Hüttenkäse","Naturjoghurt 1,5 %","Eier","Hähnchenbrust","Putenbrust","Lachsfilet","Rinderhack, mager","Thunfisch im eigenen Saft","Linsen (Glas)","Kichererbsen (Dose)","Feta","Putenaufschnitt"]) +
        shop("Gemüse &amp; Obst", ["Spinat","Tomaten","Gurke","Paprika","Zucchini","Brokkoli","Zwiebeln","TK-Gemüsemix","Beeren, frisch oder TK","Äpfel","Zitronen"]) +
        shop("Sattmacher", ["Haferflocken","Vollkornbrot","Kartoffeln","Reis","Milch 1,5 %"]) +
        shop("Vorrat", ["Olivenöl","Walnüsse","Mandeln","Chiasamen","Passierte Tomaten","Zimt, Paprikapulver, Kreuzkümmel","Sojasauce","Senf","Salz und Pfeffer"]) +
        '</div>'))

    def satz(n, t, s):
        return ('<div class="row"><span class="n">%s</span><span class="tx">%s<br><span class="sd">%s</span></span><span></span></div>' % (n, t, s))
    P.append(page(R, 10,
        '<div style="display:grid;grid-template-columns:1fr 54mm;gap:9mm;align-items:start"><div>' +
        kicker("Zum Mitnehmen") + '<h1>Gutes Essen ist ein Anfang. Dranbleiben ist das Ziel.</h1>'
        '<p class="lead">Rezepte werden stark, wenn sie in deinen Alltag passen.</p></div>'
        '<div class="photo-cut" style="height:62mm"><span class="shape"></span><img src="../img/aaron-call.jpg" alt="" style="object-position:50% 34%" /></div></div>'
        '<div class="gap l"></div><h2>Vier Dinge, die bleiben</h2><div class="gap s"></div><div class="rows">' +
        satz("1", "Wiederholen ist erlaubt.", "Drei Hauptgerichte, die du sicher kannst, tragen dich durch die Woche.") +
        satz("2", "Eiweiß kommt zuerst auf den Teller.", "Der Rest ordnet sich drumherum.") +
        satz("3", "Vorbereiten schlägt spontan entscheiden.", "Fünf Minuten am Sonntag ersparen dir viele Entscheidungen.") +
        satz("4", "Tauschen statt verzichten.", "Ein kleiner Tausch pro Woche reicht für den Anfang.") +
        '</div><div class="gap l"></div><h2>So nutzt du das Buch im Coaching</h2><div class="gap s"></div>' +
        steps([("1", "Aussuchen", "Wähle zwei Frühstücke und drei Hauptgerichte, die dir schmecken."),
               ("2", "Festhalten", "Halte deine Mahlzeiten in der App fest. Mit der Foto-Funktion geht das in Sekunden."),
               ("3", "Anpassen", "Mengen und Zutaten stimmen wir in deinem Plan auf dein Ziel ab.")], 3) +
        '<div class="gap l"></div><p class="small soft">' + HINWEIS + '</p>', "back"))
    return doc("Rezepte & Snacks — Guide", P)

# ============================================================================
# GUIDE 3 — Wechseljahre
# ============================================================================
def guide3():
    R = "Wechseljahre"
    P = []
    P.append(cover("portrait", "Guide für meine Coaching-Kunden",
        'Wechseljahre<span class="accent sm">Was dir jetzt hilft</span>',
        "Ernährung, Kraft, Schlaf und die Vorbereitung auf das Gespräch mit deiner Ärztin oder deinem Arzt.",
        [("5", "Stellschrauben für den Alltag"), ("1", "Beobachtungsbogen"), ("1", "Gesprächsvorbereitung")],
        "Aaron Hannig · 1:1 Online Coaching", "1:1 Online Coaching<br>Lösungen statt Ausreden"))

    P.append(page(R, 2,
        kicker("Vorab") + '<h1>Wenn dein altes Vorgehen nicht mehr wirkt.</h1>'
        '<p>Viele Frauen beschreiben dasselbe: Sie essen wie früher, bewegen sich wie früher, und trotzdem reagiert der Körper anders. '
        'Das hat mit mangelnder Disziplin nichts zu tun. In den Wechseljahren verändert sich einiges, und mit ihm das, was im Alltag funktioniert.</p>'
        '<p>Ich bin Coach, kein Arzt. Deshalb steht in diesem Guide nichts über Diagnosen oder Behandlungen. Er zeigt dir, was du mit Essen, Kraft und Schlaf selbst in der Hand hast, '
        'und wie du dich auf ein gutes Gespräch mit deiner Ärztin oder deinem Arzt vorbereitest.</p>'
        '<p style="margin-top:3.4mm;font-family:var(--display);font-weight:800;color:var(--ink);font-size:12pt">Aaron</p>'
        '<div class="gap l"></div>' + kicker("Inhalt") +
        '<div class="rows">'
        '<div class="row"><span class="n">01</span><span class="tx">Was sich verändern kann<br><span class="sd">Drei Abschnitte, fünf häufige Veränderungen</span></span><span class="pg">3</span></div>'
        '<div class="row"><span class="n">02</span><span class="tx">Fünf Stellschrauben<br><span class="sd">Eiweiß, Kraft, Schlaf, Heißhunger, Genussmittel</span></span><span class="pg">4</span></div>'
        '<div class="row"><span class="n">03</span><span class="tx">Dein Alltag<br><span class="sd">Beispieltag, Irrtümer, die erste Woche</span></span><span class="pg">6</span></div>'
        '<div class="row"><span class="n">04</span><span class="tx">Beobachten statt raten<br><span class="sd">Bogen zum Ausfüllen</span></span><span class="pg">7</span></div>'
        '<div class="row"><span class="n">05</span><span class="tx">Das Arztgespräch vorbereiten<br><span class="sd">Mitbringen, Fragen, Themen</span></span><span class="pg">8</span></div>'
        '<div class="row"><span class="n">06</span><span class="tx">Zum Mitnehmen<br><span class="sd">Die Stellschrauben im Überblick</span></span><span class="pg">9</span></div>'
        '</div><div class="gap l"></div>' + kicker("So nutzt du den Guide") +
        steps([("1", "Erst verstehen", "Lies Kapitel 1. Wer weiß, was sich verändern kann, versteht, warum die Stellschrauben wirken."),
               ("2", "Eine Sache", "Such dir aus Kapitel 2 genau eine Stellschraube aus. Nicht alle auf einmal."),
               ("3", "Beschwerden?", "Bleiben sie bestehen, ist Kapitel 5 für dich. Das Gespräch geht vor jedem Ernährungsplan.")], 3)))

    P.append(page(R, 3,
        chap("01", "Kapitel 1", "Was sich verändern kann", "Die Wechseljahre sind keine Krankheit, sondern eine Umstellung, die sich über Jahre zieht.") +
        '<span class="rule"></span><h2>Drei Abschnitte</h2><div class="gap s"></div>' +
        steps([("1", "Davor", "Perimenopause: Der Zyklus wird oft unregelmäßiger. Manche bemerken zuerst Veränderungen bei Schlaf, Stimmung oder Appetit."),
               ("2", "Die Wechseljahre", "Menopause: Die letzte Regelblutung liegt mindestens ein Jahr zurück. Der Östrogenspiegel liegt dauerhaft niedriger als zuvor."),
               ("3", "Danach", "Postmenopause: Der Körper hat sich eingestellt. Bei vielen werden Beschwerden ruhiger, die neuen Alltagsregeln bleiben wichtig.")], 3) +
        '<div class="gap l"></div><h2>Was Frauen häufig berichten</h2>'
        '<p style="margin-bottom:3.4mm">Nicht jede erlebt alles, und wie stark, ist sehr verschieden. Diese fünf Punkte werden am häufigsten beschrieben:</p>'
        '<div class="rows">'
        '<div class="row"><span class="n">1</span><span class="tx" style="font-size:10.4pt">Die Körperform verändert sich<br><span class="sd" style="font-family:var(--sans);font-weight:400">Oft wandert Gewicht eher in die Körpermitte, auch wenn die Waage kaum etwas zeigt.</span></span><span></span></div>'
        '<div class="row"><span class="n">2</span><span class="tx" style="font-size:10.4pt">Der Schlaf wird unruhiger<br><span class="sd" style="font-family:var(--sans);font-weight:400">Nächtliches Aufwachen und Hitze kosten Erholung. Wer schlecht schläft, hat am Tag meist mehr Appetit.</span></span><span></span></div>'
        '<div class="row"><span class="n">3</span><span class="tx" style="font-size:10.4pt">Der Appetit schlägt öfter aus<br><span class="sd" style="font-family:var(--sans);font-weight:400">Viele merken mehr Heißhunger, besonders nachmittags und abends.</span></span><span></span></div>'
        '<div class="row"><span class="n">4</span><span class="tx" style="font-size:10.4pt">Muskeln halten sich weniger von selbst<br><span class="sd" style="font-family:var(--sans);font-weight:400">Mit den Jahren geht Muskelmasse leichter verloren, wenn man nichts dagegen tut.</span></span><span></span></div>'
        '<div class="row"><span class="n">5</span><span class="tx" style="font-size:10.4pt">Stress wirkt stärker<br><span class="sd" style="font-family:var(--sans);font-weight:400">Dauerstress und wenig Pausen machen sich bei vielen deutlicher bemerkbar als früher.</span></span><span></span></div>'
        '</div><div class="gap"></div>'
        '<div class="note cut"><b>Dein Stoffwechsel ist nicht kaputt.</b> Er arbeitet unter neuen Bedingungen. Wer das weiß, hört auf, sich zu fragen, was sie falsch macht, und fängt an zu fragen, was jetzt hilft.</div>'))

    P.append(page(R, 4,
        chap("02", "Kapitel 2", "Fünf Stellschrauben", "Vieles von dem, was sich jetzt verändert, lässt sich im Alltag beeinflussen. Diese fünf helfen in jeder Phase.") +
        '<span class="rule"></span>'
        '<h2>Stellschraube 1: Eiweiß</h2>'
        '<p>Eiweiß sättigt am längsten, unterstützt den Erhalt deiner Muskeln und macht Heißhunger oft leiser. Plane zu jeder Hauptmahlzeit eine Eiweißquelle ein, etwa in Handflächengröße. '
        'Die Werte sind gerundete Richtwerte.</p>'
        '<div class="gap s"></div><div class="cols3" style="gap:3.2mm">' +
        "".join(tile(a, "ca. %d g Eiweiß" % b) for a, b in [
            ("250 g Magerquark", round(N["magerquark"][1]*2.5)), ("200 g Skyr", round(N["skyr"][1]*2)), ("150 g Hähnchen (roh)", round(N["haehnchen"][1]*1.5)),
            ("2 Eier", round(N["ei"][1]*1.1)), ("150 g gegarte Linsen", round(N["linsen"][1]*1.5)), ("150 g Lachs (roh)", round(N["lachs"][1]*1.5))]) +
        '</div><div class="gap s"></div>'
        '<div class="note"><b>Schnelle Umbauten:</b> Statt Marmeladenbrot gibt es Quark mit Beeren oder Rührei. Auf den Teller kommt zuerst die Eiweißquelle, der Rest drumherum.</div>'
        '<div class="gap l"></div>'
        '<h2>Stellschraube 2: Kraft in den Alltag bringen</h2>'
        '<div class="cols2" style="gap:8mm"><div>'
        '<p>Kraft-Einheiten erinnern deinen Körper daran, Muskeln zu behalten, und stärken Knochen und Gelenke. Zwei bis drei kurze Einheiten pro Woche sind ein guter Start.</p>'
        '<div class="gap s"></div>' +
        lst(["20 bis 30 Minuten pro Einheit genügen", "Erst Wiederholungen steigern, dann das Gewicht", "Zehn Minuten Gehen nach dem Essen als Zugabe"]) +
        '</div><div><span class="kicker" style="margin-bottom:1.6mm">Übungen für zu Hause</span>' +
        lst(["Aufstehen vom Stuhl (Kniebeuge)", "Treppenstufe hochsteigen", "Wandliegestütz", "Rudern mit Band oder Rucksack", "Hüftheben auf dem Rücken"]) +
        '</div></div><div class="gap s"></div>'
        '<p class="small">Bei Gelenkbeschwerden, Osteoporose oder anderen Vorerkrankungen klärst du die passende Belastung vorher ärztlich. Im Coaching zeige ich dir jede Übung per Video und passe sie an.</p>'))

    P.append(page(R, 5,
        kicker("Kapitel 2 · Fortsetzung") +
        '<h2>Stellschraube 3: Schlaf ernst nehmen</h2>'
        '<p>Wer schlecht schläft, hat am nächsten Tag meist mehr Hunger und weniger Selbstkontrolle. Schlaf ist kein Luxus, sondern Teil deines Plans.</p>'
        '<div class="gap s"></div><div class="cols2" style="gap:8mm">' +
        lst(["Feste Schlafenszeiten, auch am Wochenende", "Kühles Schlafzimmer und eine leichte Decke", "Atmungsaktive Nachtwäsche"]) +
        lst(["Abends früher vom Bildschirm weg", "Nicht zu spät und nicht zu schwer essen", "Koffein nur am Vormittag"]) +
        '</div><div class="gap l"></div>'
        '<h2>Stellschraube 4: Heißhunger entkoppeln</h2>'
        '<p>Heißhunger kommt meist aus Müdigkeit, Stress oder zu langen Pausen. Das ist ein Muster, und Muster lassen sich ändern.</p>'
        '<div class="gap s"></div>' +
        steps([("1", "Feste Mahlzeiten", "Dann gehst du nicht ausgehungert in den Abend."),
               ("2", "Eiweiß zuerst", "Bei Lust auf Süßes erst etwas Herzhaftes mit Eiweiß, dann bewusst eine kleine Portion."),
               ("3", "Ersetzen", "Stress-Snacking verbieten funktioniert selten. Ersetze es: ein Tee, kurz an die Luft.")], 3) +
        '<div class="gap l"></div>'
        '<h2>Stellschraube 5: Genussmittel im Blick</h2>'
        '<p>Alkohol und Koffein sind nicht verboten. Sie wirken aber auf Schlaf und bei manchen auf Hitzewallungen stärker als früher. Beobachte, wie du reagierst, und entscheide danach.</p>'
        '<div class="gap l"></div>'
        '<div class="tile deep" style="padding:6mm 7mm"><span class="t">Zum Schluss: Geduld mit dem Tempo</span>'
        '<h3 style="font-size:15pt;line-height:1.15;margin-top:1mm;margin-bottom:2mm">Fortschritt fühlt sich jetzt langsamer an, bleibt aber nicht aus.</h3>'
        '<p style="font-size:9.4pt">Fang mit einer Stellschraube an. Miss nicht nur die Waage, sondern auch Hose, Energie und Schlaf. Kleine Routinen schlagen radikale Neustarts.</p></div>'
        '<div class="gap l"></div><h2>Meine Stellschraube</h2><div class="gap s"></div>'
        '<div class="cols3"><div class="tile">' + field("Das drehe ich zuerst") + '</div><div class="tile">' + field("So sieht das konkret aus") + '</div><div class="tile">' + field("Ab wann") + '</div></div>'))

    P.append(page(R, 6,
        chap("03", "Kapitel 3", "Dein Alltag", "Nichts ist verboten. Es geht um Reihenfolge und Zeitpunkt.") +
        '<span class="rule"></span><h2>Ein Tag, der jetzt funktioniert</h2>'
        '<p class="small" style="margin-bottom:3mm">Kein starrer Plan, nur ein Beispiel, wie die Stellschrauben zusammenspielen.</p>'
        '<div class="rows time">'
        '<div class="row"><span class="n">Früh</span><span class="tx" style="font-size:10pt">Eiweiß in den Tag<br><span class="sd" style="font-family:var(--sans);font-weight:400">Skyr-Bowl oder Spinat-Rührei mit Vollkornbrot</span></span><span class="sd">Schraube 1</span></div>'
        '<div class="row"><span class="n">Mittag</span><span class="tx" style="font-size:10pt">Eine Handfläche Eiweiß, viel Gemüse<br><span class="sd" style="font-family:var(--sans);font-weight:400">Danach zehn Minuten spazieren gehen</span></span><span class="sd">Schraube 1 und 2</span></div>'
        '<div class="row"><span class="n">Nachmittag</span><span class="tx" style="font-size:10pt">Der kritische Moment<br><span class="sd" style="font-family:var(--sans);font-weight:400">Hüttenkäse mit Gurke oder Apfel mit Nüssen, vorbereitet</span></span><span class="sd">Schraube 4</span></div>'
        '<div class="row"><span class="n">Abend</span><span class="tx" style="font-size:10pt">Leicht und nicht zu spät<br><span class="sd" style="font-family:var(--sans);font-weight:400">Danach Bildschirm runterfahren</span></span><span class="sd">Schraube 3</span></div>'
        '</div><div class="gap l"></div>'
        '<h2>Vier Irrtümer</h2><div class="gap s"></div>' +
        pairs([("„Mein Stoffwechsel ist kaputt.“", "Er arbeitet unter neuen Bedingungen. Mit Kraft und Eiweiß kannst du viel beeinflussen."),
               ("„Ich muss einfach weniger essen.“", "Zu wenig Essen kann Muskeln kosten und den Schlaf verschlechtern. Meist hilft das Gegenteil: regelmäßig und mit Eiweiß essen."),
               ("„Kraft macht mich breit.“", "Zwei bis drei kurze Einheiten pro Woche sind Erhaltungsarbeit, kein Muskelaufbau-Marathon."),
               ("„Spazieren reicht.“", "Gehen ist wertvoll. Es ersetzt aber keine Kraft-Einheit, sondern ergänzt sie.")]) +
        '<div class="gap l"></div><h2>Deine erste Woche</h2><div class="gap s"></div>' +
        steps([("Tag 1", "Eine Stellschraube", "Such dir genau eine aus Kapitel 2 aus."),
               ("Tag 2–6", "Beobachten", "Setz sie um und fülle abends den Beobachtungsbogen aus."),
               ("Tag 7", "Auswerten", "Was war leicht, was hakte? Das bringst du in unseren Call mit.")], 3)))

    P.append(page(R, 7,
        chap("04", "Kapitel 4", "Beobachten statt raten", "Statt nach Regeln für Zyklusphasen zu suchen, beobachtest du dich selbst. Vier Wochen reichen, um Muster zu sehen.") +
        '<span class="rule"></span>'
        '<table class="fill"><thead><tr><th>Was ich beobachte</th><th>Woche 1</th><th>Woche 2</th><th>Woche 3</th><th>Woche 4</th></tr></thead><tbody>'
        '<tr><td>Schlaf<small>Note 1–5, 5 ist erholsam</small></td><td class="f"></td><td class="f"></td><td class="f"></td><td class="f"></td></tr>'
        '<tr><td>Energie am Tag<small>Note 1–5</small></td><td class="f"></td><td class="f"></td><td class="f"></td><td class="f"></td></tr>'
        '<tr><td>Hunger und Heißhunger<small>Note 1–5, 5 ist sehr stark</small></td><td class="f"></td><td class="f"></td><td class="f"></td><td class="f"></td></tr>'
        '<tr><td>Hitzewallungen<small>ungefähr wie oft pro Woche</small></td><td class="f"></td><td class="f"></td><td class="f"></td><td class="f"></td></tr>'
        '<tr><td>Nächtliches Aufwachen<small>wie viele Nächte</small></td><td class="f"></td><td class="f"></td><td class="f"></td><td class="f"></td></tr>'
        '<tr><td>Stimmung<small>Note 1–5</small></td><td class="f"></td><td class="f"></td><td class="f"></td><td class="f"></td></tr>'
        '<tr><td>Regelblutung<small>ja, nein, wann</small></td><td class="f"></td><td class="f"></td><td class="f"></td><td class="f"></td></tr>'
        '<tr><td>Meine Stellschraube<small>was habe ich umgesetzt?</small></td><td class="f"></td><td class="f"></td><td class="f"></td><td class="f"></td></tr>'
        '</tbody></table><div class="gap l"></div>'
        '<div class="cols2">'
        '<div class="note"><b>Wofür der Bogen gut ist.</b> Du siehst, ob sich etwas bessert, wenn du eine Stellschraube drehst. Und du hast für das Arztgespräch Material, das mehr sagt als „es geht mir nicht gut“.</div>'
        '<div class="note"><b>Was er nicht ist.</b> Er ist keine Diagnose und kein Zyklus-Optimierer. Er macht nur sichtbar, was du ohnehin erlebst.</div></div>'))

    P.append(page(R, 8,
        chap("05", "Kapitel 5", "Das Arztgespräch vorbereiten", "Je klarer du beschreibst, was du erlebst, desto besser kann dir geholfen werden.") +
        '<span class="rule"></span><div class="cols2" style="gap:7mm">'
        '<div><h2>Das bringst du mit</h2>' +
        lst(["Deinen Beobachtungsbogen aus Kapitel 4", "Eine Liste deiner Medikamente und Nahrungsergänzungen", "Deinen Regelkalender, soweit du ihn führst",
             "Vorerkrankungen und was in deiner Familie bekannt ist", "Deine Fragen, aufgeschrieben, damit du nichts vergisst"]) + '</div>'
        '<div><h2>Fragen, die du stellen kannst</h2>' +
        lst(["Passen meine Beschwerden zu den Wechseljahren, oder sollten wir anderes ausschließen?", "Welche Untersuchungen sind in meinem Fall sinnvoll?",
             "Welche Möglichkeiten gibt es, und was spricht jeweils dafür oder dagegen?", "Worauf soll ich bei Ernährung und Bewegung achten?",
             "Wann sollten wir uns wiedersehen?"]) + '</div></div>'
        '<div class="gap l"></div><h2>Themen, die ärztlich geklärt werden können</h2>'
        '<p style="margin-bottom:3.4mm">Ob und welche Untersuchungen sinnvoll sind, entscheidet deine Ärztin oder dein Arzt. Diese Themen kommen häufig zur Sprache:</p>'
        '<div class="cols3" style="gap:3.2mm">' +
        tile("Schilddrüse", "Sie beeinflusst Energie, Gewicht und Stimmung. Ob sie geprüft werden sollte, klärt die Ärztin oder der Arzt.") +
        tile("Eisen und Vitamin D", "Müdigkeit hat viele Ursachen. Manche lassen sich über Blutwerte abklären.") +
        tile("Blutzucker und Blutfette", "Gehören bei vielen zur allgemeinen Vorsorge, gerade bei Veränderungen im Gewicht.") +
        tile("Knochen", "Mit den Wechseljahren rückt die Knochengesundheit stärker in den Blick. Frag nach, wann eine Kontrolle sinnvoll ist.") +
        tile("Schlafprobleme", "Halten sie an, lohnt sich ein ärztliches Gespräch. Der Bogen aus Kapitel 4 hilft dir beim Beschreiben.") +
        tile("Stimmung", "Veränderungen der Stimmung sind ein ernstzunehmendes Thema. Sprich es offen an.") +
        '</div><div class="gap l"></div>'
        '<div class="note cut"><b>Das Gespräch geht vor dem Plan.</b> Wenn Beschwerden dich im Alltag stark einschränken, steht der Arztbesuch vor jeder Änderung an Ernährung oder Bewegung.</div>'))

    def satz(n, t, s):
        return ('<div class="row"><span class="n">%s</span><span class="tx">%s<br><span class="sd">%s</span></span><span></span></div>' % (n, t, s))
    P.append(page(R, 9,
        chap("06", "Kapitel 6", "Zum Mitnehmen", "Eine Stellschraube, vier Wochen, ein ehrlicher Blick auf das Ergebnis.") +
        '<span class="rule"></span><h2>Die fünf Stellschrauben im Überblick</h2><div class="gap s"></div><div class="rows">' +
        satz("1", "Eiweiß", "Zu jeder Hauptmahlzeit eine Eiweißquelle, etwa in Handflächengröße.") +
        satz("2", "Kraft", "Zwei bis drei kurze Einheiten pro Woche, erst Wiederholungen steigern.") +
        satz("3", "Schlaf", "Feste Zeiten, kühles Zimmer, abends früher vom Bildschirm weg.") +
        satz("4", "Heißhunger", "Feste Mahlzeiten, erst Eiweiß, Stress-Snacking ersetzen statt verbieten.") +
        satz("5", "Genussmittel", "Alkohol und Koffein beobachten und danach entscheiden.") +
        '</div><div class="gap l"></div><h2>So gehst du vor</h2><div class="gap s"></div>' +
        steps([("1", "Aussuchen", "Entscheide dich für genau eine Stellschraube aus Kapitel 2."),
               ("2", "Beobachten", "Fülle den Bogen aus Kapitel 4 vier Wochen lang aus."),
               ("3", "Auswerten", "Schau nach vier Wochen, was sich verändert hat, und nimm den Bogen mit ins Gespräch mit deiner Ärztin oder deinem Arzt.")], 3) +
        '<div class="gap l"></div><p class="small soft">' + HINWEIS + ' Dieser Guide stellt keine Diagnose und ersetzt keine Behandlung.</p>', "back"))
    return doc("Wechseljahre — Guide", P, big=True, mid=(2, 3, 6, 8))


# ============================================================================
# GUIDE 4 — Weihnachten (eine Seite)
# ============================================================================
def guide4():
    R = "Weihnachts-Guide"
    sk = macro([("skyr", 200), ("heidel", 100)])
    qk = macro([("magerquark", 250), ("heidel", 100)])
    body = (
        '<div style="display:flex;justify-content:space-between;align-items:flex-start;gap:8mm">'
        '<div>' + kicker("Weihnachten") + '<h1 style="font-size:31pt;line-height:.98">Genießen, ohne hungrig zu starten.</h1></div>'
        '<span style="flex:none;margin-top:1mm;font-family:var(--display);font-weight:800;font-size:8.6pt;letter-spacing:.14em;text-transform:uppercase;'
        'color:#fff;background:var(--blue-deep);padding:2.4mm 4mm;clip-path:polygon(0 0,calc(100% - 2.2mm) 0,100% 2.2mm,100% 100%,0 100%)">Frohe Weihnachten</span></div>'
        '<p class="lead" style="margin-top:2mm">Wer mit knurrendem Magen am Tisch sitzt, entscheidet schlechter und isst schneller. '
        'Mit einem einfachen Ablauf kommst du satt und entspannt zum Weihnachtsessen und kannst es richtig genießen.</p>'
        '<span class="rule"></span>'
        '<div class="rows time">'
        '<div class="row"><span class="n">Morgens</span><span class="tx" style="font-size:11.4pt">Frühstück nach hinten schieben<br>'
        '<span class="sd" style="font-family:var(--sans);font-weight:400;font-size:9.2pt">Etwas später, aber nicht ausfallen lassen. Am besten mit Eiweiß, etwa Rührei oder Skyr.</span></span><span></span></div>'
        '<div class="row"><span class="n">Vormittag</span><span class="tx" style="font-size:11.4pt">Bewegung und Wasser<br>'
        '<span class="sd" style="font-family:var(--sans);font-weight:400;font-size:9.2pt">Ein Spaziergang an der frischen Luft. Dazu genug Wasser oder Tee.</span></span><span></span></div>'
        '<div class="row"><span class="n">Vor dem Essen</span><span class="tx" style="font-size:11.4pt">Nicht hungrig losgehen<br>'
        '<span class="sd" style="font-family:var(--sans);font-weight:400;font-size:9.2pt">Etwa eine Stunde vorher etwas Kleines mit Eiweiß. Drei Ideen unten.</span></span><span></span></div>'
        '<div class="row"><span class="n">Am Tisch</span><span class="tx" style="font-size:11.4pt">Langsam und bewusst<br>'
        '<span class="sd" style="font-family:var(--sans);font-weight:400;font-size:9.2pt">Erst Eiweiß und Gemüse, dann die Beilagen. Nachschlag erst nach zehn Minuten entscheiden.</span></span><span></span></div>'
        '<div class="row"><span class="n">Danach</span><span class="tx" style="font-size:11.4pt">Kurz bewegen, dann normal weiter<br>'
        '<span class="sd" style="font-family:var(--sans);font-weight:400;font-size:9.2pt">Zehn Minuten spazieren. Die nächste Mahlzeit ist wieder ganz normal, ohne Strafe.</span></span><span></span></div>'
        '</div>'
        '<div class="gap"></div><h2>Drei Ideen für den kleinen Snack vorher</h2><div class="gap s"></div>'
        '<div class="cols3">' +
        tile("Shake", "Eiweißpulver mit ungesüßter Mandelmilch. Je nach Pulver rund 20 bis 25 g Eiweiß, schnell gemacht und gut zu trinken.") +
        tile("Skyr mit Beeren", "200 g Skyr mit 100 g Beeren. Etwa %d kcal und %d g Eiweiß." % sk) +
        tile("Quark mit Beeren", "250 g Magerquark mit 100 g Beeren, nach Wunsch mit Zimt. Etwa %d kcal und %d g Eiweiß." % qk) +
        '</div><div class="gap"></div>'
        '<div class="tile deep" style="padding:6mm 7mm"><span class="t">Zum Mitnehmen</span>'
        '<h3 style="font-size:15pt;line-height:1.15;margin-top:1mm;margin-bottom:2.2mm">Ein Essen entscheidet nicht über deinen Weg. Wichtig ist, wie du danach weitermachst.</h3>'
        '<p style="font-size:9.4pt">Nichts ist verboten. Such dir aus, was dir wirklich schmeckt, und lass den Rest stehen.</p></div>'
        '<p class="small soft" style="margin-top:4mm">Kalorien und Eiweiß sind gerundete Richtwerte. ' + HINWEIS + '</p>')
    return doc("Weihnachts-Guide", [page(R, None, body, "back compact")])

if __name__ == "__main__":
    write("wenn-es-laenger-dauert.html", guide1())
    write("rezepte-und-snacks.html", guide2())
    write("wechseljahre.html", guide3())
    write("weihnachten.html", guide4())
    print("ok")
