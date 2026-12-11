import random, math, os
OUT = "/Users/avada/Project/youtube-work-project/kenh/lich-su-toan-tap/branding"
GOLD = "#E8B423"; GOLD_D = "#C4901A"; GREEN = "#0C7A52"; GREEN_D = "#095C3E"
INK = "#1a1410"; PARCH = "#f1e4c8"
SW = 16

def svg(body, bg):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="800" height="800" viewBox="0 0 800 800">
<rect width="800" height="800" fill="{bg}"/>
{body}
</svg>
'''

# ---------------- A: crumbling crown ----------------
def crown_shape(dx=0, dy=0):
    # body + points
    return (f"M{205+dx},{560+dy} L{175+dx},{315+dy} L{290+dx},{425+dy} L{400+dx},{250+dy} "
            f"L{510+dx},{425+dy} L{625+dx},{315+dy} L{595+dx},{560+dy} Z")

def concept_A():
    DX = -40
    def P(pts): return "M" + " L".join(f"{x+DX},{y}" for x, y in pts) + " Z"
    sil = P([(200,625),(200,545),(205,540),(172,315),(290,428),(400,250),(468,362),
             (446,398),(478,440),(450,482),(488,522),(458,562),(494,600),(472,625)])
    band_line = f"M{200+DX},545 L{470+DX},545"
    body = f'''<defs><clipPath id="sil"><path d="{sil}"/></clipPath></defs>
<g clip-path="url(#sil)">
  <path d="{sil}" fill="{GOLD}"/>
  <rect x="{150+DX}" y="545" width="400" height="90" fill="{GOLD_D}"/>
  <path d="M{150+DX},300 L{290+DX},440 L{400+DX},270 L{480+DX},390" fill="none" stroke="#F4CE5A" stroke-width="18" opacity="0"/>
