"""Thumbnail A + B cho video 4 (Aztec) — 100% vẽ bằng code (SVG -> Chrome headless -> PIL ghép chữ). Không ảnh AI, không ảnh ngoài.

A (kiểu thumb-C video 3, user đã chọn): Tenochtitlan trên hồ Texcoco lúc hoàng hôn, mùa vây thành 1521 —
   Templo Mayor đền đôi, khói bốc từ thành, thuyền brigantine Tây Ban Nha + xuồng độc mộc Mexica trên hồ; chữ "WHY DID IT / FALL?".
B (kiểu thumb-G video 2): Templo Mayor đền đôi làm biểu tượng lớn ở giữa + "AZTECS" serif kem + "1428" "1521" vàng.

Thời kỳ (1519–1521): Templo Mayor giai đoạn VII — kim tự tháp bậc 4 tầng dạng talud, mặt chính quay về TÂY, 2 cầu thang song song
có lan can (alfarda) đôi ở giữa; trên đỉnh 2 điện thờ: bên trái (bắc) Tlaloc sơn sọc lam–trắng, bên phải (nam) Huitzilopochtli
sơn đỏ–trắng; nhà trong thành tường trát vôi trắng, mái bằng; núi lửa Popocatépetl + Iztaccíhuatl phía đông nam.
Brigantine (13 chiếc, đóng ở Tlaxcala, hạ thủy 28/4/1521): thuyền nhỏ ~40 ft, buồm + mái chèo, mang pháo nhỏ.
Không máu me, không xác người, không đầu lâu.

Chạy: app/.venv/bin/python make_aztec_thumbs.py  -> scene-A.html/.png, scene-B.html/.png, thumb-A.jpg, thumb-A-320.jpg, thumb-B.jpg, thumb-B-320.jpg
"""
import math
import random
import subprocess
from pathlib import Path

HERE = Path(__file__).parent
W, H = 1920, 1080
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
SERIF = "/System/Library/Fonts/Supplemental/Bodoni 72.ttc"


def f1(v):
    return f"{v:.1f}"


def poly(pts, fill, extra=""):
    return f'<path d="M{" L".join(f"{f1(x)},{f1(y)}" for x, y in pts)}Z" fill="{fill}" {extra}/>'


def mix(c1, c2, t):
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(a[i] + (b[i] - a[i]) * t):02x}" for i in range(3))


# ------------------------------------------------------------------ Templo Mayor (đơn vị cục bộ: tâm đáy = (0,0), lên trên là y âm)
TIERS = [(0, -96, 400, 381), (-96, -186, 360, 342), (-186, -270, 322, 305), (-270, -350, 286, 270)]
SIDE = (70, -34)          # mặt bên phải lùi ra sau (phối cảnh nhẹ)


def temple(light="#f2d9ae", mid="#c9a87c", dark="#7c5a47", side="#6a4a44", outline="#2a1620", ow=3.0):
    """Trả về SVG group của kim tự tháp + 2 điện thờ. light/mid/dark: màu vữa mặt trước (sáng/giữa/tối)."""
    o = f'stroke="{outline}" stroke-width="{ow}" stroke-linejoin="round"'
    dx, dy = SIDE
    out = []
    # --- mặt bên (tối) + mặt đỉnh
    for (y0, y1, w0, w1) in TIERS:
        out.append(poly([(w0, y0), (w0 + dx, y0 + dy), (w1 + dx, y1 + dy), (w1, y1)], side, o))
    for (y0, y1, w0, w1) in TIERS:
        out.append(poly([(-w1, y1), (w1, y1), (w1 + dx, y1 + dy), (-w1 + dx, y1 + dy)], mix(mid, "#ffffff", .15), o))
    # --- mặt trước từng tầng (talud) + gờ bóng dưới mỗi bậc
    for k, (y0, y1, w0, w1) in enumerate(TIERS):
        out.append(f'<path d="M{-w0},{y0} L{w0},{y0} L{w1},{y1} L{-w1},{y1}Z" fill="url(#stucco)" {o}/>')
        out.append(f'<path d="M{-w1 + 4},{y1 + 7} L{w1 - 4},{y1 + 7}" stroke="{dark}" stroke-width="5" opacity=".45"/>')
        # đường mạch đá ngang mờ
        for j in range(1, 4):
            yy = y0 + (y1 - y0) * j / 4
            ww = w0 + (w1 - w0) * j / 4
            out.append(f'<path d="M{-ww + 6},{yy:.1f} L{ww - 6},{yy:.1f}" stroke="{dark}" stroke-width="1.6" opacity=".25"/>')
    # --- 2 cầu thang + lan can (alfarda)
    top = TIERS[-1][1]
    for sgn in (-1, 1):
        xa, xb = sgn * 30, sgn * 214
        lo, hi = min(xa, xb), max(xa, xb)
        out.append(f'<rect x="{lo}" y="{top}" width="{hi - lo}" height="{-top}" fill="url(#stair)"/>')
        n = 46
        for i in range(1, n):
            y = top * i / n
            out.append(f'<path d="M{lo + 2},{y:.1f} L{hi - 2},{y:.1f}" stroke="{dark}" stroke-width="2.2" opacity=".55"/>')
            out.append(f'<path d="M{lo + 2},{y + 2.4:.1f} L{hi - 2},{y + 2.4:.1f}" stroke="#fff4d8" stroke-width="1.2" opacity=".35"/>')
        out.append(f'<rect x="{lo}" y="{top}" width="{hi - lo}" height="{-top}" fill="none" {o}/>')
    # lan can: giữa đôi (-30..30) và 2 bên ngoài; gần đỉnh dốc gắt hơn (khối đứng)
    for x0, x1 in [(-30, 30), (-238, -214), (214, 238)]:
        out.append(f'<path d="M{x0},0 L{x1},0 L{x1},{top + 40} L{x0},{top + 40}Z" fill="{mid}" {o}/>')
        out.append(f'<rect x="{x0 - 3}" y="{top - 4}" width="{x1 - x0 + 6}" height="46" fill="{dark}" {o}/>')
    out.append(f'<path d="M0,0 L0,{top + 40}" stroke="{outline}" stroke-width="2" opacity=".7"/>')
    # --- 2 điện thờ trên đỉnh
    out.append(shrine(-132, top, "tlaloc", o, dark))
    out.append(shrine(132, top, "huitz", o, dark))
    return "".join(out)


