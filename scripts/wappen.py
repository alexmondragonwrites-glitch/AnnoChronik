"""Banner von Cerys Octavia (vierter Lauf) als SVG zeichnen.

Nach lore/cerys-octavia.md, Abschnitt VIII: in Blau ein silberner Adler mit ausgebreiteten Schwingen, eine sich
windende Schlange in seinen Fängen haltend. Aufgehängt wie ein römisches Vexillum, die Enden der Stange mit Smaragden.
Eigene Zeichnung, keine Spielgrafik; anders als die Ornamente mehrfarbig, also als Bild statt als Maske eingebunden.
Aufruf: py -3 scripts/wappen.py
"""

from __future__ import annotations

import math
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"


def Z(x: float) -> str:
    return f"{x:.1f}".rstrip("0").rstrip(".")


def spline(p,n=14):
    q=[p[0]]+p+[p[-1]]; out=[]
    for i in range(1,len(q)-2):
        a,b,c,d=q[i-1],q[i],q[i+1],q[i+2]
        for k in range(n):
            t=k/n
            out.append(tuple(.5*((2*b[j])+(-a[j]+c[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(-a[j]+3*b[j]-3*c[j]+d[j])*t**3) for j in range(2)))
    out.append(p[-1]); return out

def band(mitte,breite):
    l,r=[],[]
    m=len(mitte)
    for i,(x,y) in enumerate(mitte):
        x0,y0=mitte[max(i-1,0)]; x1,y1=mitte[min(i+1,m-1)]
        L=math.hypot(x1-x0,y1-y0) or 1
        nx,ny=-(y1-y0)/L,(x1-x0)/L
        b=breite(i/(m-1))/2
        l.append((x+nx*b,y+ny*b)); r.append((x-nx*b,y-ny*b))
    return l+r[::-1]
def poly(pts):
    return "M"+" L".join(f"{Z(x)} {Z(y)}" for x,y in pts)+"Z"

def feder(a,b,bauch,breite):
    """Feder von der Schulter a zur Spitze b, gebogen um bauch, in der Mitte am breitesten."""
    mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2; L=math.hypot(b[0]-a[0],b[1]-a[1])
    nx,ny=(b[1]-a[1])/L,-(b[0]-a[0])/L
    c=(mx+nx*bauch,my+ny*bauch)
    pts=[((1-t)**2*a[0]+2*t*(1-t)*c[0]+t*t*b[0],(1-t)**2*a[1]+2*t*(1-t)*c[1]+t*t*b[1]) for t in [k/30 for k in range(31)]]
    return poly(band(pts,lambda t:breite*math.sin(math.pi*min(1,.12+.88*t)**1.25)**.8+.4 if t<1 else 0))


BLAU="#14264a"; SILBER="url(#si)"; FUGE=f'stroke="{BLAU}" stroke-linejoin="round"'

def f(a,b,bauch,br,w=1.5): return f'<path d="{feder(a,b,bauch,br)}" {FUGE} stroke-width="{w}"/>'

def schwinge():
    """Rechte Schwinge (vom Betrachter), die linke ist ihr Spiegelbild."""
    s=[]
    # Armschwingen: vom Arm nach unten
    for a,b,bauch,br in [((113,82),(119,118),-3,10.5),((119,78),(130,121),-4,11.5),((126,73),(142,121),-5,12),((133,68),(153,118),-6,12.5),((139,63),(164,112),-7,12.5)]:
        s.append(f(a,b,bauch,br))
    # Handschwingen: Fächer von unten nach oben
    for b,bauch,br in [((174,104),-7,12.5),((182.5,92),-7,12.5),((188.5,78),-6,12.5),((192,62.5),-5,12),((192,46.5),-3,11.5),((188,31),0,11),((180,17),3,10)]:
        s.append(f((141,60),b,bauch,br))
    # Große Decken
    for a,b,bauch,br in [((112,78),(119,98),-2,9),((118,74),(129,99),-3,9.5),((125,69),(139,97),-3,9.5),((132,64),(149,92),-4,9.5),((137,60),(157,84),-4,9.5),((139,57),(162,73.5),-3,9.5),((140,54),(164,61),-2,9),((140,52),(163,48),0,8.5),((139,50),(158,36),2,8)]:
        s.append(f(a,b,bauch,br,1.4))
    # Kleine Decken
    for a,b,bauch,br in [((111,73),(118,86),-1,7.5),((117,69),(126,84.5),-2,7.5),((123,64),(134,81),-2,7.5),((129,59),(141,76),-2,7.5),((133,56),(146,68),-2,7.5),((134,53),(148.5,58.5),-1,7.5),((134,51),(148,48.5),0,7)]:
        s.append(f(a,b,bauch,br,1.2))
    # Arm: vorderer Flügelrand
    arm=spline([(104,76),(113,69),(122,60),(130,51),(139,44.5),(149,40)])
    s.append(f'<path d="{poly(band(arm,lambda t:13*(1-t)**.7+3.2*t+.6))}" {FUGE} stroke-width="1.4"/>')
    return "".join(s)

def stoss():
    s=[]
    for dx,y,br in [(27,158,10),(-27,158,10),(18.5,165,10.5),(-18.5,165,10.5),(9.5,169.5,11),(-9.5,169.5,11),(0,171.5,11.5)]:
        s.append(f((100+dx*.16,114),(100+dx,y),0,br))
    return "".join(s)

def rumpf():
    s=[f'<path d="M100 64C112 64 119 74 119 88C119 106 111 122 100 130C89 122 81 106 81 88C81 74 88 64 100 64Z" {FUGE} stroke-width="1.4"/>']
    # Brustgefieder: versetzte Schuppen
    for r,y in enumerate(range(79,121,6)):
        n=[5,6,5,4,4,3,2][r]; w=6.2
        for k in range(n):
            x=100+(k-(n-1)/2)*w
            s.append(f'<path d="M{Z(x-2.6)} {y}Q{Z(x)} {Z(y+5.2)} {Z(x+2.6)} {y}" fill="none" stroke="{BLAU}" stroke-width="1" stroke-linecap="round"/>')
    return "".join(s)

def kopf():
    hals=spline([(101,80),(103,69),(103,58),(98,49),(91,45.5)])
    s=[f'<path d="{poly(band(hals,lambda t:25*(1-t)**.9+13.2*t))}" {FUGE} stroke-width="1.3"/>']
    s.append(kragen())
    # Haupt mit Hakenschnabel, nach rechts (heraldisch) gewandt, im Bild links
    s.append(f'<path d="M104 47C104.5 38.5 98 33.5 90.5 34C84 34.4 80 38 77.6 41.6C72 42 67.4 45.4 66.8 51.2C66.6 53.6 67.3 55.8 68.3 57.6C69.3 53.6 71.6 51.4 75 51C77.4 53 80.5 53.6 83.4 53.2C85.6 56.4 90 58.6 95 57.4C100.6 56 103.7 52.4 104 47Z" {FUGE} stroke-width="1.1"/>')
    s.append(f'<path d="M78.6 41.8C80.4 44.6 80.6 48.4 79 52.4M70.5 49.4C73.4 47.9 76.6 47.6 79.6 48.2" fill="none" stroke="{BLAU}" stroke-width="1.1" stroke-linecap="round"/>')
    s.append(f'<path d="M83.4 42.4L91 40.6" stroke="{BLAU}" stroke-width="1.5" stroke-linecap="round"/><circle cx="87.2" cy="43.9" r="1.75" fill="{BLAU}"/>')
    return "".join(s)

def kragen():
    """Halsgefieder: drei Reihen von unten nach oben, über Rumpf und Hals gelegt."""
    s=[]
    for a,b,br in [((90,68),(85,85),8.5),((112,66),(117.5,84),8.5),((95,68),(92.5,90),8.5),((107,67),(110,89.5),8.5),((101,67),(101.2,92.5),9),
                   ((93,58),(88,74),7.5),((109.5,55),(116,71.5),7.5),((98,58),(96,78),8),((105,57),(107.5,77.5),8),
                   ((96,52),(92.5,64.5),6.5),((107,48),(113.5,60.5),6.5),((101.5,52),(102.4,67.5),7.5)]:
        s.append(f(a,b,0,br,1.15))
    return "".join(s)

def schlange():
    """Windet sich durch beide Fänge; Kopf links erhoben, gegen den Adler gerichtet."""
    pts=[(47,117),(39.5,122),(36,132),(42,142),(54,144),(65,138),(76,134),(88,140),(100,148),(112,141),(124,134),(136,138),(146,147),(158,148),(165,140),(161,131),(152,131),(150,137)]
    m=spline(pts); br=lambda t:(4.6+4.4*min(1,t/.12))*(1 if t<.55 else max(.14,1-(t-.55)/.45)**.75)
    s=[f'<path d="{poly(band(m,br))}" {FUGE} stroke-width="3.2" paint-order="stroke"/>']
    for k in range(16,int(len(m)*.93),6):      # Schuppenbänder
        (x0,y0),(x1,y1)=m[k-1],m[k+1]; L=math.hypot(x1-x0,y1-y0); nx,ny=-(y1-y0)/L,(x1-x0)/L; b=br(k/(len(m)-1))*.34
        tx,ty=(x1-x0)/L,(y1-y0)/L; x,y=m[k]
        s.append(f'<path d="M{Z(x+nx*b)} {Z(y+ny*b)}L{Z(x+tx*1.7)} {Z(y+ty*1.7)}L{Z(x-nx*b)} {Z(y-ny*b)}" fill="none" stroke="{BLAU}" stroke-width=".95" stroke-linejoin="round"/>')
    s.append(f'<path d="M45 121C42.6 117.4 44 112.6 48.4 110.6C52 108.6 57.6 107.6 61.4 108.4C60.6 112 57 115.6 53.6 117.6C51 119.6 48 121.4 45 121Z" {FUGE} stroke-width="1.6" paint-order="stroke"/>')
    s.append(f'<circle cx="51.8" cy="112.2" r="1.15" fill="{BLAU}"/><g fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M60.6 109L67 105.6L72 106.4M67 105.6L70 101.4" stroke="{BLAU}" stroke-width="3.6"/><path d="M60.6 109L67 105.6L72 106.4M67 105.6L70 101.4" stroke="#f0c75a" stroke-width="1.3"/></g>')
    return "".join(s)

def beine():
    s=[]
    for v in (-1,1):
        h=spline([(100+v*7,112),(100+v*14,121),(100+v*21,129)])
        s.append(f'<path d="{poly(band(h,lambda t:15*(1-t)**.8+5.4))}" {FUGE} stroke-width="1.3"/>')
        for a,b in [((6,110),(13,123)),((11,112),(18,125)),((3,116),(9,127))]:
            s.append(f((100+v*a[0],a[1]),(100+v*b[0],b[1]),0,6,1))
    return "".join(s)

def faenge():
    s=[]
    for v in (-1,1):
        x=100+v*22.5
        s.append(f'<circle cx="{Z(x)}" cy="130" r="4.1" {FUGE} stroke-width="1"/>')
        for dx,k in ((-6.2,-1.6),(0,0),(6.2,1.6)):
            m=spline([(x,130),(x+dx*.95,133),(x+dx*1.12,138.5),(x+dx*.9+k,144.6)])
            s.append(f'<path d="{poly(band(m,lambda t:4.2*(1-t)**.6+.35))}" {FUGE} stroke-width="1.1" paint-order="stroke"/>')
    return "".join(s)

def adler():
    w=schwinge()
    return ('<g fill="url(#si)">'+stoss()+f'<g>{w}</g><g transform="translate(200 0) scale(-1 1)">{w}</g>'+beine()+rumpf()+kopf()+schlange()+faenge()+'</g>')

def banner():
    B,H=240,262
    stufen=[]
    for k in range(57):
        u=k/56; h=.5+.5*math.sin(2*math.pi*(3.4*u+.12)+.7*math.sin(2*math.pi*1.3*u)); r,g,bl=[round(x+(y-x)*h) for x,y in zip((15,29,60),(30,54,104))]
        stufen.append(f'<stop offset="{u:.3f}" stop-color="#{r:02x}{g:02x}{bl:02x}"/>')
    fransen="".join(f'<path d="M{Z(24+k*4)} 228V{Z(240+1.6*math.sin(k*1.7))}" />' for k in range(49))
    ringe="".join(f'<path d="M{x-3} 20.5a3.4 8 0 0 0 0 16h6a3.4 8 0 0 0 0-16z"/>' for x in (38,79,120,161,202))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{B}" height="{H}" viewBox="0 0 {B} {H}">
<defs>
<linearGradient id="si" gradientUnits="userSpaceOnUse" x1="60" y1="15" x2="140" y2="175"><stop offset="0" stop-color="#ffffff"/><stop offset=".5" stop-color="#e8edf3"/><stop offset="1" stop-color="#c3ccd8"/></linearGradient>
<linearGradient id="go" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6dc8b"/><stop offset=".45" stop-color="#d3a536"/><stop offset="1" stop-color="#8f6710"/></linearGradient>
<radialGradient id="sm" cx=".38" cy=".32" r=".75"><stop offset="0" stop-color="#7fe3c2"/><stop offset=".45" stop-color="#0b8a69"/><stop offset="1" stop-color="#03402f"/></radialGradient>
<linearGradient id="st">{"".join(stufen)}</linearGradient>
<linearGradient id="sch" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#050b1a" stop-opacity=".55"/><stop offset=".12" stop-color="#050b1a" stop-opacity="0"/><stop offset=".8" stop-color="#050b1a" stop-opacity="0"/><stop offset="1" stop-color="#050b1a" stop-opacity=".35"/></linearGradient>
</defs>
<path d="M22 30H218V228H22Z" fill="url(#st)"/><path d="M22 30H218V228H22Z" fill="url(#sch)"/>
<path d="M28 38H212V222H28Z" fill="none" stroke="#d3a536" stroke-width="2.2"/><path d="M32.4 42.4H207.6V217.6H32.4Z" fill="none" stroke="#d3a536" stroke-width=".8"/>
<g transform="translate(26.2 42) scale(.938)">{adler()}</g>
<g stroke="#c89a2c" stroke-width="2.3" stroke-linecap="round">{fransen}</g><path d="M22 224.5H218V230H22Z" fill="url(#go)"/>
<path d="M12 25H228V32H12Z" fill="url(#go)"/><g fill="url(#go)">{ringe}</g>
<g stroke="#7d590c" stroke-width=".8"><circle cx="10" cy="28.5" r="8" fill="url(#go)"/><circle cx="230" cy="28.5" r="8" fill="url(#go)"/></g><circle cx="10" cy="28.5" r="4.6" fill="url(#sm)"/><circle cx="230" cy="28.5" r="4.6" fill="url(#sm)"/>
</svg>
'''


def main() -> int:
    (ASSETS / "adlerbanner.svg").write_text(banner(), encoding="utf-8", newline="\n")
    print("adlerbanner.svg geschrieben")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
