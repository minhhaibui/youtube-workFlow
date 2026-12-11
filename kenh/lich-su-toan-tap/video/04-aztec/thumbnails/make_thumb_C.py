"""Thumbnail C cho video 4 (Aztec), kiểu NHÂN VẬT CẬN MẶT (chốt 26/10/2026, mẫu "DON'T GO IN!").
100% vẽ bằng code (SVG -> Chrome headless). Không ảnh AI.

Bố cục: trái = chiến binh Mexica cận mặt, hoảng hốt, ngoái nhìn sang phải, tay cầm macuahuitl;
phải = Cortés (34 tuổi, râu mỏng, đầu trần, giáp ngực thép) cười khẩy + đám đông chiến binh bản địa đồng minh
(khiên tròn viền lông, giáp bông) + tàu Tây Ban Nha buồm chữ thập đỏ ở xa; mũi tên đỏ từ đám đông chỉ về chiến binh Aztec.
Chữ: "THEY TURNED / ON US!".
Đồng minh vẽ chung chung (không ký hiệu riêng Tlaxcala) vì cả các thành bang từng nộp cống cũng trở mặt (Texcoco, Chalco...).

Chạy: app/.venv/bin/python make_thumb_C.py -> scene-C.html, thumb-C.jpg, thumb-C-320.jpg
"""
import math
import random
import subprocess
from pathlib import Path

HERE = Path(__file__).parent
W, H = 1920, 1080
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
INK = "#1d1218"
O = f'stroke="{INK}" stroke-linejoin="round" stroke-linecap="round"'


def feather(x, y, ang, length, width, fill, vein="#0d3b2a"):
    return (f'<g transform="translate({x},{y}) rotate({ang})">'
            f'<path d="M0,0 C{width},-{length*.3} {width*.8},-{length*.8} 0,-{length} C-{width*.8},-{length*.8} -{width},-{length*.3} 0,0Z" fill="{fill}" {O} stroke-width="5"/>'
            f'<path d="M0,-6 L0,-{length*.92}" stroke="{vein}" stroke-width="3" opacity=".55"/></g>')