def shrine(cx, base, kind, o, dark):
    w, bh, rh = 190, 112, 116
    x0, x1 = cx - w / 2, cx + w / 2
    yb, yr, yt = base, base - bh, base - bh - rh
    dx, dy = 34, -17
    s = []
    if kind == "tlaloc":
        body, roof_a, roof_b, side = "#efe6d4", "#2f6fb4", "#f4efe2", "#5b6f8c"
    else:
        body, roof_a, roof_b, side = "#b8352b", "#a72a22", "#f4e9d8", "#6e2a2a"
    # mặt bên
    s.append(poly([(x1, yb), (x1 + dx, yb + dy), (x1 + dx, yt + dy), (x1, yt)], side, o))
    s.append(poly([(x0, yt), (x1, yt), (x1 + dx, yt + dy), (x0 + dx, yt + dy)], mix(roof_b, "#ffffff", .2), o))
    # thân + cửa
    s.append(f'<rect x="{x0}" y="{yr}" width="{w}" height="{bh}" fill="{body}" {o}/>')
    s.append(f'<path d="M{cx - 34},{yb} L{cx - 34},{yr + 34} L{cx + 34},{yr + 34} L{cx + 34},{yb}Z" fill="#1a0c10" {o}/>')
    s.append(f'<rect x="{cx - 30}" y="{yb - 30}" width="60" height="28" fill="#ff8a2a" opacity=".45" filter="url(#b6)"/>')
    # mái cao trang trí
    s.append(f'<rect x="{x0 - 6}" y="{yt}" width="{w + 12}" height="{rh}" fill="{roof_b}" {o}/>')
    if kind == "tlaloc":       # sọc dọc lam–trắng
        n = 9
        for i in range(n):
            if i % 2 == 0:
                xx = x0 - 6 + (w + 12) * i / n
                s.append(f'<rect x="{xx:.1f}" y="{yt + 2}" width="{(w + 12) / n:.1f}" height="{rh - 4}" fill="{roof_a}"/>')
        s.append(f'<rect x="{x0 - 6}" y="{yt + rh - 22}" width="{w + 12}" height="22" fill="#1f4f86" {o}/>')
    else:                      # đỏ, 2 dải trắng mang hàng đĩa nhỏ (motif tròn đơn giản, không đầu lâu)
        s.append(f'<rect x="{x0 - 6}" y="{yt}" width="{w + 12}" height="{rh}" fill="{roof_a}" {o}/>')
        for yy in (yt + 16, yt + 62):
            s.append(f'<rect x="{x0 - 6}" y="{yy}" width="{w + 12}" height="26" fill="{roof_b}"/>')
            for i in range(8):
                xx = x0 + 6 + i * (w - 12) / 7
                s.append(f'<circle cx="{xx:.1f}" cy="{yy + 13}" r="6" fill="#8a2420"/>')
        s.append(f'<rect x="{x0 - 6}" y="{yt + rh - 18}" width="{w + 12}" height="18" fill="#6e1c18" {o}/>')
    s.append(f'<rect x="{x0 - 6}" y="{yt}" width="{w + 12}" height="{rh}" fill="none" {o}/>')
    # hàng merlon (almena) trên nóc
    for i in range(7):
        xx = x0 - 2 + i * (w + 4) / 6
        s.append(f'<path d="M{xx - 11:.1f},{yt} L{xx - 9:.1f},{yt - 20} Q{xx:.1f},{yt - 34} {xx + 9:.1f},{yt - 20} L{xx + 11:.1f},{yt}Z" fill="{roof_b}" {o}/>')
    return "".join(s)


