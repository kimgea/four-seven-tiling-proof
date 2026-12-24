"""Render the four-page paper from its text and numerical certificates."""
from pathlib import Path
import re
import cairocffi as cairo

root = Path(__file__).resolve().parents[1]
note = (root / "docs/construction.md").read_text()
rows = [list(map(int, l.split())) for l in (root / "docs/pairs.txt").read_text().splitlines()]
pdf = cairo.PDFSurface(str(root / "paper.pdf"), 595, 842)
pdf.set_metadata(cairo.PDF_METADATA_TITLE, "Tiling a rectangle with touching squares of sides 4 and 7")
pdf.set_metadata(cairo.PDF_METADATA_CREATE_DATE, "2026-12-24T00:00:00Z")
c = cairo.Context(pdf)
ink, teal, red = "152f3a", "106960", "af3626"
serif, sans, mono = "Liberation Serif", "Liberation Sans", "DejaVu Sans Mono"


def color(code):
    c.set_source_rgb(*(v/255 for v in bytes.fromhex(code)))


def text(x, y, msg, size=12, face=serif, shade=ink, bold=False):
    c.select_font_face(face, 0, int(bold))
    c.set_font_size(size)
    color(shade)
    if x+c.text_extents(msg)[4] > 555 or y > 820:
        raise ValueError((x, y, msg))
    c.move_to(x, y)
    c.show_text(msg)


def paragraph(y, msg, size=12, width=483, face=serif):
    c.select_font_face(face)
    c.set_font_size(size)
    line = ""
    for word in msg.split():
        test = (line+" "+word).strip()
        if c.text_extents(test)[4] > width:
            text(56, y, line, size, face)
            y += size*1.32
            line = word
        else:
            line = test
    text(56, y, line, size, face)
    return y+size*1.32+9


def page(n, label, title):
    if n > 1:
        c.show_page()
    text(56, 47, "DISCRETE GEOMETRY     /     RESEARCH NOTE", 9, sans, teal, True)
    text(441, 47, "24 DECEMBER 2026", 9, sans, teal, True)
    c.rectangle(56, 60, 483, 0.75)
    c.rectangle(56, 784, 483, 0.75)
    c.fill()
    text(56, 805, label, 9, sans, teal, True)
    text(508, 805, f"0{n} / 04", 9, sans, teal)
    text(56, 109, title, 27)


def section(n):
    body = note.split(f"## {n}. ")[1].split("\n", 1)[1].split("## ")[0]
    body = body.replace("*any*", "any").replace("`--weights`", "the --weights option")
    return re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", body.replace("**","")).strip()


page(1, "01    /    EXISTENCE", "Tiling a rectangle with touching squares")
text(56, 143, "of sides 4 and 7", 27)
paragraph(183, note.split("**Abstract.** ")[1].split("\n")[0], 13)
c.save()
c.translate(56, 295)
c.scale(483/364, 483/364)
for _, x, y, u, v in rows:
    color("b2dbe1")
    c.rectangle(y, x, 4, 4)
    c.fill()
    color("52616c")
    c.set_line_width(.13)
    c.rectangle(y, x, 4, 4)
    c.rectangle(v, u, 7, 7)
    c.stroke()
for _, x, y, u, v in rows:
    a = (max(x,u)+min(x+4,u+7))/2
    b = (max(y,v)+min(y+4,v+7))/2
    color(ink)
    c.set_line_width(.34)
    c.move_to(y+2,x+2)
    c.line_to(b,a)
    c.line_to(v+3.5,u+3.5)
    c.stroke()
    if a in (x,x+4) and b in (y,y+4):
        color(red)
        c.arc(b,a,1.1,0,6.284)
        c.fill()
c.restore()
paragraph(515, "Figure 1. The rectangle is rotated clockwise. Blue squares have side 4. Each line joins a pair through its contact. Red dots indicate the 34 point contacts.", 10, face=sans)
text(56, 581, "Problem and conventions", 18)
y = 610
for p in section(1).split("\n\n"):
    y = paragraph(y, p, 11.5)
if y > 795:
    raise ValueError(y)

page(2, "02    /    DISSECTION", "Building the four panels")
for a,b,label in [(0,47,"47"),(47,75,"28"),(75,103,"28"),(103,150,"47")]:
    x = 56+a*3.22
    color("c7e3e3" if label=="47" else "f2e5ce")
    c.rectangle(x,138,(b-a)*3.22-1,45)
    c.fill()
    text(x+(b-a)*1.61-7,166,label,13,sans,ink,True)
paragraph(205, "Figure 2. Widths across the unrotated rectangle. Each panel has height 364.", 10, face=sans)
y = 251
for p in section(2).split("\n\n")[:-1]:
    if p.startswith("* "):
        for i, item in enumerate(p.splitlines(),1):
            y = paragraph(y, f"{i}.  "+item[2:], 12.5)
    else:
        y = paragraph(y,p,12.5)
text(56, y+16, "Reading the matching", 18)
y = paragraph(y+44, section(3).split("\n\n")[0], 12)
if y > 795:
    raise ValueError(y)

page(3, "03    /    FINITE CERTIFICATE", "The 840 partner indices")
digits = note.split("<!-- ranks -->")[1].split("```")[1].strip().splitlines()
for i,line in enumerate(digits):
    text(56, 145+i*13, f"{42*i+1:03}", 9, mono, teal)
    text(110, 145+i*13, line, 12, mono)
text(56, 420, "The left column gives the one-based ID of the first small square on each line.", 10, sans, teal)
y = 455
for p in section(3).split("```")[-1].strip().split("\n\n")[:-1]:
    if p.startswith("    "):
        for line in p.splitlines():
            text(56, y, line, 10, mono)
            y += 13
        y += 8
    else:
        y = paragraph(y, p, 11.5)
if y > 795:
    raise ValueError(y)

page(4, "04    /    OPTIMALITY FOR FIXED POSITIONS", "Why 34 point contacts are necessary")
y = 149
for p in section(4).split("\n\n"):
    if p.startswith("    "):
        for line in p.splitlines():
            text(56,y,line,10,mono)
            y += 16
        y += 8
    else:
        y = paragraph(y,p,12)
text(56,y+12,"Scope",17)
y = paragraph(y+38, section(5),11.5)
if y > 690:
    raise ValueError(y)
text(56,703,"Sources",15)
text(56,726,"E. Friedman, Math Magic, May 2020.   erich-friedman.github.io/mathmagic/0520.html",10,sans)
text(56,744,"E. Friedman, Mathematics Stack Exchange, August 2025.   math.stackexchange.com/q/5091694",10,sans)
pdf.finish()