# ------------------------------------------------------------------ chiến binh Mexica (cận mặt)
def aztec():
    skin, skin_d, skin_l = "#b8683c", "#8e4a28", "#d18656"
    cx, cy = 430, 650
    g = []
    # lông vũ (sau đầu): quạt lông quetzal xanh + vài lông đỏ
    for i, a in enumerate(range(-62, 63, 14)):
        g.append(feather(cx + a * 1.2, cy - 170, a * .9, 330 + (40 if abs(a) < 30 else 0), 46, "#1f9a63" if i % 2 == 0 else "#2bb877"))
    for a in (-48, -20, 8, 36):
        g.append(feather(cx + a * 1.1, cy - 180, a * .8, 230, 34, "#d7362b", "#6a1410"))
    # thân: giáp bông ichcahuipilli (kem, ô trần)
    g.append(f'<path d="M80,1100 C90,930 200,860 330,850 L540,850 C680,860 800,940 820,1100Z" fill="#efe3c6" {O} stroke-width="7"/>')
    for k in range(9):
        x = 130 + k * 80
        g.append(f'<path d="M{x},880 L{x-30},1090" stroke="#b9a57e" stroke-width="4"/>')
    for k in range(4):
        y = 920 + k * 50
        g.append(f'<path d="M100,{y} L800,{y}" stroke="#b9a57e" stroke-width="4"/>')
    g.append(f'<path d="M80,1100 C90,930 200,860 330,850 L540,850 C680,860 800,940 820,1100Z" fill="none" {O} stroke-width="7"/>')
    # cổ
    g.append(f'<path d="M355,800 L355,880 C390,905 470,905 505,880 L505,800Z" fill="{skin_d}" {O} stroke-width="6"/>')
    # tai + khuyên tai ngọc
    for sx in (-1, 1):
        g.append(f'<ellipse cx="{cx + sx*205}" cy="{cy+10}" rx="38" ry="56" fill="{skin_d if sx<0 else skin}" {O} stroke-width="6"/>')
        g.append(f'<circle cx="{cx + sx*212}" cy="{cy+38}" r="30" fill="#2bb38a" {O} stroke-width="6"/><circle cx="{cx + sx*212}" cy="{cy+38}" r="11" fill="#0f5a45"/>')
    # đầu
    head = f'M{cx-200},{cy-60} C{cx-205},{cy-230} {cx+205},{cy-230} {cx+200},{cy-60} C{cx+200},{cy+120} {cx+150},{cy+215} {cx},{cy+225} C{cx-150},{cy+215} {cx-200},{cy+120} {cx-200},{cy-60}Z'
    g.append(f'<clipPath id="headClip"><path d="{head}"/></clipPath>')
    g.append(f'<path d="{head}" fill="{skin}"/>')
    g.append(f'<g clip-path="url(#headClip)"><path d="M{cx-220},{cy-260} L{cx-90},{cy-260} C{cx-150},{cy-60} {cx-140},{cy+120} {cx-60},{cy+260} L{cx-220},{cy+260}Z" fill="{skin_d}" opacity=".55"/>'
             f'<rect x="{cx-220}" y="{cy-200}" width="440" height="170" fill="url(#pale)"/></g>')
    g.append(f'<path d="{head}" fill="none" {O} stroke-width="8"/>')
    # tóc đen cắt ngang trán + băng đầu đỏ trắng
    g.append(f'<path d="M{cx-208},{cy-40} C{cx-215},{cy-235} {cx+215},{cy-235} {cx+208},{cy-60} L{cx+180},{cy-140} L{cx+130},{cy-128} L{cx+80},{cy-146} L{cx+20},{cy-130} L{cx-40},{cy-146} L{cx-100},{cy-130} L{cx-160},{cy-144}Z" fill="#17121a" {O} stroke-width="6"/>')
    band_y = cy - 196
    g.append(f'<path d="M{cx-195},{band_y+18} C{cx-90},{band_y-28} {cx+90},{band_y-28} {cx+195},{band_y+18} L{cx+190},{band_y+52} C{cx+90},{band_y+8} {cx-90},{band_y+8} {cx-190},{band_y+52}Z" fill="#d7362b" {O} stroke-width="6"/>')
    for k in range(-4, 5):
        x = cx + k * 40
        g.append(f'<rect x="{x-9}" y="{band_y - 6 + abs(k)*3.2}" width="18" height="22" fill="#f4ead2" {O} stroke-width="3"/>')
    # vạch tái mặt dưới chân tóc
    for k in range(-5, 6):
        g.append(f'<path d="M{cx+k*26},{cy-140} L{cx+k*26},{cy-96 - abs(k)*4}" stroke="#4a3a8a" stroke-width="6" stroke-linecap="round" opacity=".55"/>')
    # mắt trợn rất to, con ngươi tí xíu liếc sang phải (nhìn về đám đông) + nét run
    for ex in (cx - 94, cx + 100):
        g.append(f'<ellipse cx="{ex}" cy="{cy}" rx="62" ry="76" fill="#fffaf0" {O} stroke-width="7"/>')
        g.append(f'<circle cx="{ex+30}" cy="{cy+4}" r="11" fill="{INK}"/>')
        g.append(f'<path d="M{ex-40},{cy+92} C{ex-14},{cy+102} {ex+14},{cy+102} {ex+40},{cy+92}" stroke="{skin_d}" stroke-width="6" fill="none" stroke-linecap="round"/>')
    # lông mày "lo sợ": đầu trong nhướng vọt lên, đuôi ngoài trễ xuống
    g.append(f'<path d="M{cx-168},{cy-58} C{cx-120},{cy-66} {cx-70},{cy-86} {cx-34},{cy-134}" stroke="{INK}" stroke-width="22" fill="none" stroke-linecap="round"/>')
    g.append(f'<path d="M{cx+34},{cy-134} C{cx+72},{cy-86} {cx+122},{cy-66} {cx+172},{cy-56}" stroke="{INK}" stroke-width="22" fill="none" stroke-linecap="round"/>')
    g.append(f'<path d="M{cx-10},{cy-112} L{cx-6},{cy-78} M{cx+12},{cy-112} L{cx+8},{cy-78}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>')
    for sx in (-1, 1):
        x0 = cx + sx * 172
        g.append(f'<path d="M{x0},{cy-30} q{sx*14},10 0,20 q{-sx*14},10 0,20 M{x0+sx*16},{cy-18} q{sx*14},10 0,20 q{-sx*14},10 0,20" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    # mũi
    g.append(f'<path d="M{cx+8},{cy+40} C{cx+30},{cy+76} {cx+28},{cy+92} {cx-6},{cy+96}" stroke="{skin_d}" stroke-width="8" fill="none" stroke-linecap="round"/>')
    # miệng hét: rộng, khoé kéo trễ, môi trên run răng cưa, có cả răng trên lẫn dưới
    mouth = (f'M{cx-82},{cy+176} C{cx-70},{cy+128} {cx-40},{cy+118} {cx+6},{cy+120} C{cx+50},{cy+118} {cx+80},{cy+126} {cx+92},{cy+178} '
             f'C{cx+80},{cy+226} {cx+40},{cy+240} {cx+6},{cy+240} C{cx-30},{cy+240} {cx-72},{cy+226} {cx-82},{cy+176}Z')
    g.append(f'<clipPath id="mClip"><path d="{mouth}"/></clipPath><path d="{mouth}" fill="#4a0e14"/>')
    g.append(f'<g clip-path="url(#mClip)"><rect x="{cx-100}" y="{cy+110}" width="200" height="38" fill="#fff"/>'
             f'<rect x="{cx-100}" y="{cy+222}" width="200" height="30" fill="#fff"/>'
             f'<ellipse cx="{cx+6}" cy="{cy+222}" rx="44" ry="22" fill="#e5707a"/></g>')
    g.append(f'<path d="{mouth}" fill="none" {O} stroke-width="7"/>')
    # vạch sốc quanh đầu
    for x1, y1, x2, y2 in ((cx+250, cy-170, cx+300, cy-210), (cx+268, cy-110, cx+326, cy-120), (cx-250, cy-170, cx-296, cy-214), (cx-262, cy-100, cx-320, cy-108)):
        g.append(f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>')
    # giọt mồ hôi
    for sx, sy, s in ((cx + 178, cy - 128, 1.3), (cx + 226, cy - 30, 1.0), (cx - 232, cy - 110, 1.0), (cx - 150, cy + 150, .8)):
        g.append(f'<path d="M{sx},{sy} c{-16*s},{26*s} {-22*s},{44*s} 0,{52*s} c{22*s},{-8*s} {16*s},{-26*s} 0,{-52*s}Z" fill="#8fd6ff" {O} stroke-width="5"/>')
    # tay cầm macuahuitl (bên phải nhân vật)
    mx = 735
    g.append(f'<g transform="rotate(14 {mx} 820)">'
             f'<rect x="{mx-26}" y="380" width="52" height="470" rx="14" fill="#8a5a34" {O} stroke-width="6"/>'
             + "".join(f'<path d="M{mx-26},{y} l-26,16 l26,16Z" fill="#26222e" {O} stroke-width="4"/><path d="M{mx+26},{y} l26,16 l-26,16Z" fill="#26222e" {O} stroke-width="4"/>' for y in range(400, 700, 38))
             + f'<ellipse cx="{mx}" cy="790" rx="58" ry="52" fill="{skin}" {O} stroke-width="6"/>'
             f'<path d="M{mx-40},768 L{mx+40},768 M{mx-44},792 L{mx+42},792 M{mx-38},814 L{mx+36},814" stroke="{skin_d}" stroke-width="5"/></g>')
    g.append(f'<path d="M690,1090 C690,960 700,880 720,840 L790,860 C790,920 800,1000 810,1090Z" fill="#efe3c6" {O} stroke-width="6"/>')
    return "".join(g)


# ------------------------------------------------------------------ chiến binh đồng minh (nhỏ, nhiều)
SHIELDS = [("#e9d9a8", "#c7362e"), ("#2a6fb0", "#f4ead2"), ("#d7362b", "#f4ead2"), ("#e0a52c", "#1d1218"), ("#f4ead2", "#2a6fb0")]


def ally(x, y, s, rnd, flip=False):
    skin = rnd.choice(["#a85f36", "#b8683c", "#9a5530"])
    shield_bg, shield_fg = rnd.choice(SHIELDS)
    sw = 6 / s if s > 0 else 6
    tr = f'translate({x},{y}) scale({-s if flip else s},{s})'
    p = [f'<g transform="{tr}">']
    # giáo giơ cao
    p.append(f'<path d="M58,40 L80,-250" stroke="#6b4426" stroke-width="10" {O}/><path d="M80,-250 l-12,-8 l16,-46 l12,50Z" fill="#26222e" {O} stroke-width="4"/>')
    # thân giáp bông
    p.append(f'<path d="M-70,200 C-70,90 -40,50 0,50 C40,50 70,90 70,200Z" fill="#efe3c6" {O} stroke-width="{sw}"/>')
    # đầu
    p.append(f'<circle cx="0" cy="0" r="52" fill="{skin}" {O} stroke-width="{sw}"/>')
    p.append(f'<path d="M-54,-4 C-58,-66 58,-66 54,-4 L40,-20 L14,-10 L-14,-22 L-40,-10Z" fill="#17121a" {O} stroke-width="{sw*.8}"/>')
    p.append(f'<path d="M-52,-30 C-20,-50 20,-50 52,-30 L50,-18 C20,-36 -20,-36 -50,-18Z" fill="#d7362b" {O} stroke-width="3"/>')
    for fx, fa in ((-14, -14), (12, 12)):
        p.append(feather(fx, -40, fa, 70, 14, rnd.choice(["#1f9a63", "#e0a52c", "#f4ead2"])))
    # mắt nghiêm, lông mày chau
    for ex in (-18, 18):
        p.append(f'<circle cx="{ex}" cy="2" r="6" fill="{INK}"/>')
    p.append(f'<path d="M-30,-14 L-8,-6 M30,-14 L8,-6" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>')
    p.append(f'<path d="M-12,26 L12,26" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')
    # khiên tròn viền lông
    p.append(f'<g transform="translate(-34,120)">')
    for k in range(7):
        p.append(f'<path d="M{-40+k*13},58 l-4,34 l10,0Z" fill="{rnd.choice(["#1f9a63", "#d7362b", "#f4ead2"])}" {O} stroke-width="3"/>')
    kind = rnd.randrange(3)
    p.append(f'<clipPath id="sc{id(p)}"><circle r="66"/></clipPath><circle r="66" fill="{shield_bg}"/>')
    if kind == 0:
        p.append(f'<rect x="0" y="-70" width="70" height="140" fill="{shield_fg}" clip-path="url(#sc{id(p)})"/>')
    elif kind == 1:
        p.append(f'<g clip-path="url(#sc{id(p)})">' + "".join(f'<rect x="-70" y="{y}" width="140" height="16" fill="{shield_fg}"/>' for y in (-44, -12, 20)) + '</g>')
    else:
        p.append("".join(f'<circle cx="{40*math.cos(a/6*math.pi):.1f}" cy="{40*math.sin(a/6*math.pi):.1f}" r="9" fill="{shield_fg}"/>' for a in range(12)))
    p.append(f'<circle r="66" fill="none" {O} stroke-width="{sw}"/></g>')
    p.append('</g>')
    return "".join(p)


# ------------------------------------------------------------------ Cortés
def cortes():
    skin, skin_d = "#f0c8a0", "#d6a47c"
    x, y = 1270, 560
    p = [f'<g transform="translate({x},{y})">']
    # thân: áo chẽn tối + giáp ngực thép
    p.append(f'<path d="M-170,560 C-175,330 -130,180 0,170 C130,180 175,330 170,560Z" fill="#2b2f45" {O} stroke-width="7"/>')
    p.append(f'<path d="M-120,520 C-130,320 -90,210 0,205 C90,210 130,320 120,520Z" fill="url(#steel)" {O} stroke-width="7"/>')
    p.append(f'<path d="M0,215 L0,500" stroke="#5e6878" stroke-width="5"/>')
    p.append(f'<path d="M-112,470 C-40,500 40,500 112,470" stroke="{INK}" stroke-width="6" fill="none"/>')
    # cổ áo trắng
    p.append(f'<path d="M-62,178 C-30,210 30,210 62,178 L48,160 L-48,160Z" fill="#f4ead2" {O} stroke-width="5"/>')
    # tay đưa ra (mở bàn tay, hất về phía chiến binh Aztec)
    p.append(f'<path d="M-140,270 C-180,320 -210,350 -238,346 L-246,304 C-220,300 -200,260 -170,215Z" fill="#2b2f45" {O} stroke-width="7"/>')
    p.append(f'<g transform="translate(-256,326) rotate(-12)"><ellipse rx="40" ry="30" fill="{skin}" {O} stroke-width="6"/>'
             f'<path d="M-36,-10 l-38,-8 M-38,4 l-40,0 M-34,16 l-34,8" stroke="{INK}" stroke-width="20" stroke-linecap="round"/>'
             f'<path d="M-36,-10 l-38,-8 M-38,4 l-40,0 M-34,16 l-34,8" stroke="{skin}" stroke-width="10" stroke-linecap="round"/></g>')
    # cổ + đầu
    p.append(f'<path d="M-40,110 L-40,175 L40,175 L40,110Z" fill="{skin_d}" {O} stroke-width="6"/>')
    p.append(f'<ellipse cx="0" cy="0" rx="112" ry="138" fill="{skin}" {O} stroke-width="7"/>')
    p.append(f'<ellipse cx="-112" cy="10" rx="20" ry="32" fill="{skin_d}" {O} stroke-width="5"/>')
    # tóc
    p.append(f'<path d="M-122,4 C-150,-210 150,-210 120,-6 C104,-66 50,-78 -6,-72 C-60,-68 -100,-46 -122,4Z" fill="#2a1a14" {O} stroke-width="6"/>')
    p.append(f'<path d="M-118,0 L-104,0 L-96,64 L-112,52Z M118,0 L104,0 L96,64 L112,52Z" fill="#2a1a14" {O} stroke-width="4"/>')
    p.append(f'<path d="M-60,-120 C-30,-100 10,-96 40,-104 M-20,-136 C10,-118 50,-112 80,-90" stroke="#5a3a2c" stroke-width="6" fill="none" stroke-linecap="round"/>')
    # râu mỏng + ria
    p.append(f'<path d="M-90,50 C-80,112 -36,146 0,146 C36,146 80,112 90,50 C72,100 46,120 0,122 C-46,120 -72,100 -90,50Z" fill="#2a1a14" {O} stroke-width="5"/>')
    p.append(f'<path d="M-50,62 C-20,48 20,48 54,58 C30,68 -20,70 -50,62Z" fill="#2a1a14"/>')
    # cười nham hiểm: miệng nhếch lệch, lộ răng
    p.append(f'<path d="M-40,78 C-10,96 30,92 66,58 C60,92 30,112 0,112 C-24,112 -40,98 -40,78Z" fill="#fff" {O} stroke-width="6"/>')
    p.append(f'<path d="M-36,86 C-6,100 30,94 60,70" stroke="{INK}" stroke-width="4" fill="none"/>')
    p.append(f'<path d="M66,58 L78,46" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>')
    # mắt híp liếc sang trái (về phía chiến binh Aztec), 1 mày nhướng cao, 1 mày hạ xuống
    for ex, br in ((-44, "M-84,-30 C-60,-22 -30,-16 -10,-22"), (44, "M10,-44 C34,-74 66,-74 88,-52")):
        p.append(f'<path d="M{ex-24},-6 C{ex-10},-20 {ex+10},-20 {ex+24},-6 C{ex+10},4 {ex-10},4 {ex-24},-6Z" fill="#fffaf0" {O} stroke-width="5"/>')
        p.append(f'<circle cx="{ex-12}" cy="-6" r="7" fill="{INK}"/>')
        p.append(f'<path d="M{ex-26},-10 C{ex-10},-20 {ex+10},-20 {ex+26},-10" stroke="{INK}" stroke-width="8" fill="none" stroke-linecap="round"/>')
        p.append(f'<path d="{br}" stroke="{INK}" stroke-width="12" fill="none" stroke-linecap="round"/>')
    p.append(f'<path d="M4,6 C14,30 16,40 -6,44" stroke="{skin_d}" stroke-width="6" fill="none" stroke-linecap="round"/>')
    p.append('</g>')
    return "".join(p)


def ship(x, y, s):
    return (f'<g transform="translate({x},{y}) scale({s})" {O} stroke-width="{5/s:.1f}">'
            f'<path d="M-150,0 L150,0 L120,50 L-120,50Z" fill="#6b4426"/>'
            f'<path d="M0,0 L0,-230 M-80,0 L-80,-150" stroke="{INK}" stroke-width="{6/s:.1f}"/>'
            f'<path d="M-60,-210 L60,-210 L70,-60 L-70,-60Z" fill="#f4ead2"/>'
            f'<path d="M0,-190 L0,-80 M-36,-140 L36,-140" stroke="#c7362e" stroke-width="{16/s:.1f}"/>'
            f'<path d="M-120,-140 L-40,-140 L-34,-40 L-126,-40Z" fill="#f4ead2"/></g>')


def scene():
    rnd = random.Random(7)
    clouds = "".join(f'<g fill="#ffffff" {O} stroke-width="5"><ellipse cx="{cx}" cy="{cy}" rx="{r*1.6}" ry="{r*.7}"/>'
                     f'<circle cx="{cx-r*.5}" cy="{cy-r*.35}" r="{r*.55}"/><circle cx="{cx+r*.35}" cy="{cy-r*.45}" r="{r*.7}"/>'
                     f'<ellipse cx="{cx}" cy="{cy+4}" rx="{r*1.55}" ry="{r*.6}" stroke="none"/></g>'
                     for cx, cy, r in ((1000, 420, 60), (1720, 400, 70)))
    # đám đông: 3 hàng, xa -> gần
    crowd = []
    for row, (yy, s, n, x0, x1) in enumerate(((560, .55, 11, 1020, 1900), (650, .72, 8, 980, 1900), (760, .92, 6, 960, 1920))):
        for i in range(n):
            x = x0 + (x1 - x0) * (i + rnd.uniform(-.2, .2)) / max(n - 1, 1)
            if (row == 2 and 1080 < x < 1460) or (row >= 1 and x < 1010):
                continue  # chừa chỗ cho Cortés
            crowd.append(ally(x, yy + rnd.uniform(-12, 12), s, rnd, flip=rnd.random() < .3))
    defs = f'''
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3f9fe0"/><stop offset=".7" stop-color="#9fdcff"/><stop offset="1" stop-color="#d8f2ff"/></linearGradient>
<linearGradient id="steel" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7d8794"/><stop offset=".45" stop-color="#e4ebf2"/><stop offset="1" stop-color="#8d97a4"/></linearGradient>
<radialGradient id="pop" cx=".24" cy=".6" r=".45"><stop offset="0" stop-color="#fff6c8" stop-opacity=".9"/><stop offset="1" stop-color="#fff6c8" stop-opacity="0"/></radialGradient>
<linearGradient id="pale" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6a5ab8" stop-opacity=".55"/><stop offset="1" stop-color="#6a5ab8" stop-opacity="0"/></linearGradient>
<filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="6" dy="10" stdDeviation="8" flood-color="#000" flood-opacity=".45"/></filter>'''
    body = f'''
<rect width="{W}" height="{H}" fill="url(#sky)"/>
{clouds}
<path d="M880,560 L1080,420 L1250,560Z M1180,560 L1400,380 L1640,560Z" fill="#7aa0c4" {O} stroke-width="5"/>
<path d="M1035,452 L1080,420 L1125,452 L1100,460 L1080,448 L1060,460Z M1350,420 L1400,380 L1450,420 L1420,430 L1400,416 L1378,430Z" fill="#fff"/>
<rect y="540" width="{W}" height="70" fill="#4a9cc4" {O} stroke-width="5"/>
{ship(1560, 560, .55)}{ship(1840, 556, .4)}
<rect y="598" width="{W}" height="{H-598}" fill="#c9b07a" {O} stroke-width="5"/>
<rect y="598" width="{W}" height="{H-598}" fill="url(#pop)"/>
{"".join(crowd)}
{cortes()}

<rect width="{W}" height="{H}" fill="url(#pop)"/>
<g filter="url(#sh)">
  <path d="M1040,700 C980,670 920,668 870,690" stroke="#e8261c" stroke-width="22" fill="none" stroke-dasharray="44 26" stroke-linecap="round"/>
  <path d="M880,652 L800,712 L898,730Z" fill="#e8261c" {O} stroke-width="6"/>
</g>
<g filter="url(#sh)">{aztec()}</g>
<g font-family="Arial Black" font-weight="900" text-anchor="middle" paint-order="stroke" stroke="{INK}" stroke-linejoin="round" filter="url(#sh)">
  <text x="1310" y="178" font-size="134" fill="#ffffff" stroke-width="28" transform="rotate(-3 1310 178)">THEY TURNED</text>
  <text x="1290" y="372" font-size="200" fill="#ffd21f" stroke-width="34" transform="rotate(-3 1290 372)">ON US<tspan fill="#e8261c">!</tspan></text>
</g>'''
    return f'''<!doctype html><html><head><meta charset="utf-8"><title>Aztec thumbnail C</title>
<style>html,body{{margin:0;background:#3f9fe0}}svg{{display:block}}</style></head><body>
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{defs}</defs>{body}</svg></body></html>'''


def shoot(html: Path, png: Path):
    subprocess.run([CHROME, "--headless=new", "--hide-scrollbars", "--force-device-scale-factor=1", f"--window-size={W},{H}",
                    "--virtual-time-budget=3000", f"--screenshot={png}", html.as_uri()], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


if __name__ == "__main__":
    from PIL import Image
    html, png = HERE / "scene-C.html", HERE / "scene-C.png"
    html.write_text(scene(), encoding="utf-8")
    shoot(html, png)
    im = Image.open(png).convert("RGB")
    im.save(HERE / "thumb-C.jpg", quality=92)
    im.resize((320, 180), Image.LANCZOS).save(HERE / "thumb-C-320.jpg", quality=92)