def temple_defs(st=("#b98f6c", "#e8cfa4", "#ffe9bf"), sr=("#cfae86", "#f4dcae")):
    return f'''
<linearGradient id="stucco" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="{st[0]}"/><stop offset=".5" stop-color="{st[1]}"/><stop offset="1" stop-color="{st[2]}"/></linearGradient>
<linearGradient id="stair" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="{sr[0]}"/><stop offset="1" stop-color="{sr[1]}"/></linearGradient>
<linearGradient id="fireUp" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ff7a2a" stop-opacity=".55"/><stop offset=".45" stop-color="#ff7a2a" stop-opacity="0"/></linearGradient>
<filter id="b6" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>'''


# ------------------------------------------------------------------ nhà, cây, núi, thuyền
def houses(rnd, x0, x1, ybase, hmin, hmax, wmin, wmax, wall, shade, roof, door, ow=2.0, outline="#2a1620"):
    out, x = [], x0
    o = f'stroke="{outline}" stroke-width="{ow}" stroke-linejoin="round"'
    while x < x1:
        w = rnd.uniform(wmin, wmax)
        h = rnd.uniform(hmin, hmax)
        y = ybase + rnd.uniform(-6, 6)
        out.append(poly([(x + w, y), (x + w + w * .22, y - w * .1), (x + w + w * .22, y - h - w * .1), (x + w, y - h)], shade, o))
        out.append(poly([(x, y - h), (x + w, y - h), (x + w + w * .22, y - h - w * .1), (x + w * .22, y - h - w * .1)], roof, o))
        out.append(f'<rect x="{x:.1f}" y="{y - h:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{wall}" {o}/>')
        if w > 26:
            dw = w * .22
            out.append(f'<rect x="{x + w * .4:.1f}" y="{y - h * .55:.1f}" width="{dw:.1f}" height="{h * .55:.1f}" fill="{door}"/>')
        x += w * rnd.uniform(.85, 1.25)
    return "".join(out)


def trees(rnd, x0, x1, y, n, r0, r1, col, hi):
    s = []
    for _ in range(n):
        cx, r = rnd.uniform(x0, x1), rnd.uniform(r0, r1)
        cy = y + rnd.uniform(-8, 8)
        s.append(f'<ellipse cx="{cx:.0f}" cy="{cy - r:.0f}" rx="{r:.0f}" ry="{r * .9:.0f}" fill="{col}"/>'
                 f'<ellipse cx="{cx - r * .25:.0f}" cy="{cy - r * 1.25:.0f}" rx="{r * .55:.0f}" ry="{r * .45:.0f}" fill="{hi}" opacity=".7"/>')
    return "".join(s)


def brigantine(x, y, s, hull="#2a1714", sail="url(#sailG)", ow=3):
    """Thuyền brigantine nhìn ngang, mũi quay trái. (x,y)=giữa đường mớn nước, s=tỉ lệ (thân dài ~520*s)."""
    o = f'stroke="#140a10" stroke-width="{ow}" stroke-linejoin="round"'
    L = 260
    g = [f'<g transform="translate({x},{y}) scale({s})">']
    # mái chèo
    for i in range(9):
        xx = -170 + i * 40
        g.append(f'<path d="M{xx},-40 L{xx - 34},26" stroke="#3a2418" stroke-width="7" stroke-linecap="round"/>')
    # thân thuyền
    g.append(f'<path d="M{-L - 40},-78 Q{-L + 10},-6 {-L + 70},4 L{L - 40},4 Q{L},-10 {L + 18},-92 L{L - 10},-92 L{L - 30},-62 L{-L + 40},-62 Z" fill="{hull}" {o}/>')
    g.append(f'<path d="M{-L + 40},-48 L{L - 30},-48" stroke="#a8743e" stroke-width="6"/>')
    g.append(f'<path d="M{-L + 60},-30 L{L - 50},-30" stroke="#5a3422" stroke-width="3"/>')
    # pháo nhỏ ở mũi
    g.append(f'<rect x="{-L - 20}" y="-86" width="56" height="12" rx="5" fill="#1a1416" transform="rotate(-8 {-L} -80)"/>')
    # cột buồm + buồm vuông
    for mx, mh, sw in [(-70, 300, 210), (110, 250, 170)]:
        g.append(f'<path d="M{mx},-62 L{mx},{-62 - mh}" stroke="#2a1812" stroke-width="9"/>')
        top, bot = -62 - mh + 26, -62 - mh * .28
        g.append(f'<path d="M{mx - sw / 2},{top} Q{mx},{top - 10} {mx + sw / 2},{top} Q{mx + sw / 2 + 26},{(top + bot) / 2} {mx + sw / 2 + 4},{bot} '
                 f'Q{mx},{bot + 22} {mx - sw / 2 + 4},{bot} Q{mx - sw / 2 + 22},{(top + bot) / 2} {mx - sw / 2},{top}Z" fill="{sail}" {o}/>')
        g.append(f'<path d="M{mx - sw / 2 - 8},{top} L{mx + sw / 2 + 8},{top}" stroke="#2a1812" stroke-width="6"/>')
    # dây buồm
    g.append(f'<path d="M-70,-362 L{-L - 30},-80 M-70,-362 L110,-312 L{L + 10},-90" stroke="#2a1812" stroke-width="2" fill="none" opacity=".8"/>')
    g.append('</g>')
    return "".join(g)


