#!/usr/bin/env python3
"""Generate banner.svg for "From Crown to Dust" — all shapes hand-coded."""
import math, random, os

OUT = "/Users/avada/Project/youtube-work-project/kenh/lich-su-toan-tap/branding"
W, H = 2560, 1440
INK = "#1a1410"
PARCH = "#f1e4c8"
GOLD = "#E8B423"
GOLD_D = "#C58F14"
GOLD_L = "#F7D46A"
GREEN = "#0C7A52"
GREEN_D = "#085A3C"
RED = "#B5412C"
SW = 6  # standard ink stroke
GY = 1175  # ground line

rnd = random.Random(7)
P = []  # svg parts


def add(s):
    P.append(s)


def ink(w=SW):
    return f'stroke="{INK}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'


def poly(pts, fill, w=SW, extra=""):
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon points="{d}" fill="{fill}" {ink(w)} {extra}/>'


def rect(x, y, w, h, fill, sw=SW, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" {ink(sw)} {extra}/>'


# ------------------------------------------------------------------ defs
add(f'''<defs>
<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@700;900&amp;family=Inter:wght@600;700&amp;display=block');
.t {{ font-family: 'Cinzel', serif; font-weight: 900; }}
.s {{ font-family: 'Inter', sans-serif; font-weight: 600; }}
.lab {{ font-family: 'Cinzel', serif; font-weight: 700; }}
</style>
<linearGradient id="sky" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#f7dc92"/>
  <stop offset="0.22" stop-color="#f4e3b8"/>
  <stop offset="0.5" stop-color="{PARCH}"/>
  <stop offset="0.8" stop-color="#e6d8bb"/>
  <stop offset="1" stop-color="#d6c7aa"/>
</linearGradient>
<radialGradient id="vig" cx="0.5" cy="0.5" r="0.75">
  <stop offset="0.55" stop-color="#7a5320" stop-opacity="0"/>
  <stop offset="1" stop-color="#7a5320" stop-opacity="0.38"/>
</radialGradient>
<radialGradient id="glowL" cx="0.5" cy="0.5" r="0.5">
  <stop offset="0" stop-color="#fff2b8" stop-opacity="0.95"/>
  <stop offset="0.5" stop-color="#f8d66a" stop-opacity="0.45"/>
  <stop offset="1" stop-color="#f8d66a" stop-opacity="0"/>
</radialGradient>
<radialGradient id="clear" cx="0.5" cy="0.5" r="0.5">
  <stop offset="0" stop-color="{PARCH}" stop-opacity="0.92"/>
  <stop offset="0.6" stop-color="{PARCH}" stop-opacity="0.75"/>
  <stop offset="1" stop-color="{PARCH}" stop-opacity="0"/>
</radialGradient>
<radialGradient id="rmg" cx="0.5" cy="0.5" r="0.5">
  <stop offset="0.2" stop-color="white"/><stop offset="1" stop-color="black"/>
</radialGradient>
<radialGradient id="haze" cx="0.5" cy="0.5" r="0.5">
  <stop offset="0" stop-color="#b9a988" stop-opacity="0.55"/>
  <stop offset="1" stop-color="#b9a988" stop-opacity="0"/>
</radialGradient>
<linearGradient id="ground" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#d9b56a"/>
  <stop offset="0.45" stop-color="#d2b27a"/>
  <stop offset="1" stop-color="#bfae90"/>
</linearGradient>
<linearGradient id="ground2" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#e6c98a"/>
  <stop offset="0.5" stop-color="#e0c795"/>
  <stop offset="1" stop-color="#cfc1a6"/>
</linearGradient>
<linearGradient id="tline" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="{GOLD}"/>
  <stop offset="0.5" stop-color="#c9a24a"/>
  <stop offset="1" stop-color="#9c907a"/>
</linearGradient>
<filter id="stain" x="0" y="0" width="100%" height="100%">
  <feTurbulence type="fractalNoise" baseFrequency="0.0022 0.0035" numOctaves="3" seed="11"/>
  <feColorMatrix type="matrix" values="0 0 0 0 0.45  0 0 0 0 0.30  0 0 0 0 0.12  0 0 0 1.1 -0.52"/>
</filter>
</defs>''')

# ------------------------------------------------------------------ background parchment + map
add(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
add(f'<rect width="{W}" height="{H}" filter="url(#stain)" opacity="0.55"/>')

# graticule (old-map lat/long)
g = []
for i in range(-6, 7):
    rx = abs(i) * 230
    if i == 0:
        g.append(f'<line x1="1280" y1="-40" x2="1280" y2="{H+40}"/>')
    else:
        sweep = 1 if i > 0 else 0
        g.append(f'<path d="M1280,-60 A{rx},{H*0.62} 0 0 {sweep} 1280,{H+60}" fill="none"/>')
for j, y in enumerate(range(120, H, 170)):
    g.append(f'<path d="M-20,{y} Q1280,{y-60} 2580,{y}" fill="none"/>')
add(f'<g stroke="#7a5a30" stroke-width="2.2" opacity="0.2">{"".join(g)}</g>')

# portolan rhumb lines from a compass rose (top right)
CX, CY = 1985, 215
rl = []
for k in range(16):
    a = k * math.pi / 8
    rl.append(f'<line x1="{CX}" y1="{CY}" x2="{CX+3200*math.cos(a):.0f}" y2="{CY+3200*math.sin(a):.0f}"/>')
add(f'<g stroke="#8a5a2a" stroke-width="2" stroke-dasharray="14 10" opacity="0.22">{"".join(rl)}</g>')

# faint coastline scribbles (invented land masses, map feel)
coast = [
    "M 40 300 C 120 250, 220 290, 300 240 S 420 180, 520 230 S 600 330, 560 400",
    "M 700 120 C 790 90, 860 150, 950 120 S 1090 70, 1150 130 S 1120 230, 1040 250 S 880 240, 800 210 S 680 170, 700 120 Z",
    "M 1500 60 C 1580 40, 1650 90, 1700 70 S 1800 60, 1790 120 S 1690 170, 1620 150 S 1480 110, 1500 60 Z",
    "M 2200 420 C 2280 380, 2380 430, 2460 400 S 2570 380, 2600 430",
]
add(f'<g fill="none" stroke="#6e4f28" stroke-width="3" opacity="0.28" stroke-linecap="round">' +
    "".join(f'<path d="{c}"/>' for c in coast) + "</g>")
# hatching inside the island shapes
add('<g stroke="#6e4f28" stroke-width="2" opacity="0.16">' +
    "".join(f'<line x1="{x}" y1="{140}" x2="{x+40}" y2="{210}"/>' for x in range(760, 1090, 26)) +
    "".join(f'<line x1="{x}" y1="{75}" x2="{x+30}" y2="{135}"/>' for x in range(1530, 1760, 24)) + "</g>")

# compass rose
def compass(cx, cy, r):
    s = [f'<g opacity="0.7">']
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="4"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{r-14}" fill="none" stroke="{INK}" stroke-width="2"/>')
    for k in range(32):
        a = k * math.pi / 16
        r1 = r - 14
        r2 = r - (4 if k % 4 == 0 else 9)
        s.append(f'<line x1="{cx+r1*math.cos(a):.1f}" y1="{cy+r1*math.sin(a):.1f}" x2="{cx+r2*math.cos(a):.1f}" y2="{cy+r2*math.sin(a):.1f}" stroke="{INK}" stroke-width="2"/>')
    for k in range(8):
        a = k * math.pi / 4 - math.pi / 2
        L = r * (1.05 if k % 2 == 0 else 0.62)
        wdt = r * 0.16
        tip = (cx + L * math.cos(a), cy + L * math.sin(a))
        lft = (cx + wdt * math.cos(a - math.pi / 2), cy + wdt * math.sin(a - math.pi / 2))
        rgt = (cx + wdt * math.cos(a + math.pi / 2), cy + wdt * math.sin(a + math.pi / 2))
        c1 = GOLD if k % 2 == 0 else "#e9d9b4"
        c2 = GREEN if k % 2 == 0 else "#b89f72"
        s.append(poly([(cx, cy), lft, tip], c1, 3))
        s.append(poly([(cx, cy), tip, rgt], c2, 3))
    s.append(f'<circle cx="{cx}" cy="{cy}" r="9" fill="{PARCH}" {ink(3)}/>')
    s.append(f'<text x="{cx}" y="{cy-r*1.05-14}" text-anchor="middle" class="lab" font-size="40" fill="{INK}">N</text>')
    s.append('</g>')
    return "".join(s)

add(compass(CX, CY, 105))

# ------------------------------------------------------------------ glow behind left crown
add(f'<ellipse cx="290" cy="690" rx="560" ry="520" fill="url(#glowL)"/>')
# rays
rays = []
for k in range(24):
    a0 = k * 2 * math.pi / 24
    a1 = a0 + math.pi / 36
    R = 900
    rays.append(f'<polygon points="290,680 {290+R*math.cos(a0):.0f},{680+R*math.sin(a0):.0f} {290+R*math.cos(a1):.0f},{680+R*math.sin(a1):.0f}"/>')
add(f'<mask id="rm"><rect width="{W}" height="{H}" fill="black"/><circle cx="290" cy="680" r="760" fill="url(#rmg)"/></mask>')
add(f'<g fill="#f5c94a" opacity="0.28" mask="url(#rm)">{"".join(rays)}</g>')

# dusty haze on the right
add(f'<ellipse cx="2330" cy="760" rx="520" ry="560" fill="url(#haze)"/>')


# ------------------------------------------------------------------ crown helper
def crown(cx, cy, w, gold=GOLD, dark=GOLD_D, jewels=(RED, GREEN, "#2f5fa8"), sw=SW, broken=False):
    """Generic five-point crown; (cx,cy) = centre of the base band."""
    h = w * 0.62
    bh = w * 0.2
    x0, x1 = cx - w / 2, cx + w / 2
    ytop = cy - h
    band_top = cy - bh / 2
    s = []
    # crown body with points
    pts = [(x0, cy + bh / 2), (x0, band_top)]
    peaks = [(x0 - w * 0.04, ytop + h * 0.12), (cx - w * 0.25, ytop + h * 0.32), (cx, ytop - h * 0.05),
             (cx + w * 0.25, ytop + h * 0.32), (x1 + w * 0.04, ytop + h * 0.12)]
    valleys = [(cx - w * 0.36, band_top - h * 0.28), (cx - w * 0.12, band_top - h * 0.3),
               (cx + w * 0.12, band_top - h * 0.3), (cx + w * 0.36, band_top - h * 0.28)]
    body = [(x0, band_top)]
    for i in range(5):
        pk = peaks[i]
        if broken and i == 3:
            pk = (pk[0] + w * 0.03, band_top - h * 0.36)
        body.append(pk)
        if i < 4:
            body.append(valleys[i])
    body.append((x1, band_top))
    body.append((x1, cy + bh / 2))
    body.append((x0, cy + bh / 2))
    s.append(poly(body, gold, sw))
    # base band
    s.append(f'<rect x="{x0-w*0.03:.1f}" y="{band_top:.1f}" width="{w*1.06:.1f}" height="{bh:.1f}" rx="{bh*0.25:.1f}" fill="{dark}" {ink(sw)}/>')
    # jewels on band
    for i, jx in enumerate([-0.3, 0, 0.3]):
        col = jewels[i % len(jewels)]
        if i == 1:
            s.append(poly([(cx, cy - bh * 0.34), (cx + bh * 0.3, cy), (cx, cy + bh * 0.34), (cx - bh * 0.3, cy)], col, sw * 0.6))
        else:
            s.append(f'<circle cx="{cx+jx*w:.1f}" cy="{cy:.1f}" r="{bh*0.24:.1f}" fill="{col}" {ink(sw*0.6)}/>')
    # balls on peaks
    for i, pk in enumerate(peaks):
        if broken and i == 3:
            continue
        s.append(f'<circle cx="{pk[0]:.1f}" cy="{pk[1]-w*0.035:.1f}" r="{w*0.045:.1f}" fill="{gold}" {ink(sw*0.8)}/>')
    # highlight stroke
    s.append(f'<path d="M{x0+w*0.08:.1f},{band_top-h*0.05:.1f} L{x0+w*0.02:.1f},{ytop+h*0.3:.1f}" stroke="#fff3c4" stroke-width="{sw*1.2:.1f}" stroke-linecap="round" opacity="0.8"/>')
    if broken:
        s.append(f'<path d="M{cx+w*0.05:.1f},{ytop+h*0.1:.1f} l{-w*0.05:.1f},{h*0.2:.1f} l{w*0.06:.1f},{h*0.12:.1f} l{-w*0.04:.1f},{h*0.2:.1f}" fill="none" {ink(sw*0.7)}/>')
    return "".join(s)


# ------------------------------------------------------------------ BIG CROWN (left, gleaming)
add(f'<g>{crown(290, 722, 240)}</g>')
# sparkles
def sparkle(x, y, r, col="#fff6cf"):
    return (f'<path d="M{x},{y-r} Q{x+r*0.18},{y-r*0.18} {x+r},{y} Q{x+r*0.18},{y+r*0.18} {x},{y+r} '
            f'Q{x-r*0.18},{y+r*0.18} {x-r},{y} Q{x-r*0.18},{y-r*0.18} {x},{y-r} Z" fill="{col}" {ink(3)}/>')
for (x, y, r) in [(100, 600, 20), (482, 585, 24), (290, 470, 15)]:
    add(sparkle(x, y, r))

# ------------------------------------------------------------------ ground (back hills + front)
back = f'M0,{GY-40} C200,{GY-90} 420,{GY-60} 620,{GY-80} S1000,{GY-40} 1280,{GY-70} S1800,{GY-50} 2060,{GY-75} S2400,{GY-45} 2560,{GY-70} L2560,{H} L0,{H} Z'
add(f'<path d="{back}" fill="url(#ground2)" {ink(5)}/>')

# ------------------------------------------------------------------ LEFT: golden city (RISE)
city = []
SAND = "#efd08a"
SAND_D = "#d9b46a"
# back wall with crenellations
wall_top = 1065
cren = [(20, GY)]
x = 20
cren.append((20, wall_top))
while x < 560:
    cren += [(x, wall_top), (x, wall_top - 24), (x + 22, wall_top - 24), (x + 22, wall_top)]
    x += 40
cren += [(560, wall_top), (560, GY)]
city.append(poly(cren, SAND, 5))


def tower(x, w, top, roof="cone", roofcol=RED, body=SAND, roofh=110, flag=True):
    s = [rect(x, top, w, GY - top, body)]
    cx = x + w / 2
    if roof == "cone":
        s.append(poly([(x - 12, top), (cx, top - roofh), (x + w + 12, top)], roofcol))
        tipy = top - roofh
    else:  # dome
        r = w / 2 + 8
        s.append(f'<path d="M{x-8},{top} A{r},{r*1.05} 0 0 1 {x+w+8},{top} Z" fill="{roofcol}" {ink()}/>')
        s.append(f'<path d="M{cx-r*0.55:.1f},{top-r*0.35:.1f} Q{cx-r*0.35:.1f},{top-r*0.85:.1f} {cx:.1f},{top-r*0.98:.1f}" fill="none" stroke="#fff3c4" stroke-width="7" stroke-linecap="round" opacity="0.8"/>')
        tipy = top - r * 1.05
    if flag:
        s.append(f'<line x1="{cx}" y1="{tipy}" x2="{cx}" y2="{tipy-70}" {ink(5)}/>')
        s.append(poly([(cx, tipy - 70), (cx + 52, tipy - 58), (cx, tipy - 44)], GREEN, 4))
    # windows
    for wy in range(int(top) + 40, GY - 60, 90):
        s.append(f'<path d="M{cx-11},{wy+40} L{cx-11},{wy+12} A11,11 0 0 1 {cx+11},{wy+12} L{cx+11},{wy+40} Z" fill="{INK}"/>')
    # band
    s.append(f'<line x1="{x}" y1="{top+18}" x2="{x+w}" y2="{top+18}" {ink(4)}/>')
    return "".join(s)

city.append(tower(52, 88, 905, "cone", RED, roofh=115))
city.append(tower(398, 92, 895, "cone", RED, roofh=120))
# central palace
city.append(rect(170, 960, 220, GY - 960, SAND))
city.append(tower(215, 130, 880, "dome", GOLD, body="#f3dc9f", flag=False))
city.append(tower(160, 58, 950, "cone", GREEN, roofh=85, flag=False))
city.append(tower(342, 58, 950, "cone", GREEN, roofh=85, flag=False))
# palace gate
city.append(f'<path d="M250,{GY} L250,1060 A30,30 0 0 1 310,1060 L310,{GY} Z" fill="{INK}"/>')
# arches row on palace
for ax in [185, 360]:
    city.append(f'<path d="M{ax},{GY-30} L{ax},{GY-80} A10,10 0 0 1 {ax+20},{GY-80} L{ax+20},{GY-30} Z" fill="{INK}"/>')
# small houses front
houses = [(18, 70, 1070, RED), (100, 60, 1085, "#c86b3a"), (470, 70, 1075, RED), (540, 50, 1090, "#c86b3a")]
for hx, hw, ht, rc in houses:
    city.append(rect(hx, ht, hw, GY - ht, "#f5e0a8", 5))
    city.append(poly([(hx - 8, ht), (hx + hw / 2, ht - 42), (hx + hw + 8, ht)], rc, 5))
    city.append(f'<rect x="{hx+hw/2-9}" y="{ht+22}" width="18" height="22" fill="{INK}"/>')
add("<g>" + "".join(city) + "</g>")

# ------------------------------------------------------------------ MIDDLE monuments (timeline)
mid = []
_GY = GY
GY = 1150
# 1. classical temple (GLORY) — intact, bright marble
tx, tw = 640, 270
MARB = "#f6eedb"
mid.append(rect(tx - 20, GY - 22, tw + 40, 22, "#e3d6b8", 5))
mid.append(rect(tx - 8, GY - 40, tw + 16, 18, "#ece2c9", 5))
col_top, col_bot = 975, GY - 40
for i in range(6):
    cx = tx + 18 + i * (tw - 36) / 5
    mid.append(rect(cx - 13, col_top, 26, col_bot - col_top, MARB, 5))
    mid.append(f'<line x1="{cx}" y1="{col_top+10}" x2="{cx}" y2="{col_bot-8}" stroke="#cdbf9c" stroke-width="3"/>')
    mid.append(rect(cx - 19, col_top - 10, 38, 12, MARB, 4))
mid.append(rect(tx - 10, 945, tw + 20, 22, MARB, 5))
mid.append(rect(tx - 4, 952, tw + 8, 6, GOLD, 0))
mid.append(poly([(tx - 18, 945), (tx + tw / 2, 885), (tx + tw + 18, 945)], MARB, 5))
mid.append(poly([(tx + 30, 938), (tx + tw / 2, 898), (tx + tw - 30, 938)], GOLD, 3))

# 2. stepped pyramid (still standing, weathered)
px, pw, pb = 980, 300, GY
steps = 5
for i in range(steps):
    sw_ = pw - i * 48
    sx = px + (pw - sw_) / 2
    sy = pb - (i + 1) * 36
    mid.append(rect(sx, sy, sw_, 36, "#d8b479" if i % 2 == 0 else "#cfa96c", 5))
# stair
mid.append(poly([(px + pw / 2 - 26, pb), (px + pw / 2 - 16, pb - 180), (px + pw / 2 + 16, pb - 180), (px + pw / 2 + 26, pb)], "#e6c998", 4))
for k in range(1, 9):
    yy = pb - k * 20
    mid.append(f'<line x1="{px+pw/2-24+k*1.1:.0f}" y1="{yy}" x2="{px+pw/2+24-k*1.1:.0f}" y2="{yy}" stroke="{INK}" stroke-width="2.5"/>')
# shrine on top
mid.append(rect(px + pw / 2 - 42, pb - 240, 84, 60, "#b8573c", 5))
mid.append(f'<rect x="{px+pw/2-14}" y="{pb-222}" width="28" height="42" fill="{INK}"/>')
mid.append(rect(px + pw / 2 - 50, pb - 254, 100, 14, "#9f4a32", 4))
# crack on pyramid
mid.append(f'<path d="M{px+60},{pb-40} l14,-22 l-6,-18 l12,-16" fill="none" {ink(3)}/>')

# 3. domed basilica (DECLINE) — dome patched, one tower lost
bx = 1380
STONE = "#dccaa3"
mid.append(rect(bx, 1010, 240, GY - 1010, STONE, 5))
mid.append(f'<path d="M{bx+50},1010 A70,64 0 0 1 {bx+190},1010 Z" fill="#6f9a7f" {ink(5)}/>')
mid.append(rect(bx + 110, 925, 20, 22, STONE, 4))
mid.append(f'<path d="M{bx+60},1010 A60,58 0 0 1 {bx+120},955" fill="none" stroke="#9fc2a7" stroke-width="6" opacity="0.8"/>')
for ax in range(bx + 25, bx + 230, 50):
    mid.append(f'<path d="M{ax},{GY-20} L{ax},{GY-75} A14,14 0 0 1 {ax+28},{GY-75} L{ax+28},{GY-20} Z" fill="{INK}"/>')
# broken side tower stump
mid.append(poly([(bx + 250, GY), (bx + 250, 1000), (bx + 268, 985), (bx + 280, 1004), (bx + 296, 990), (bx + 300, GY)], "#d3c09a", 5))
mid.append(f'<path d="M{bx+20},1030 l18,30 l-8,20 l14,26" fill="none" {ink(3)}/>')

# 4. medieval tower (FALL) — top broken off, leaning cracks
mx = 1760
mid.append(poly([(mx, GY), (mx + 6, 960), (mx + 30, 945), (mx + 44, 968), (mx + 70, 930), (mx + 92, 955), (mx + 116, 940), (mx + 122, GY)], "#cdbb96", 5))
mid.append(f'<path d="M{mx+48},{GY} L{mx+48},1100 A13,13 0 0 1 {mx+74},1100 L{mx+74},{GY} Z" fill="{INK}"/>')
mid.append(f'<rect x="{mx+52}" y="1010" width="16" height="34" fill="{INK}"/>')
mid.append(f'<path d="M{mx+20},975 l16,40 l-10,26 l20,40" fill="none" {ink(3)}/>')
mid.append(f'<path d="M{mx+100},960 l-12,30 l8,22" fill="none" {ink(3)}/>')
# fallen blocks
for (x, y, s, a) in [(mx + 138, GY - 18, 26, 12), (mx + 172, GY - 14, 20, -18), (mx - 30, GY - 16, 22, 25)]:
    mid.append(f'<rect x="{x}" y="{y}" width="{s}" height="{s*0.7:.0f}" fill="#cdbb96" {ink(4)} transform="rotate({a} {x+s/2} {y+s/2})"/>')
GY = _GY
add(f'<g transform="translate(1300 {GY}) scale(0.86) translate(-1300 -1150)">' + "".join(mid) + "</g>")

# ------------------------------------------------------------------ RIGHT: ruins + dust (DUST)
ru = []
RST = "#cfc3a6"
RST_D = "#b3a585"


def broken_column(x, w, top, jag, capital=False):
    s = []
    pts = [(x, GY - 20), (x, top + jag[0])]
    n = len(jag)
    for i, j in enumerate(jag):
        pts.append((x + w * i / (n - 1), top + j))
    pts += [(x + w, GY - 20)]
    s.append(poly(pts, RST, SW))
    for fx in [x + w * 0.3, x + w * 0.62]:
        s.append(f'<line x1="{fx:.0f}" y1="{top+max(jag)+14}" x2="{fx:.0f}" y2="{GY-30}" stroke="{RST_D}" stroke-width="4"/>')
    s.append(rect(x - 12, GY - 26, w + 24, 26, RST_D, 5))
    if capital:
        s.append(rect(x - 16, top - 22, w + 32, 22, RST, 5))
        s.append(f'<path d="M{x-16},{top-22} q-14,12 0,22 M{x+w+16},{top-22} q14,12 0,22" fill="none" {ink(5)}/>')
    return "".join(s)

ru.append(broken_column(2070, 62, 780, [18, 0, 26, 8, 30]))
ru.append(broken_column(2180, 66, 650, [0, 0, 0, 0, 0], capital=True))
# broken architrave piece resting on the tall column, snapped end
ru.append(poly([(2130, 606), (2280, 606), (2296, 620), (2284, 630), (2299, 642), (2130, 642)], RST, SW))
ru.append(broken_column(2470, 58, 840, [10, 30, 0, 22]))
# fallen drums
ru.append(rect(1975, GY - 40, 64, 40, RST, 5))
ru.append(f'<ellipse cx="2039" cy="{GY-20}" rx="12" ry="20" fill="{RST_D}" {ink(5)}/>')
# cracks
ru.append(f'<path d="M2090,880 l14,34 l-10,28 l16,46" fill="none" {ink(3)}/>')
ru.append(f'<path d="M2225,720 l-12,40 l10,30" fill="none" {ink(3)}/>')
# rubble
for (x, y, s, a) in [(2150, GY - 16, 24, 20), (2268, GY - 18, 28, -12), (2540, GY - 16, 22, 30), (2445, GY - 20, 18, -20)]:
    ru.append(f'<rect x="{x}" y="{y}" width="{s}" height="{s*0.7:.0f}" fill="{RST}" {ink(4)} transform="rotate({a} {x+s/2} {y+s/2})"/>')
add("<g>" + "".join(ru) + "</g>")

# dust mound + fallen crown
add(f'<path d="M2240,{GY+4} C2280,{GY-40} 2330,{GY-58} 2380,{GY-50} S2440,{GY-30} 2475,{GY+4} Z" fill="#d7c9aa" {ink(5)}/>')
add(f'<g transform="rotate(-22 2355 {GY-62})">{crown(2355, GY - 62, 150, gold="#c7ad6a", dark="#a68f55", jewels=("#8a6a5a", "#6f8a78", "#6d7890"), sw=5, broken=True)}</g>')
# a broken-off crown point lying in the dust
add(poly([(2290, GY - 20), (2306, GY - 54), (2322, GY - 22)], "#c7ad6a", 4))
# dust half-burying crown
add(f'<path d="M2290,{GY+4} C2320,{GY-26} 2360,{GY-32} 2400,{GY-22} S2440,{GY-6} 2460,{GY+4} Z" fill="#dccfb2" {ink(5)}/>')

# ------------------------------------------------------------------ front ground strip (below monuments)
front = f'M0,{GY} L2560,{GY} L2560,{H} L0,{H} Z'
add(f'<path d="{front}" fill="url(#ground)"/>')
add(f'<line x1="0" y1="{GY}" x2="2560" y2="{GY}" {ink(6)}/>')
# grass/strata ticks on ground
tk = []
for i in range(80):
    x = rnd.uniform(10, 2550)
    y = rnd.uniform(GY + 30, H - 20)
    if 1180 < y < 1360 and 0 < x < 2560 and rnd.random() < 0.6:
        continue
    L = rnd.uniform(16, 34)
    tk.append(f'<path d="M{x:.0f},{y:.0f} q{L/2:.0f},-8 {L:.0f},0" fill="none"/>')
add(f'<g stroke="#8a6a3a" stroke-width="3" opacity="0.35" stroke-linecap="round">{"".join(tk)}</g>')

# ------------------------------------------------------------------ timeline ribbon (bottom)
TLY = 1285
add(f'<line x1="120" y1="{TLY}" x2="2440" y2="{TLY}" stroke="{INK}" stroke-width="18" stroke-linecap="round"/>')
add(f'<line x1="120" y1="{TLY}" x2="2440" y2="{TLY}" stroke="url(#tline)" stroke-width="8" stroke-linecap="round"/>')
add(poly([(2440, TLY - 22), (2486, TLY), (2440, TLY + 22)], "#9c907a", 5))
stages = [(290, "RISE", GOLD), (775, "GLORY", GOLD), (1130, "POWER", GOLD), (1500, "DECLINE", "#c9a24a"), (1820, "FALL", "#b5a07a"), (2300, "DUST", "#9c907a")]
for x, lab, col in stages:
    if not lab:
        continue
    add(f'<circle cx="{x}" cy="{TLY}" r="20" fill="{col}" {ink(5)}/>')
    add(f'<text x="{x}" y="{TLY+78}" text-anchor="middle" class="lab" font-size="40" letter-spacing="8" fill="{INK}" opacity="0.85">{lab}</text>')

# ------------------------------------------------------------------ dust particles drifting right/up
dp = []
for i in range(260):
    t = rnd.random()
    x = 1980 + rnd.random() ** 0.7 * 600
    # dust rises from ruins and drifts up/right
    y = rnd.uniform(260, 1120) - (x - 1980) * rnd.uniform(0, 0.5)
    if y < 40:
        continue
    r = rnd.uniform(2, 8) * (0.6 + 0.8 * rnd.random())
    op = rnd.uniform(0.25, 0.75)
    col = rnd.choice(["#8b7355", "#a08a68", "#6d5a42", "#b9a27a"])
    dp.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="{col}" opacity="{op:.2f}"/>')
add("<g>" + "".join(dp) + "</g>")


# dust puffs (cartoon clouds) drifting off the column tops
def puff(cx, cy, s, col="#dccdb0", op=0.8):
    circles = [(-0.9, 0.15, 0.55), (-0.35, -0.25, 0.7), (0.3, -0.2, 0.62), (0.85, 0.12, 0.5), (0, 0.2, 0.6)]
    outline = "".join(f'<circle cx="{cx+dx*s:.0f}" cy="{cy+dy*s:.0f}" r="{r*s+3.5:.0f}" fill="#6d5a42"/>' for dx, dy, r in circles)
    fill = "".join(f'<circle cx="{cx+dx*s:.0f}" cy="{cy+dy*s:.0f}" r="{r*s:.0f}" fill="{col}"/>' for dx, dy, r in circles)
    return f'<g opacity="{op}">{outline}{fill}</g>'

add(puff(2120, 730, 40))
add(puff(2300, 540, 52))
add(puff(2440, 400, 44, op=0.65))
add(puff(2520, 780, 34))
add(puff(2520, 250, 36, op=0.5))

# ------------------------------------------------------------------ vignette
add(f'<rect width="{W}" height="{H}" fill="url(#vig)"/>')

# ------------------------------------------------------------------ SAFE AREA content
# soft clearing behind title
add(f'<ellipse cx="1280" cy="715" rx="920" ry="270" fill="url(#clear)"/>')

T1Y, T2Y = 652, 796
FS1, FS2 = 162, 162


def title_line(txt, x, y, fs, anchor="middle"):
    common = f'x="{x}" y="{y}" text-anchor="{anchor}" class="t" font-size="{fs}" letter-spacing="3"'
    return (
        f'<text {common} fill="{INK}" stroke="{INK}" stroke-width="30" stroke-linejoin="round" opacity="0.28" transform="translate(9 12)">{txt}</text>'
        f'<text {common} fill="{INK}" stroke="{INK}" stroke-width="30" stroke-linejoin="round">{txt}</text>'
        f'<text {common} fill="{GOLD}" stroke="{GREEN}" stroke-width="16" stroke-linejoin="round" paint-order="stroke">{txt}</text>'
    )

add(title_line("From Crown", 1280, T1Y, FS1))
add(title_line("to Dust", 1280, T2Y, FS2))

# ------------------------------------------------------------------ tagline ribbon
TAG = "The entire history of the world’s empires — from rise to ruin"
RY, RH, RW = 868, 68, 1310
rx0, rx1 = 1280 - RW / 2, 1280 + RW / 2
# ribbon tails
add(poly([(rx0 + 30, RY - RH / 2 + 14), (rx0 - 70, RY - RH / 2 + 14), (rx0 - 40, RY + 14), (rx0 - 70, RY + RH / 2 + 14), (rx0 + 30, RY + RH / 2 + 14)], GREEN_D, 5))
add(poly([(rx1 - 30, RY - RH / 2 + 14), (rx1 + 70, RY - RH / 2 + 14), (rx1 + 40, RY + 14), (rx1 + 70, RY + RH / 2 + 14), (rx1 - 30, RY + RH / 2 + 14)], GREEN_D, 5))
add(rect(rx0, RY - RH / 2, RW, RH, GREEN, 6))
add(f'<line x1="{rx0+14}" y1="{RY-RH/2+9}" x2="{rx1-14}" y2="{RY-RH/2+9}" stroke="{GOLD}" stroke-width="3" opacity="0.9"/>')
add(f'<line x1="{rx0+14}" y1="{RY+RH/2-9}" x2="{rx1-14}" y2="{RY+RH/2-9}" stroke="{GOLD}" stroke-width="3" opacity="0.9"/>')
add(f'<text x="1280" y="{RY+15}" text-anchor="middle" class="s" font-size="41" fill="{PARCH}">{TAG}</text>')
# 'Dust' crumbling: specks drifting off the end of the word
sp = []
for i in range(34):
    x = 1648 + rnd.random() ** 1.3 * 240
    y = 792 - rnd.uniform(0, 75) - (x - 1648) * 0.18
    rr = max(2.5, 11 - (x - 1648) / 26) * rnd.uniform(0.5, 1)
    col = rnd.choice([GOLD, GOLD, GREEN, "#a08a68"])
    sp.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr:.1f}" fill="{col}" stroke="{INK}" stroke-width="2" opacity="{rnd.uniform(0.55, 1):.2f}"/>')
add("<g>" + "".join(sp) + "</g>")

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + "\n".join(P) + "</svg>\n")
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, "banner.svg"), "w").write(svg)

here = os.path.dirname(os.path.abspath(__file__))
html = ('<!doctype html><html><head><meta charset="utf-8">'
        '<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@700;900&family=Inter:wght@600;700&display=block" rel="stylesheet">'
        '<style>html,body{margin:0;padding:0;width:2560px;height:1440px;overflow:hidden;background:#f1e4c8}svg{display:block}</style>'
        '</head><body>' + svg + '</body></html>')
open(os.path.join(here, "banner.html"), "w").write(html)
print("ok", len(svg))