</g>
<path d="{band_line}" stroke="{INK}" stroke-width="{SW}"/>
<path d="{sil}" fill="none" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>
<circle cx="{172+DX}" cy="298" r="30" fill="{GOLD}" stroke="{INK}" stroke-width="{SW}"/>
<circle cx="{400+DX}" cy="230" r="34" fill="{GOLD}" stroke="{INK}" stroke-width="{SW}"/>
<path d="M{400+DX},382 L{432+DX},445 L{400+DX},508 L{368+DX},445 Z" fill="{GREEN}" stroke="{INK}" stroke-width="12" stroke-linejoin="round"/>
<path d="M{392+DX},410 L{402+DX},430" stroke="{PARCH}" stroke-width="7" stroke-linecap="round"/>
<path d="M{265+DX},563 L{285+DX},585 L{265+DX},607 L{245+DX},585 Z" fill="{GREEN}" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>
<path d="M{365+DX},563 L{385+DX},585 L{365+DX},607 L{345+DX},585 Z" fill="{GREEN}" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>
'''
    frags = [
        # cx, cy, size, rot  -- drift up and to the right, shrinking
        (515, 560, 40, 12), (505, 470, 36, -18), (520, 385, 30, 28),
        (575, 505, 30, 40), (580, 420, 26, -30), (565, 330, 22, 15),
        (570, 600, 24, 60), (630, 460, 20, 5), (625, 370, 17, 45),
        (630, 540, 16, -25), (675, 410, 12, 30), (670, 310, 11, 0),
    ]
    for cx, cy, s, r in frags:
        cx += DX + 20
        pts = []
        angs = [0, 118, 236] if (int(s) % 2 == 0 and s < 36) else [0, 70, 175, 250]
        for k, a in enumerate(angs):
            rr = s * (0.78 + 0.32 * ((k * 37 + s) % 7) / 7)
            ang = math.radians(a + r)
            pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
        d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"
        sw = 12 if s >= 22 else (9 if s >= 15 else 0)
        stroke = f'stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"' if sw else ""
        body += f'<path d="{d}" fill="{GOLD}" {stroke}/>\n'
    # the broken-off right tip ball, tumbling away
    body += f'<circle cx="{600+DX}" cy="255" r="24" fill="{GOLD}" stroke="{INK}" stroke-width="12"/>\n'
    dots = [(700, 270, 7), (720, 350, 6), (712, 470, 6), (690, 560, 5), (735, 410, 4), (655, 250, 5), (660, 630, 5), (740, 300, 4)]
    for x, y, r in dots:
        body += f'<circle cx="{x+DX}" cy="{y}" r="{r}" fill="{GOLD}"/>\n'
    return svg(body, GREEN)

open(os.path.join(OUT, "avatar-A.svg"), "w").write(concept_A())

def small_crown(cx, base_y, w, h, sw, gem=True):
    """flat crown: base at base_y, total width w, height h (points up)."""
    l, r = cx - w/2, cx + w/2
    band_h = h * 0.26
    top = base_y - h
    bt = base_y - band_h
    body = (f"M{l+w*0.04},{bt} L{l},{top+h*0.18} L{l+w*0.27},{top+h*0.46} L{cx},{top} "
            f"L{r-w*0.27},{top+h*0.46} L{r},{top+h*0.18} L{r-w*0.04},{bt} Z")
    br = w*0.075
    s = f'<path d="{body}" fill="{GOLD}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>\n'
    s += f'<rect x="{l+w*0.02}" y="{bt}" width="{w*0.96}" height="{band_h}" rx="{sw*0.4}" fill="{GOLD}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>\n'
    for x, y, rr in [(l, top+h*0.18-br*0.6, br), (cx, top-br*0.7, br*1.15), (r, top+h*0.18-br*0.6, br)]:
        s += f'<circle cx="{x}" cy="{y}" r="{rr}" fill="{GOLD}" stroke="{INK}" stroke-width="{sw}"/>\n'
    if gem:
        gy = bt + band_h/2; gw = band_h*0.36
        for gx in (cx - w*0.25, cx, cx + w*0.25):
            s += f'<path d="M{gx},{gy-gw} L{gx+gw*0.8},{gy} L{gx},{gy+gw} L{gx-gw*0.8},{gy} Z" fill="{GREEN}" stroke="{INK}" stroke-width="{sw*0.6}" stroke-linejoin="round"/>\n'
    return s

# ---------------- B: crest ----------------
def concept_B():
    cx, cy, R = 400, 470, 210
    body = f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{GREEN}" stroke="{INK}" stroke-width="{SW}"/>\n'
    body += f'<circle cx="{cx}" cy="{cy}" r="{R-34}" fill="none" stroke="{GOLD}" stroke-width="12"/>\n'
    # subtle hourglass behind monogram (darker green)
    hw, hh, nk = 78, 128, 12
    hg = (f"M{cx-hw},{cy-hh} L{cx+hw},{cy-hh} C{cx+hw},{cy-50} {cx+nk+6},{cy-24} {cx+nk},{cy} "
          f"C{cx+nk+6},{cy+24} {cx+hw},{cy+50} {cx+hw},{cy+hh} L{cx-hw},{cy+hh} "
          f"C{cx-hw},{cy+50} {cx-nk-6},{cy+24} {cx-nk},{cy} C{cx-nk-6},{cy-24} {cx-hw},{cy-50} {cx-hw},{cy-hh} Z")
    body += f'<path d="{hg}" fill="{GREEN_D}"/>\n'
    body += f'<rect x="{cx-100}" y="{cy-hh-18}" width="200" height="20" rx="8" fill="{GREEN_D}"/>\n'
    body += f'<rect x="{cx-100}" y="{cy+hh-2}" width="200" height="20" rx="8" fill="{GREEN_D}"/>\n'
    # monogram
    body += (f'<text x="{cx}" y="{cy+46}" text-anchor="middle" font-family="Georgia, \'Times New Roman\', serif" '
             f'font-weight="bold" font-size="132" letter-spacing="-3" fill="{GOLD}" stroke="{INK}" stroke-width="13" '
             f'paint-order="stroke" stroke-linejoin="round">FCD</text>\n')
    body += small_crown(cx, cy - R + 34, 270, 165, SW)
    return svg(body, PARCH)

# ---------------- C: hourglass ----------------
def concept_C():
    cx = 400
    T, B, W, N = 185, 615, 135, 16
    glass = (f"M{cx-W},{T} L{cx+W},{T} C{cx+W+4},{T+125} {cx+34},{372} {cx+N},{400} "
             f"C{cx+34},{428} {cx+W+4},{B-125} {cx+W},{B} L{cx-W},{B} "
             f"C{cx-W-4},{B-125} {cx-34},{428} {cx-N},{400} C{cx-34},{372} {cx-W-4},{T+125} {cx-W},{T} Z")
    body = f'<defs><clipPath id="g"><path d="{glass}"/></clipPath></defs>\n'
    for x in (cx-172, cx+172):
        body += f'<rect x="{x-15}" y="{T-12}" width="30" height="{B-T+24}" rx="8" fill="{GOLD}" stroke="{INK}" stroke-width="{SW}"/>\n'
    body += f'<path d="{glass}" fill="{PARCH}"/>\n'
    body += '<g clip-path="url(#g)">\n'
    # top sand (draining, crater in middle)
    body += f'<path d="M{cx-200},330 C{cx-90},326 {cx-40},334 {cx},340 C{cx+40},334 {cx+90},326 {cx+200},330 L{cx+200},420 L{cx-200},420 Z" fill="{GOLD}" stroke="{INK}" stroke-width="11" stroke-linejoin="round"/>\n'
    # stream
    body += f'<rect x="{cx-5}" y="396" width="10" height="{B-122-396+6}" fill="{GOLD}"/>\n'
    # bottom pile
    body += f'<path d="M{cx-200},{B+20} L{cx-200},{B-28} C{cx-100},{B-34} {cx-50},{B-112} {cx},{B-122} C{cx+50},{B-112} {cx+100},{B-34} {cx+200},{B-28} L{cx+200},{B+20} Z" fill="{GOLD}" stroke="{INK}" stroke-width="11" stroke-linejoin="round"/>\n'
    body += '</g>\n'
    body += f'<path d="{glass}" fill="none" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>\n'
    body += f'<path d="M{cx-100},{T+28} C{cx-100},{T+70} {cx-88},{T+100} {cx-70},{T+120}" fill="none" stroke="#fffaf0" stroke-width="10" stroke-linecap="round"/>\n'
    body += f'<path d="M{cx+100},{B-28} C{cx+100},{B-50} {cx+96},{B-62} {cx+90},{B-74}" fill="none" stroke="#fffaf0" stroke-width="8" stroke-linecap="round" opacity="0"/>\n'
    body += small_crown(cx, 344, 126, 94, 10)
    for y in (T-50, B+8):
        body += f'<rect x="{cx-205}" y="{y}" width="410" height="42" rx="12" fill="{GOLD}" stroke="{INK}" stroke-width="{SW}"/>\n'
    return svg(body, GREEN)

open(os.path.join(OUT, "avatar-B.svg"), "w").write(concept_B())
open(os.path.join(OUT, "avatar-C.svg"), "w").write(concept_C())