def canoe(x, y, s, n=3, col="#1d0f12"):
    """Xuồng độc mộc (acalli) dài + chiến binh Mexica chèo (thân có vai, khiên tròn chimalli, dải lông vũ trên đầu)."""
    g = [f'<g transform="translate({x},{y}) scale({s})" fill="{col}">']
    L = 70 + 62 * n
    g.append(f'<path d="M{-L - 20},-26 Q{-L + 10},8 {-L + 50},12 L{L - 50},12 Q{L - 10},8 {L + 20},-26 Q{L - 30},-10 {L - 60},-8 L{-L + 60},-8 Q{-L + 30},-10 {-L - 20},-26Z"/>')
    for i in range(n):
        px = -L + 70 + i * 124 * (L - 70) / max(1, 62 * n)
        lean = 6
        g.append(f'<path d="M{px - 20},-8 Q{px - 26},-40 {px - 18 + lean},-62 Q{px - 2 + lean},-72 {px + 16 + lean},-62 Q{px + 24},-40 {px + 20},-8Z"/>')
        g.append(f'<ellipse cx="{px + lean}" cy="-82" rx="12" ry="14"/>')
        g.append(f'<path d="M{px - 10 + lean},-92 Q{px - 4 + lean},-104 {px + 8 + lean},-96 L{px + 10 + lean},-88Z"/>')
        g.append(f'<path d="M{px - 34 + lean},-52 L{px + 30},44" stroke="{col}" stroke-width="7" stroke-linecap="round"/>')
        g.append(f'<path d="M{px + 24},30 Q{px + 44},40 {px + 42},66 Q{px + 22},58 {px + 20},36Z"/>')
        g.append(f'<path d="M{px - 16 + lean},-60 Q{px + 6},-50 {px + 14},-48" stroke="{col}" stroke-width="10" stroke-linecap="round" fill="none"/>')
        if i % 2 == 0:
            g.append(f'<circle cx="{px - 26}" cy="-30" r="20"/>')
    g.append('</g>')
    return "".join(g)


