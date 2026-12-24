"""Print-ready vector plate. Read certificate from stdin and write SVG to stdout."""
import sys

print('''<svg xmlns="http://www.w3.org/2000/svg" width="90mm" height="218.4mm"
 viewBox="0 0 150 364" role="img" aria-labelledby="title desc">
<title>A rectangle of 840 touching pairs</title>
<desc>Blue small squares, white large squares. Each line connects one pair.
Red diamonds mark the 34 single-point contacts. Origin at lower left.</desc>
<defs>
<rect id="a" width="4" height="4" fill="#b2dbe1"/>
<rect id="b" width="7" height="7" fill="white"/>
<path id="pt" d="M0 -.8 .8 0 0 .8 -.8 0Z" fill="#ae251f"/>
</defs>
<g transform="translate(0,364) scale(1,-1)">
<g stroke="#52616c" stroke-width=".12">''')
links = []
points = []
for row in sys.stdin:
    i,x,y,u,v = map(int,row.split())
    print(f'<use href="#a" x="{x}" y="{y}"/><use href="#b" x="{u}" y="{v}"/>')
    a = (max(x,u)+min(x+4,u+7))/2
    b = (max(y,v)+min(y+4,v+7))/2
    links.append(f'<path d="M{x+2} {y+2}L{a:g} {b:g} {u+3.5} {v+3.5}"/>')
    if a in (x,x+4) and b in (y,y+4):
        points.append(f'<use href="#pt" x="{a:g}" y="{b:g}"/>')
print('</g><g fill="none" stroke="#112f43" stroke-width=".31" stroke-linecap="round">')
print(*links,sep='\n')
print('</g>')
print(*points,sep='\n')
print('</g></svg>')
