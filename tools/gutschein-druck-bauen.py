import re, sys
R = sys.argv[1]
src = open(f"{R}/gutschein/gutschein.html", encoding="utf-8").read()

css = re.search(r"<style>(.*?)</style>", src, re.S).group(1)
card = re.search(r"(<section class=\"card\">.*?</section>)", src, re.S).group(1)

# Kontaktzeile fuer die kleine Fassung: Telefon allein, darunter E-Mail und Instagram
old = re.search(r'<p class="contact">.*?</p>', card, re.S).group(0)
new = ('<p class="contact"><b class="tel">+49 1573 9313893</b></p>\n'
       '    <p class="contact more">personalcoach.aaron@gmail.com<span>·</span>Instagram @coach.aaron.hannig</p>')
card = card.replace(old, new, 1)

# A4 hochkant, zwei Gutscheine untereinander. Die Karte wird als Ganzes verkleinert;
# damit die kleinste Schrift gedruckt nicht unter ca. 6,3 pt faellt, sind die
# kleinen Schriften hier im Entwurfsmass angehoben.
extra = """
@page{size:210mm 297mm;margin:0}
html,body{background:#fff}
.sheet{position:relative;width:210mm;height:297mm;background:#fff;overflow:hidden;margin:0 auto}
.slot{position:absolute;left:12mm;width:186mm;height:131.5mm;overflow:visible}
.slot.a{top:11mm}
.slot.b{top:154.5mm}
.slot .card{margin:0;transform:scale(.62626);transform-origin:0 0;position:absolute;left:0;top:0}
/* Schnittmarken: kurze Ecken ausserhalb der Karte */
.mk{position:absolute;background:#8b8b8b}
.mk.h{height:.25mm;width:3.5mm}
.mk.v{width:.25mm;height:3.5mm}
.kicker{font-size:10.4pt}
.field span{font-size:9.6pt}
.what small{font-size:12pt}
.redeem{font-size:12pt;bottom:11mm}
.redeem .contact{font-size:11.4pt}
.redeem .contact .tel{font-size:14.5pt}
.redeem .contact.more{margin-top:1mm}
.redeem .how{margin-bottom:2.2mm}
.merry{font-size:11.6pt}
@media print{.sheet{margin:0}}
"""

def marks(top, left=12, w=186, h=131.5):
    out = []
    for (cx, cy) in [(left, top), (left + w, top), (left, top + h), (left + w, top + h)]:
        dx = -1 if cx == left else 1
        dy = -1 if cy == top else 1
        # waagerechte Marke
        x = cx + (1.5 if dx > 0 else -1.5 - 3.5)
        out.append(f'<i class="mk h" style="left:{x}mm;top:{cy}mm"></i>')
        # senkrechte Marke
        y = cy + (1.5 if dy > 0 else -1.5 - 3.5)
        out.append(f'<i class="mk v" style="left:{cx}mm;top:{y}mm"></i>')
    return "\n".join(out)

html = f"""<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8" />
<title>Gutschein zum Ausschneiden — Personal Coach Aaron</title>
<link rel="stylesheet" href="../fonts/fonts.css" />
<style>{css}{extra}</style>
</head>
<body>
<div class="sheet">
<div class="slot a">{card}</div>
<div class="slot b">{card}</div>
{marks(11)}
{marks(154.5)}
</div>
</body>
</html>
"""
open(f"{R}/gutschein/gutschein-druck.html", "w", encoding="utf-8").write(html)
print("ok")