def smoke(rnd, x, y, h, lean, w0, w1, col, op, n=24):
    """Cột khói: chuỗi elip lớn dần, lệch theo gió."""
    s = []
    for i in range(n):
        t = i / (n - 1)
        cx = x + lean * t * t + rnd.gauss(0, 12 * t + 4)
        cy = y - h * t
        r = w0 + (w1 - w0) * t
        s.append(f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{r * rnd.uniform(.8, 1.15):.0f}" ry="{r * rnd.uniform(.55, .8):.0f}" fill="{col}" opacity="{op * (1 - .45 * t):.2f}"/>')
    return "".join(s)


def volcanoes(hz, base_col, snow, haze_op=.0):
    # Iztaccíhuatl (trái, dài, nhiều đỉnh tuyết) + Popocatépetl (phải, nón đều, khói nhẹ)
    izta = [(820, hz), (900, hz - 70), (980, hz - 120), (1030, hz - 150), (1090, hz - 168), (1150, hz - 160), (1200, hz - 176),
            (1250, hz - 150), (1310, hz - 110), (1360, hz - 70), (1400, hz)]
    popo = [(1300, hz), (1440, hz - 140), (1560, hz - 250), (1600, hz - 262), (1640, hz - 250), (1760, hz - 140), (1900, hz - 40), (1960, hz)]
    s = [poly(izta, base_col), poly(popo, base_col)]
    s.append(poly([(1012, hz - 140), (1090, hz - 168), (1150, hz - 160), (1200, hz - 176), (1255, hz - 146), (1222, hz - 136), (1190, hz - 150),
                   (1150, hz - 140), (1100, hz - 150), (1050, hz - 132)], snow))
    s.append(poly([(1515, hz - 196), (1560, hz - 250), (1600, hz - 262), (1640, hz - 250), (1688, hz - 194), (1660, hz - 200), (1640, hz - 186),
                   (1615, hz - 206), (1590, hz - 188), (1565, hz - 204), (1540, hz - 186)], snow))
    return "".join(s)


def lit_filter(fid, blur=9, scale=15, rim=5, warm="#ff9a45", cool="#5c629e", rimc="#ffe6a8", ws=1.2, cs=.55, tint=None):
    """Khối nổi + viền sáng ngược (chép từ video 3): ánh cam từ phải-sau, ánh tím lam từ trái. tint: ma trận màu 4x5 nhuộm hoàng hôn."""
    src = "SourceGraphic"
    if tint:
        tint, src = f'<feColorMatrix in="SourceGraphic" values="{tint}" result="tn"/>', "tn"
    else:
        tint = ""
    return f'''<filter id="{fid}" x="-20%" y="-20%" width="140%" height="140%" color-interpolation-filters="sRGB">
<feGaussianBlur in="SourceAlpha" stdDeviation="{blur}" result="bl"/>
<feSpecularLighting in="bl" surfaceScale="{scale}" specularConstant="{ws}" specularExponent="22" lighting-color="{warm}" result="sp"><feDistantLight azimuth="-32" elevation="30"/></feSpecularLighting>
<feComposite in="sp" in2="SourceAlpha" operator="in" result="spw"/>
<feSpecularLighting in="bl" surfaceScale="{scale}" specularConstant="{cs}" specularExponent="16" lighting-color="{cool}" result="sc"><feDistantLight azimuth="218" elevation="38"/></feSpecularLighting>
<feComposite in="sc" in2="SourceAlpha" operator="in" result="scw"/>
<feOffset in="SourceAlpha" dx="{rim}" dy="{rim * .5:.1f}" result="o1"/><feComposite in="SourceAlpha" in2="o1" operator="out" result="e1"/>
<feFlood flood-color="{rimc}"/><feComposite in2="e1" operator="in"/><feGaussianBlur stdDeviation=".8" result="rim"/>
{tint}<feMerge><feMergeNode in="{src}"/><feMergeNode in="scw"/><feMergeNode in="spw"/><feMergeNode in="rim"/></feMerge>
</filter>'''


COMMON_DEFS = lit_filter("litT", blur=6, scale=8, rim=4, ws=.7, cs=.35) + lit_filter("litK", blur=4, scale=6, rim=3, ws=.9, cs=.2) + '''
<filter id="paper" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="3" seed="2"/>
 <feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="linear" slope="0" intercept=".28"/></feComponentTransfer></filter>
<filter id="b3"><feGaussianBlur stdDeviation="3"/></filter>
<filter id="b9" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="9"/></filter>
<filter id="b22" x="-50%" y="-150%" width="200%" height="400%"><feGaussianBlur stdDeviation="22"/></filter>
<filter id="b40" x="-50%" y="-150%" width="200%" height="400%"><feGaussianBlur stdDeviation="40"/></filter>
<filter id="smokeF" x="-30%" y="-30%" width="160%" height="160%"><feTurbulence type="fractalNoise" baseFrequency=".012" numOctaves="4" seed="3" result="t"/>
 <feDisplacementMap in="SourceGraphic" in2="t" scale="70" xChannelSelector="R" yChannelSelector="G"/><feGaussianBlur stdDeviation="7"/></filter>
<filter id="waterF" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".004 .09" numOctaves="3" seed="8"/>
 <feColorMatrix values="0 0 0 0 1  0 0 0 0 .86  0 0 0 0 .6  2.4 0 0 0 -1.25"/></filter>
<filter id="refl" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".002 .08" numOctaves="2" seed="5" result="t"/>
 <feDisplacementMap in="SourceGraphic" in2="t" scale="26" xChannelSelector="R" yChannelSelector="G"/><feGaussianBlur stdDeviation="2.5"/></filter>
<linearGradient id="sailG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe2b0"/><stop offset=".6" stop-color="#e7b27a"/><stop offset="1" stop-color="#a86a4a"/></linearGradient>
'''


def page(body, defs, title, bg="#1a1030"):
    return f'''<!doctype html><html><head><meta charset="utf-8"><title>{title}</title>
<style>html,body{{margin:0;background:{bg}}}svg{{display:block}}</style></head><body>
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{COMMON_DEFS}{defs}</defs>
{body}</svg></body></html>'''


# ------------------------------------------------------------------ cảnh A: vây thành 1521, hoàng hôn
HZ = 760          # mép bờ hồ / chân thành
WL = 860          # đường nước phía trước


def scene_a():
    rnd = random.Random(7)
    T_CX, T_BY, T_S = 470, 840, 1.0
    defs = temple_defs(("#6e4a62", "#b88a7c", "#f2c08a"), ("#7e5a6a", "#e8b88a")) + lit_filter(
        "duskT", blur=5, scale=7, rim=4, ws=.8, cs=.3, rimc="#ffd08a",
        tint=".86 0 0 0 .02  0 .72 0 0 0  0 0 .8 0 .03  0 0 0 1 0") + f'''
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#160d30"/><stop offset=".3" stop-color="#3d1a50"/>
 <stop offset=".55" stop-color="#8f2c4f"/><stop offset=".75" stop-color="#e2683a"/><stop offset=".9" stop-color="#ffb04a"/><stop offset="1" stop-color="#ffd987"/></linearGradient>
<radialGradient id="glow" gradientUnits="userSpaceOnUse" cx="1180" cy="{HZ - 60}" r="900"><stop offset="0" stop-color="#fff0b8" stop-opacity=".95"/>
 <stop offset=".25" stop-color="#ffb860" stop-opacity=".55"/><stop offset="1" stop-color="#ff7a3a" stop-opacity="0"/></radialGradient>
<linearGradient id="lake" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9925a"/><stop offset=".25" stop-color="#a24a4a"/>
 <stop offset=".6" stop-color="#4a2244"/><stop offset="1" stop-color="#150b20"/></linearGradient>
<radialGradient id="vig" cx=".46" cy=".52" r=".78"><stop offset=".55" stop-color="#0a0418" stop-opacity="0"/><stop offset="1" stop-color="#0a0418" stop-opacity=".75"/></radialGradient>
<filter id="cloudD" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".0016 .0062" numOctaves="5" seed="4"/>
 <feColorMatrix values="0 0 0 0 .13  0 0 0 0 .07  0 0 0 0 .24  2.6 0 0 0 -1.1"/></filter>
<filter id="cloudL" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".0016 .0062" numOctaves="5" seed="4"/>
 <feOffset dy="16"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 .52  0 0 0 0 .32  3.2 0 0 0 -1.5"/></filter>
<linearGradient id="cloudMask" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset=".45" stop-color="#fff" stop-opacity=".7"/><stop offset=".6" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="mCloud"><rect width="{W}" height="{H}" fill="url(#cloudMask)"/></mask>
<linearGradient id="waterMaskG" x1="0" y1="{WL}" x2="0" y2="{H}" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity=".2"/></linearGradient>
<mask id="mWater"><rect y="{WL}" width="{W}" height="{H - WL}" fill="url(#waterMaskG)"/></mask>
<linearGradient id="flameG" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#fff2b0"/><stop offset=".4" stop-color="#ffb040"/><stop offset="1" stop-color="#ff5a1a" stop-opacity=".2"/></linearGradient>
<clipPath id="cWater"><rect y="{WL}" width="{W}" height="{H - WL}"/></clipPath>'''
    tem = temple(side="#e08a52", mid="#d9a77a", dark="#5a3444")
    tem_g = (f'<g transform="translate({T_CX},{T_BY}) scale({T_S})"><g filter="url(#duskT)">{tem}</g>'
             '</g>')
    refl = f'<g clip-path="url(#cWater)"><g filter="url(#refl)" opacity=".38"><g transform="translate({T_CX},{2 * WL - T_BY + 40}) scale({T_S},-{T_S})">{tem}</g></g></g>'
    # thành phố: lớp xa (dưới núi, bên phải), lớp gần (quanh chân đền)
    city_far = houses(rnd, 840, 1960, HZ + 8, 16, 30, 26, 52, "#e7b98c", "#a8665a", "#f2cfa0", "#6a3040", ow=1.2)
    city_far += trees(rnd, 860, 1940, HZ + 10, 26, 8, 15, "#4a3040", "#7a4a50")
    city_mid = houses(rnd, -20, 1960, HZ + 54, 30, 52, 44, 90, "#f0d2a6", "#a2615a", "#f8deb4", "#4a1e30", ow=1.6)
    city_mid += trees(rnd, -20, 1960, HZ + 58, 22, 12, 22, "#3a2236", "#6a3a46")
    city_near_l = houses(rnd, -40, 110, WL - 2, 50, 80, 70, 110, "#e9c69a", "#8a4a4a", "#f4d6aa", "#3a1424", ow=2.2)
    city_near_r = houses(rnd, 840, 1100, WL - 2, 40, 64, 60, 100, "#e9c69a", "#8a4a4a", "#f4d6aa", "#3a1424", ow=2.2)
    # khói: cột lớn sau đền (trái) + vài cột trong thành (xa, phải)
    sm_back = (smoke(rnd, 250, HZ + 30, 760, -330, 50, 260, "#1e1222", 1.0, 34) + smoke(rnd, 860, HZ + 40, 700, -420, 40, 240, "#2a1626", .95, 32)
               + smoke(rnd, 1120, HZ + 20, 420, -160, 26, 130, "#3a2030", .7, 20) + smoke(rnd, 1560, HZ + 20, 330, -110, 18, 90, "#4a2838", .6, 18))
    sm_lit = (smoke(random.Random(4), 250, HZ + 30, 260, -60, 40, 110, "#ff8a3a", .55, 12) + smoke(random.Random(5), 860, HZ + 40, 240, -70, 34, 100, "#ff8a3a", .5, 12))
    fire_glow = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#ff8a2a" opacity="{op}" filter="url(#b22)"/>'
                        for x, y, rx, ry, op in [(250, HZ + 30, 150, 50, .85), (860, HZ + 44, 130, 44, .8), (1120, HZ + 26, 70, 20, .6), (1560, HZ + 24, 60, 16, .55)])
    flames = "".join(f'<path d="M{x - w},{y} Q{x - w * .6},{y - h * .6} {x - w * .2},{y - h * .55} Q{x - w * .1},{y - h} {x + w * .15},{y - h * .7} Q{x + w * .5},{y - h * .9} {x + w * .45},{y - h * .4} Q{x + w * .9},{y - h * .45} {x + w},{y}Z" fill="url(#flameG)"/>'
                     for x, y, w, h in [(860, HZ + 46, 34, 70), (1120, HZ + 24, 16, 34), (1560, HZ + 22, 12, 26), (1000, HZ + 52, 14, 28)])
    # hồ: lấp lánh + vệt sáng phản chiếu ráng chiều
    sparkle = "".join(f'<path d="M{x:.0f},{y:.0f} L{x + w:.0f},{y:.0f}" stroke="#ffd9a0" stroke-width="{rnd.uniform(1.5, 3.5):.1f}" opacity="{rnd.uniform(.25, .7):.2f}" stroke-linecap="round"/>'
                      for x, y, w in [(rnd.gauss(1180, 260), rnd.uniform(WL + 6, WL + 110), rnd.uniform(30, 160)) for _ in range(60)])
    boats = (brigantine(1430, 1000, .78) + brigantine(1010, 905, .32, hull="#3a201c") + brigantine(1780, 920, .3, hull="#3a201c"))
    canoes = canoe(170, 1010, .9, 3) + canoe(560, 1040, .75, 2) + canoe(820, 940, .42, 3, "#2a1418")
    body = f'''
<rect width="{W}" height="{H}" fill="url(#sky)"/>
<g mask="url(#mCloud)"><rect width="{W}" height="{H}" filter="url(#cloudL)"/><rect width="{W}" height="{H}" filter="url(#cloudD)" opacity=".85"/></g>
<rect width="{W}" height="{H}" fill="url(#glow)"/>
<g opacity=".8">{volcanoes(HZ + 6, "#9a5a6a", "#ffe2c8")}</g>
<g filter="url(#b9)" opacity=".9">{smoke(rnd, 1600, HZ - 256, 120, -60, 10, 40, "#d7a0a0", .5, 10)}</g>
<rect x="0" y="{HZ - 30}" width="{W}" height="60" fill="#ffc98a" opacity=".35" filter="url(#b22)"/>
<g filter="url(#smokeF)">{sm_back}</g>
<g filter="url(#smokeF)" style="mix-blend-mode:screen">{sm_lit}</g>
{fire_glow}
<g opacity=".9">{city_far}</g>
<rect x="0" y="{HZ + 10}" width="{W}" height="40" fill="#f5b880" opacity=".35" filter="url(#b22)"/>
{city_mid}
{flames}
<rect y="{WL}" width="{W}" height="{H - WL}" fill="url(#lake)"/>
{refl}
<g mask="url(#mWater)"><rect y="{WL}" width="{W}" height="{H - WL}" filter="url(#waterF)" opacity=".55"/></g>
{sparkle}
<rect x="0" y="{WL - 4}" width="{W}" height="10" fill="#2a1424" opacity=".6"/>
<g filter="url(#b22)"><ellipse cx="{T_CX + 40}" cy="{T_BY - 4}" rx="470" ry="26" fill="#1a0a14" opacity=".55"/></g>
{tem_g}
{city_near_l}{city_near_r}
<rect x="0" y="{WL - 2}" width="{W}" height="6" fill="#3a1a28"/>
<g opacity=".8">{canoe(860, 930, .42, 3, "#2a1418")}{brigantine(1060, 915, .3, hull="#3a201c")}{brigantine(1800, 925, .28, hull="#3a201c")}</g>
<g filter="url(#litK)">{brigantine(1430, 1000, .78)}</g>
<g filter="url(#litK)">{canoe(250, 1030, 1.0, 3)}{canoe(720, 1050, .72, 2)}</g>
<rect width="{W}" height="{H}" fill="url(#vig)"/>
<rect width="{W}" height="{H}" filter="url(#paper)" style="mix-blend-mode:overlay"/>'''
    return page(body, defs, "Tenochtitlan 1521 — thumbnail A")


# ------------------------------------------------------------------ cảnh B: biểu tượng Templo Mayor ở giữa
def scene_b():
    rnd = random.Random(3)
    defs = temple_defs() + f'''
<linearGradient id="skyB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#132a4a"/><stop offset=".45" stop-color="#2f5a78"/>
 <stop offset=".75" stop-color="#d8a070"/><stop offset="1" stop-color="#ffd8a0"/></linearGradient>
<radialGradient id="halo" gradientUnits="userSpaceOnUse" cx="960" cy="700" r="560"><stop offset="0" stop-color="#ffe9b8" stop-opacity=".85"/>
 <stop offset=".6" stop-color="#ffd090" stop-opacity=".3"/><stop offset="1" stop-color="#ffd090" stop-opacity="0"/></radialGradient>
<linearGradient id="lakeB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3f7088"/><stop offset="1" stop-color="#14304a"/></linearGradient>
<radialGradient id="vigB" cx=".5" cy=".55" r=".8"><stop offset=".6" stop-color="#06101e" stop-opacity="0"/><stop offset="1" stop-color="#06101e" stop-opacity=".6"/></radialGradient>'''
    T_CX, T_BY, T_S = 960, 952, .96
    city = houses(rnd, -30, 1960, 900, 40, 70, 60, 120, "#f0dcb8", "#9a6a5a", "#f8e6c4", "#3a2030", ow=2.4)
    city += trees(rnd, -30, 1960, 904, 26, 16, 28, "#2c4a3c", "#4f7a5a")
    stars = "".join(f'<circle cx="{rnd.uniform(0, W):.0f}" cy="{rnd.uniform(0, 330):.0f}" r="{rnd.uniform(1.5, 3.2):.1f}" fill="#fff6dc" opacity="{rnd.uniform(.4, .9):.2f}"/>' for _ in range(40))
    waves = "".join(f'<path d="M{x:.0f},{y:.0f} q18,-10 36,0 t36,0" stroke="#8fc0d0" stroke-width="4" fill="none" opacity=".55" stroke-linecap="round"/>'
                    for x, y in [(rnd.uniform(0, W), rnd.uniform(975, 1070)) for _ in range(26)])
    body = f'''
<rect width="{W}" height="{H}" fill="url(#skyB)"/>{stars}
<rect width="{W}" height="{H}" fill="url(#halo)"/>
<g opacity=".7">{volcanoes(880, "#5c7a92", "#f6f0e6")}</g>
<g transform="translate(-700,0)" opacity=".55">{volcanoes(880, "#5c7a92", "#f6f0e6")}</g>
{city}
<rect y="955" width="{W}" height="{H - 955}" fill="url(#lakeB)"/>{waves}
<rect y="952" width="{W}" height="6" fill="#20283a"/>
<g transform="translate({T_CX},{T_BY}) scale({T_S})">{temple(ow=3.4)}</g>
{houses(random.Random(9), -60, 330, 958, 60, 90, 90, 140, "#ead2aa", "#8a5a4a", "#f4dcb4", "#2a1a24", ow=2.6)}
{houses(random.Random(10), 1600, 1990, 958, 60, 90, 90, 140, "#ead2aa", "#8a5a4a", "#f4dcb4", "#2a1a24", ow=2.6)}
{canoe(330, 1030, .7, 2, "#18202c")}{canoe(1610, 1050, .7, 2, "#18202c")}
<rect width="{W}" height="{H}" fill="url(#vigB)"/>
<rect width="{W}" height="{H}" filter="url(#paper)" style="mix-blend-mode:overlay" opacity=".7"/>'''
    return page(body, defs, "Templo Mayor icon — thumbnail B", "#132a4a")


def shoot(html: Path, png: Path):
    subprocess.run([CHROME, "--headless=new", "--hide-scrollbars", "--force-device-scale-factor=1", f"--window-size={W},{H}",
                    "--virtual-time-budget=4000", f"--screenshot={png}", html.as_uri()], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


# ------------------------------------------------------------------ chữ (PIL)
CREAM, GOLD, INK = (255, 244, 214), (255, 204, 48), (16, 8, 30)


def compose():
    from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

    def font(size):
        return ImageFont.truetype(SERIF, size, index=2)

    def fit(s, width, start):
        f = font(start)
        while f.getlength(s) > width:
            f = font(f.size - 4)
        return f

    def draw_text(im, items, ink=INK):
        sh = Image.new("L", (W, H), 0)
        ds = ImageDraw.Draw(sh)
        for x, y, s, f, fill, sw, anc in items:
            ds.text((x + 6, y + 10), s, font=f, fill=255, stroke_width=sw + 10, anchor=anc)
        sh = sh.filter(ImageFilter.GaussianBlur(16))
        im = Image.composite(Image.new("RGB", (W, H), ink), im, sh.point(lambda v: int(v * .62)))
        d = ImageDraw.Draw(im)
        for x, y, s, f, fill, sw, anc in items:
            d.text((x, y), s, font=f, fill=fill, stroke_width=sw, stroke_fill=ink, anchor=anc)
        return im

    def grainy(im, amt=.22):
        g = Image.effect_noise((W, H), 22).convert("RGB")
        return Image.blend(im, ImageChops.overlay(im, g), amt)

    # --- A
    base = grainy(Image.open(HERE / "scene-A.png").convert("RGB"))
    X0, X1 = 968, 1866
    f1 = font(220)
    ws = ("WHY", "DID", "IT")
    while sum(f1.getlength(w_) for w_ in ws) + 2 * f1.size * .3 > X1 - X0:
        f1 = font(f1.size - 4)
    gap = (X1 - X0 - sum(f1.getlength(w_) for w_ in ws)) / 2
    items, x = [], X0
    for w_ in ws:
        items.append((x, 222, w_, f1, CREAM, 11, "ls"))
        x += f1.getlength(w_) + gap
    f2 = fit("FALL?", X1 - X0, 520)
    items.append((X0 - 6, 540, "FALL?", f2, GOLD, 14, "ls"))
    a = draw_text(base, items)
    a.save(HERE / "thumb-A.jpg", quality=92)
    a.resize((320, 180), Image.LANCZOS).save(HERE / "thumb-A-320.jpg", quality=92)
    # --- B
    ink_b = (12, 22, 44)
    base = grainy(Image.open(HERE / "scene-B.png").convert("RGB"), .15)
    fb = font(330)
    while fb.getlength("AZTECS") > W - 260:
        fb = font(fb.size - 6)
    fy = font(190)
    b = draw_text(base, [(W / 2, 30, "AZTECS", fb, CREAM, 12, "mt"), (330, 520, "1428", fy, GOLD, 10, "mm"), (W - 330, 520, "1521", fy, GOLD, 10, "mm")], ink_b)
    b.save(HERE / "thumb-B.jpg", quality=92)
    b.resize((320, 180), Image.LANCZOS).save(HERE / "thumb-B-320.jpg", quality=92)


if __name__ == "__main__":
    for name, fn in (("scene-A", scene_a), ("scene-B", scene_b)):
        (HERE / f"{name}.html").write_text(fn(), encoding="utf-8")
        shoot(HERE / f"{name}.html", HERE / f"{name}.png")
    compose()
