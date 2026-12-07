"""LPS v1.2: each style gets its own version of the light-page slides, plus icons and richer assets.
Grid    · squares, 12 columns, paper tiles, icons in square tiles.
Editorial · magazine: masthead rule, a full-height photo column, oversized numerals, bare icons, sharp photo edges.
Signal  · the O: stadium frames and rings, serif voice, gradient-ringed icons, smooth curves.
Dark slides keep their v1.1 compositions."""
from lps import *
from lps import _t, _svg
from lps_icons import ico, badge, o_ring, ring_grad
from lps_slides import content, glow, layer, X, T, B, s_heard, s_insight, s_shape
from lps_slides2 import s_formats, s_proof, s_quote, s_next, s_measure, hp
from lps_data import D, SRC, DECK, HOME, POS

# Lumo network photography. fmt_* carry the sample idea on three real screen shapes; clean_* show Lumo's own screens.
FM, EP, AL = "/_blob/d9af06ae11e646800a3c74052dbd4b47", "/_blob/f1847104b5aebd1120de2f8dd9bfa4f8", "/_blob/76828bfdbbe1244eb4770332f0336b9a"
STR, KG, SYD = "/_blob/ab4422bd3e57bf14d6490d66c8e80a7a", "/_blob/c1454d8d03a066c384ac7e39fd7219ed", "/_blob/6469950d8c8b5366cca091e87d050673"
ICON = {"Goal": "target", "Audience": "people", "Budget": "wallet", "Flight": "calendar"}
_n = [0]


def uid(p):
    _n[0] += 1
    return f"{p}{_n[0]}"


def bgi(src, pos="50% 50%", size="cover"):
    return f"background: #1B1B1B url('{src}') {pos} / {size} no-repeat"


NAT = {FM: (3200, 2134), AL: (3200, 2134), EP: (3199, 2133), STR: (2400, 1600), KG: (2400, 1604), SYD: (2400, 1355)}


def fbg(src, cx, cy, tw, th, zoom):
    """Photo as a tile background with the point (cx, cy) (fractions of the photo) centred in a tw x th tile.
    zoom scales the photo so it covers the tile, then zooms in by that factor."""
    iw, ih = NAT[src]
    k = max(tw / iw, th / ih) * zoom
    rw, rh = iw * k, ih * k
    def p(t, r, c):
        if abs(t - r) < 1:
            return 50
        return max(0, min(100, (t / 2 - r * c) / (t - r) * 100))
    return f"background: #1B1B1B url('{src}') {p(tw, rw, cx):.1f}% {p(th, rh, cy):.1f}% / {rw:.0f}px {rh:.0f}px no-repeat"


def chip(text, st):
    """Caption on a photo. Signal: a white O. Others: the ink pill."""
    if st["id"] == "S":
        return f'<span style="{MONO}; font-size: 12px; color: {INK}; background: {WHITE}; border-radius: 999px; padding: 9px 16px 8px; white-space: nowrap">{text}</span>'
    return tag(text)


def split(st, n, kick, head, body, src, sample=False, img=None, pos="50% 50%", side="left", pw=760, head_px=64, cap="Illustrative ad", size="cover"):
    """Editorial on light: a full-height photo column, masthead rule, the content set beside it."""
    ph = f'<div style="position: absolute; top: 0; bottom: 0; {side}: 0; width: {pw}px; {bgi(img, pos, size)}"><div style="position: absolute; left: 28px; bottom: 28px">{tag(cap)}</div></div>'
    pl, pr = (pw + 80, X) if side == "left" else (X, pw + 80)
    return ph + f'''<div style="position: absolute; inset: 0; box-sizing: border-box; padding: {T}px {pr}px {B}px {pl}px; display: flex; flex-direction: column">
{head_row(st, DECK, n)}<div style="height: 3px; background: {INK}; margin-top: 22px"></div>
<div style="margin-top: 44px">{kicker(st, kick)}</div>
<div style="margin-top: 24px">{headline(st, head, "headline", head_px)}</div>
<div style="flex: 1; min-height: 0; display: flex; flex-direction: column; padding-bottom: 32px">{body}</div>
{foot_row(st, src, sample)}</div>'''


def light(st):
    return st["family"] == "grid"


# ------------------------------------------------------------------ 04 WE HEARD
def v_heard(st, D):
    if not light(st):
        return s_heard(st, D)
    if st["id"] == "E":
        rows = "".join(f'''<div style="display: grid; grid-template-columns: 36px 140px minmax(0, 1fr); column-gap: 20px; align-items: center; border-top: 1px solid {G200}; padding: 20px 0">
{badge(st, ICON[l])}{label(l, st, size=12)}<div><div style="font-size: 30px; font-weight: 600; letter-spacing: -0.02em">{v}</div><div style="font-size: 18px; color: {G700}; margin-top: 4px">{t}</div></div></div>''' for l, v, t in D["tiles"])
        body = f'<p style="margin: 28px 0 0; font-size: 26px; line-height: 1.45; color: {G700}">{D["reading"]}</p><div style="margin-top: auto">{rows}</div>'
        return split(st, "03", "We heard", D["heard"], body, SRC["heard"], True, *D.get("heard_img", (HOME, POS[HOME])), "left", 760, 64)
    if st["id"] == "S":
        pills = "".join(f'''<div style="border-radius: 999px; border: 1.5px solid {G200}; height: 136px; box-sizing: border-box; display: flex; align-items: center; gap: 28px; padding: 0 64px 0 26px">
{badge(st, ICON[l], 84)}<div style="min-width: 0">{label(l, st, size=12)}<div style="{st["head"]}; font-size: 36px; line-height: 1.1; margin-top: 8px">{v}</div><div style="font-size: 17px; color: {G700}; margin-top: 4px">{t}</div></div></div>''' for l, v, t in D["tiles"])
        body = f'''<p style="margin: 28px 0 0; {st["head"]}; font-size: 36px; line-height: 1.3; color: {G700}; max-width: 1240px">{D["reading"]}</p>
<div style="margin-top: auto; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 24px">{pills}</div>'''
        return content(st, "03", "We heard", D["heard"], body, SRC["heard"], True, head_px=80)
    tiles = "".join(card(st, f'''<div style="display: flex; flex-direction: column; height: 100%"><div style="display: flex; justify-content: space-between; align-items: flex-start">{badge(st, ICON[l], 52)}{label(l, st, size=12)}</div>
<div style="margin-top: auto; padding-top: 24px; font-size: 32px; font-weight: 600; letter-spacing: -0.02em">{v}</div><div style="font-size: 18px; line-height: 1.4; color: {G700}; margin-top: 8px">{t}</div></div>''') for l, v, t in D["tiles"])
    body = f'''<div style="{GRID12}; grid-template-rows: minmax(0, 1fr); margin-top: 48px; flex: 1; min-height: 0">
  <div style="grid-column: span 5; display: flex; flex-direction: column"><div style="border-top: 1px solid {G200}; padding-top: 18px">{label("Our reading")}</div><p style="margin: 20px 0 0; font-size: 30px; line-height: 1.38; font-weight: 500">{D["reading"]}</p>
  <div style="margin-top: auto; border-top: 1px solid {G200}; padding-top: 16px">{label("Assumed")}<div style="font-size: 18px; line-height: 1.5; color: {G700}; margin-top: 10px">Sample brief: budget and dates are invented.<br>Creative isn't made, so the screen lines are ours.</div></div></div>
  <div style="grid-column: 7 / span 6; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); grid-template-rows: repeat(2, minmax(0, 1fr)); gap: 24px">{tiles}</div>
</div>'''
    return content(st, "03", "We heard", D["heard"], body, SRC["heard"], True)


# ------------------------------------------------------------------ 06 INSIGHT
def v_insight(st, D):
    if not light(st):
        return s_insight(st, D)
    (a, at), (b, bt) = D["their"], D["ours"]
    if st["id"] == "S":
        def blk(lab, ic, v, t, hot):
            bd = f"border: 2px solid transparent; background: linear-gradient({st['bg']}, {st['bg']}) padding-box, {ring_grad(st)} border-box" if hot else f"border: 1.5px solid {G200}"
            return f'''<div style="flex: 1; height: 340px; border-radius: 999px; box-sizing: border-box; padding: 0 128px; display: flex; flex-direction: column; justify-content: center; {bd}">
<div style="display: flex; align-items: center; gap: 14px">{badge(st, ic, 48)}{label(lab, st)}</div><div style="margin-top: 20px">{fig(v, 120, st["acc"] if hot else None)}</div><p style="margin: 14px 0 0; font-size: 19px; line-height: 1.4; color: {G700}">{t}</p></div>'''
        body = f'''<div style="margin-top: auto; display: flex; gap: 24px">{blk("Your world", "plane", a, at, False)}{blk("Our road", "screen", b, bt, True)}</div>
<div style="margin-top: 36px; display: flex; gap: 40px; align-items: baseline; border-top: 1px solid {G200}; padding-top: 20px"><div style="flex: none">{label("What it changes", st)}</div><div style="{st["head"]}; font-size: 30px; line-height: 1.3">{D["changes"]}</div></div>'''
        return content(st, "04", "We noticed", D["insight"], body, SRC["insight"], head_px=72)
    col = lambda lab, ic, v, t, acc: f'''<div style="grid-column: span 6; border-top: 1px solid {G200}; padding-top: 18px"><div style="display: flex; align-items: center; gap: 14px">{badge(st, ic, 44)}{label(lab)}</div><div style="margin-top: 36px">{fig(v, 160, st["acc"] if acc else None)}</div><p style="margin: 24px 0 0; font-size: 22px; line-height: 1.45; color: {G700}; max-width: 620px">{t}</p></div>'''
    body = f'''<div style="{GRID12}; margin-top: 56px; flex: 1">{col("Your world", "plane", a, at, False)}{col("Our road", "screen", b, bt, True)}</div>
<div style="{GRID12}; border-top: 1px solid {G200}; padding-top: 18px"><div style="grid-column: span 3; padding-top: 5px">{label("What it changes")}</div><div style="grid-column: span 9; font-size: 24px; line-height: 1.4; font-weight: 500">{D["changes"]}</div></div>'''
    return content(st, "04", "We noticed", D["insight"], body, SRC["insight"])


# ------------------------------------------------------------------ 07 DATA STORY: three charts for one dataset
def chart_stems(st, rows, W=1728, H=520, hot=0):
    """Editorial: each period a thin stem with an oversized numeral at its head."""
    n = len(rows); cw = W / n; base, top = H - 96, 150
    sc = (base - top) / max(110, max(r[1] for r in rows))
    o = []
    for i, (lab, v, basis) in enumerate(rows):
        x, h = i * cw, v * sc
        c = st["acc"] if i == hot else INK
        o.append(f'<rect x="{x:.1f}" y="{base - h:.1f}" width="5" height="{h:.1f}" fill="{c}"/>')
        o.append(_t(x + 26, base - h + 84, str(v), 112, c, 700, ls=-5.5))
        o.append(_t(x, base + 40, lab, 22, INK, 600))
        o.append(_t(x, base + 70, basis, 13, G700, mono=True, ls=1.8))
    y100 = base - 100 * sc
    o.append(f'<line x1="0" y1="{y100:.1f}" x2="{W}" y2="{y100:.1f}" stroke="{G400}" stroke-width="1.5" stroke-dasharray="3 8"/>')
    o.append(_t(W, y100 - 12, "Normal = 100", 13, G700, anchor="end", mono=True, ls=1.8))
    o.append(f'<line x1="0" y1="{base}" x2="{W}" y2="{base}" stroke="{INK}" stroke-width="2"/>')
    return _svg(W, H, "".join(o), "Stem chart")


def chart_curve(st, rows, W=1728, H=520, hot=0):
    """Signal: one smooth line through the periods, a soft wash beneath, the peak ringed."""
    n = len(rows); cw = W / n; base, top = H - 110, 110
    sc = (base - top) / max(110, max(r[1] for r in rows))
    pts = [(cw * (i + 0.5), base - v * sc) for i, (_, v, _) in enumerate(rows)]
    d = f"M0 {pts[0][1]:.1f} L{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        dx = (x1 - x0) / 2
        d += f" C{x0 + dx:.1f} {y0:.1f} {x1 - dx:.1f} {y1:.1f} {x1:.1f} {y1:.1f}"
    d += f" L{W} {pts[-1][1]:.1f}"
    ga, gl = uid("ga"), uid("gl")
    sk = st["skin"]; a = sk["dark_bg"] if sk["id"] != "lumo" else PURPLE
    o = [f'<defs><linearGradient id="{ga}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{st["tint"]}" stop-opacity="0.95"/><stop offset="1" stop-color="{st["tint"]}" stop-opacity="0"/></linearGradient>'
         f'<linearGradient id="{gl}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{st["acc"]}"/></linearGradient></defs>',
         f'<path d="{d} L{W} {base} L0 {base} Z" fill="url(#{ga})"/>',
         f'<path d="{d}" fill="none" stroke="url(#{gl})" stroke-width="4" stroke-linecap="round"/>']
    y100 = base - 100 * sc
    o.append(f'<line x1="0" y1="{y100:.1f}" x2="{W}" y2="{y100:.1f}" stroke="{G400}" stroke-width="1.5" stroke-dasharray="3 8"/>')
    o.append(_t(W, y100 - 12, "Normal = 100", 13, G700, anchor="end", mono=True, ls=1.8))
    for i, ((x, y), (lab, v, basis)) in enumerate(zip(pts, rows)):
        if i == hot:
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="30" fill="none" stroke="{st["acc"]}" stroke-opacity="0.3" stroke-width="1.5"/><circle cx="{x:.1f}" cy="{y:.1f}" r="14" fill="{st["acc"]}"/>')
        else:
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="{WHITE}" stroke="{INK}" stroke-width="2"/>')
        o.append(_t(x, y - 44, str(v), 64, st["acc"] if i == hot else INK, 700, anchor="middle", ls=-3))
        o.append(_t(x, base + 44, lab, 22, INK, 600, anchor="middle"))
        o.append(_t(x, base + 72, basis, 13, G700, anchor="middle", mono=True, ls=1.8))
    o.append(f'<line x1="0" y1="{base}" x2="{W}" y2="{base}" stroke="{G200}" stroke-width="1.5"/>')
    return _svg(W, H, "".join(o), "Curve chart")


def v_shape(st, D):
    if not light(st) or st["id"] == "G":
        return s_shape(st, D)
    ch = chart_stems if st["id"] == "E" else chart_curve
    pins = "".join(f'<div style="width: 220px">{fig(f, 56, st["acc"] if l == "Getaway Friday" else None)}<div style="margin-top: 10px">{label(l + " · top five", st, size=12)}</div></div>' for l, f in D["pins"])
    body = f'<div style="margin-top: auto">{ch(st, D["periods"], 1728, 520)}</div>'
    return content(st, "05", "Last summer on the road", D["shape_head"], body, SRC["shape"], head_w=1000, head_px=64 if st["id"] == "E" else 68,
                   right=f'<div style="display: flex">{pins}</div>')


# ------------------------------------------------------------------ 11 HOW IT LOOKS: the idea on three real screen shapes
SHOTS = [("Landscape", "Ferrymead In", FM, (0.517, 0.37)), ("Strip", "Albany Expressway In", AL, (0.277, 0.33)), ("Portrait", "Epsom In", EP, (0.645, 0.30))]


def v_formats(st, D):
    if not light(st):
        return s_formats(st, D)
    (n1, s1, i1, p1), (n2, s2, i2, p2), (n3, s3, i3, p3) = D.get("shots", SHOTS)
    cap = lambda n, s: f'<div style="position: absolute; left: 20px; bottom: 20px">{chip(n + " · " + s, st)}</div>'
    src = "Illustrative ad on Lumo network photography: the lines are ours · Ferrymead In, Albany Expressway In, Epsom In"
    if st["id"] == "E":
        tile = lambda n, s, i, p, z: f'<div><div style="height: 236px; {fbg(i, *p, 984, 236, z)}"></div><div style="display: flex; justify-content: space-between; border-top: 1px solid {INK}; margin-top: 12px; padding-top: 10px">{label(n, st, color=INK, size=12)}{label(s, st, size=12)}</div></div>'
        body = f'<div style="margin-top: auto; display: grid; gap: 28px">{tile(n1, s1, i1, p1, 1.55)}{tile(n2, s2, i2, p2, 1.6)}</div>'
        return split(st, "11", "How it looks", D["formats_head"], body, src, False, i3, f"{p3[0] * 100:.0f}% {p3[1] * 100:.0f}%", "right", 700, 64, "Portrait · " + s3, "auto 170%")
    r = "30px" if st["id"] == "S" else "10px"
    rw = "999px" if st["id"] == "S" else "10px"
    rh = 314 if st["id"] == "G" else 272
    body = f'''<div style="display: grid; grid-template-columns: minmax(0, 4fr) minmax(0, 8fr); grid-template-rows: repeat(2, minmax(0, 1fr)); gap: 24px; margin-top: 40px; flex: 1; min-height: 0">
<div style="grid-row: span 2; position: relative; border-radius: {r}; overflow: hidden; {fbg(i3, *p3, 568, rh * 2 + 24, 1.9)}">{cap(n3, s3)}</div>
<div style="position: relative; border-radius: {rw}; overflow: hidden; {fbg(i1, *p1, 1136, rh, 1.45)}">{cap(n1, s1) if st["id"] != "S" else ""}</div>
<div style="position: relative; border-radius: {rw}; overflow: hidden; {fbg(i2, *p2, 1136, rh, 1.5)}">{cap(n2, s2) if st["id"] != "S" else ""}</div>
</div>'''
    if st["id"] == "S":   # captions sit outside the O so the ends stay clean
        body += f'<div style="display: grid; grid-template-columns: minmax(0, 4fr) minmax(0, 8fr); gap: 24px; margin-top: 16px"><div></div><div style="display: flex; gap: 12px">{chip(n1 + " · " + s1, st)}{chip(n2 + " · " + s2, st)}</div></div>'.replace(f"background: {WHITE}", f"background: {G050}")
    return content(st, "11", "How it looks", D["formats_head"], body, src, head_px=hp(st, 68))


# ------------------------------------------------------------------ 25 PROOF
WHY = [("chat", "[Why it worked, line 1: the account manager's read]"), ("check", "[Why it worked, line 2]"), ("shield", "[Client clearance: name and date]")]
PROOF_CAP = "[Campaign photo from the proof pack]"


def v_proof(st, D):
    if not light(st):
        return s_proof(st, D)
    head = "[Client] delivered well over what was contracted."
    why = "".join(f'<div style="display: flex; align-items: center; gap: 18px; border-top: 1px solid {G200}; padding: 14px 0">{badge(st, i, 44)}<span style="font-size: 20px; line-height: 1.4; color: {G700}">{t}</span></div>' for i, t in WHY)
    delta = lambda w: chart_delta(st, "Contracted", "Delivered", 60, 100, "[Contracted]", "[Delivered]", w)
    note = f'<div style="font-size: 20px; color: {G700}; margin-top: 10px">more impressions than contracted · illustrative proportions until the proof pack fills it</div>'
    if st["id"] == "E":
        body = f'<div style="margin-top: auto">{fig("[+X]", 168, st["acc"])}{note}<div style="margin-top: 28px">{delta(980)}</div><div style="margin-top: 12px">{why}</div></div>'
        return split(st, "15", "Proof", head, body, SRC["proof"], False, STR, "52% 40%", "left", 760, 60, PROOF_CAP, "auto 150%")
    if st["id"] == "S":
        ring = f'''<div style="height: 360px; border-radius: 999px; box-sizing: border-box; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;
border: 2px solid transparent; background: linear-gradient({st['bg']}, {st['bg']}) padding-box, {ring_grad(st)} border-box">{label("Impressions over contract", st)}<div style="margin-top: 18px">{fig("[+X]", 150, st["acc"])}</div><div style="font-size: 19px; color: {G700}; margin-top: 12px">more impressions than contracted</div></div>'''
        pic = f'<div style="position: relative; height: 230px; border-radius: 999px; overflow: hidden; margin-top: 24px; {bgi(STR, "52% 42%", "130% auto")}"></div>'
        body = f'''<div style="{GRID12}; margin-top: auto; align-items: end"><div style="grid-column: span 6">{ring}{pic}</div>
<div style="grid-column: 8 / span 5">{label("Impressions", st, size=12)}<div style="margin-top: 20px">{delta(680)}</div><div style="margin-top: 20px">{why}</div><div style="margin-top: 12px">{chip(PROOF_CAP, st).replace(f"background: {WHITE}", f"background: {G050}")}</div></div></div>'''
        return content(st, "15", "Proof", head, body, SRC["proof"], head_px=68)
    body = f'''<div style="{GRID12}; grid-template-rows: minmax(0, 1fr); margin-top: 40px; flex: 1; min-height: 0">
<div style="grid-column: span 5; position: relative; border-radius: 10px; overflow: hidden; {bgi(STR, "52% 40%", "auto 150%")}"><div style="position: absolute; left: 20px; bottom: 20px">{tag(PROOF_CAP)}</div></div>
<div style="grid-column: 7 / span 6; display: flex; flex-direction: column"><div style="border-top: 2px solid {INK}; padding-top: 18px">{label("Impressions")}</div>
<div style="margin-top: 24px">{fig("[+X]", 128, st["acc"])}</div>{note}<div style="margin-top: auto">{delta(860)}</div><div style="margin-top: 12px">{why}</div></div></div>'''
    return content(st, "15", "Proof", head, body, SRC["proof"])


# ------------------------------------------------------------------ 26 QUOTE
def v_quote(st, D):
    by = D["quote_by"]
    if st["id"] == "E" and not light(st):   # full-bleed photograph, the line set on it
        frame = f'''<div style="position: absolute; inset: 0; box-sizing: border-box; padding: {T}px {X}px {B}px; display: flex; flex-direction: column">
{head_row(st, DECK, "26")}
<div style="margin-top: auto; display: flex; gap: 40px; align-items: flex-start"><div style="{st["head"]}; font-size: 220px; line-height: 0.72; color: {st["acc"]}; flex: none">“</div>
<div><div style="{MONO}; font-size: 13px; color: {st["acc_text"]}">In their words</div><div style="{st["head"]}; font-size: 68px; line-height: 1.06; color: {WHITE}; margin-top: 20px; max-width: 1380px">{D["quote"]}</div>
<div style="display: flex; align-items: center; gap: 18px; margin-top: 36px">{badge(st, "people", 48)}{label(by, color=G200)}</div></div></div>
<div style="margin-top: 44px">{foot_row(st, SRC["quote"] + " · photo: " + PROOF_CAP, mute=G200, rule="rgba(255,255,255,0.25)")}</div></div>'''
        return (photo(KG, "Lumo screen, Kingsland In", "position: absolute; inset: 0; width: 1920px; height: 1080px", "48% 38%")
                + f'<div style="position: absolute; inset: 0; background: linear-gradient(180deg, rgba(18,19,21,0.55) 0%, rgba(18,19,21,0) 22%, rgba(18,19,21,0) 34%, rgba(18,19,21,0.9) 78%)"></div>' + frame)
    if not light(st):
        return s_quote(st, D)
    head = "What clients say after a summer like this."
    logo_box = f'<div style="height: 56px; padding: 0 22px; display: flex; align-items: center; border: 1.5px dashed {G400}; border-radius: {"999px" if st["id"] == "S" else "8px"}">{label("[Client logo]", st, size=11)}</div>'
    if st["id"] == "S":
        inner = f'''<div style="height: 100%; border-radius: 999px; box-sizing: border-box; padding: 0 220px; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;
border: 1.5px solid transparent; background: linear-gradient({st['bg']}, {st['bg']}) padding-box, {ring_grad(st)} border-box">
<div style="{st["head"]}; font-size: 150px; line-height: 0.6; color: {st["acc"]}; height: 70px">“</div><div style="{st["head"]}; font-size: 64px; line-height: 1.12; margin-top: 18px">{D["quote"]}</div>
<div style="display: flex; align-items: center; gap: 16px; margin-top: 32px">{badge(st, "people", 52)}{label(by, st)}{logo_box}</div></div>'''
        body = f'<div style="flex: 1; min-height: 0; margin-top: 40px">{inner}</div>'
        return content(st, "26", "In their words", head, body, SRC["quote"], head_px=68)
    body = f'''<div style="{GRID12}; grid-template-rows: minmax(0, 1fr); margin-top: 40px; flex: 1; min-height: 0">
<div style="grid-column: span 7; display: flex; flex-direction: column; justify-content: flex-end"><div style="{st["head"]}; font-size: 220px; line-height: 0.7; color: {st["acc"]}; height: 120px">“</div>
<div style="{st["head"]}; font-size: 56px; line-height: 1.1">{D["quote"]}</div>
<div style="display: flex; align-items: center; gap: 18px; margin-top: 36px; border-top: 1px solid {G200}; padding-top: 24px">{badge(st, "people", 56)}<div style="flex: 1">{label(by, st)}</div>{logo_box}</div></div>
<div style="grid-column: 9 / span 4; position: relative; border-radius: 10px; overflow: hidden; {bgi(KG, "48% 36%", "auto 140%")}"><div style="position: absolute; left: 20px; bottom: 20px">{tag(PROOF_CAP)}</div></div></div>'''
    return content(st, "26", "In their words", head, body, SRC["quote"], head_px=60)


# ------------------------------------------------------------------ 27 MEASUREMENT (icons)
def v_measure(st, D):
    if not light(st):
        return s_measure(st, D)
    ics = ["cursor", "footfall", "eye"]
    cards = "".join(card(st, f'<div style="display: flex; flex-direction: column; height: 100%"><div style="display: flex; justify-content: space-between; align-items: flex-start">{label(n, st, size=12)}{badge(st, ics[i], 56)}</div><div style="margin-top: auto">{fig(p, 96, st["acc"] if i == 0 else None)}</div><div style="font-size: 18px; color: {st["mute"]}; margin-top: 14px">ex GST · {r}</div></div>', "28px 32px", i == 0) for i, (n, p, r) in enumerate(D["uplifts"]))
    if st["id"] == "E":
        rows = "".join(f'<div style="display: grid; grid-template-columns: 40px minmax(0, 1fr) auto; column-gap: 20px; align-items: center; border-top: {"3px solid " + INK if i == 0 else "1px solid " + G200}; padding: 22px 0">{badge(st, ics[i])}<div><div style="font-size: 28px; font-weight: 600; letter-spacing: -0.02em">{n}</div><div style="font-size: 17px; color: {G700}; margin-top: 4px">ex GST · {r}</div></div>{fig(p, 72, st["acc"] if i == 0 else None)}</div>' for i, (n, p, r) in enumerate(D["uplifts"]))
        lv = f'<div style="border-top: 1px solid {G200}; padding: 22px 0 0; display: grid; grid-template-columns: 40px minmax(0, 1fr) auto; column-gap: 20px; align-items: center">{badge(st, "bolt")}<span style="font-size: 22px; font-weight: 600">Make the boards live: dates, destinations, countdowns</span>{fig(D["dynamic"], 48)}</div>'
        return split(st, "27", "Measurement and add-ons", D["measure_head"], f'<div style="margin-top: auto">{rows}{lv}</div>', SRC["measure"], True, KG, "48% 36%", "left", 680, 60, "Lumo screen · Kingsland In", "auto 130%")
    live = f'<div style="margin-top: 32px; border-top: 1px solid {st["rule"]}; padding-top: 20px; display: flex; align-items: center; gap: 18px">{badge(st, "bolt", 48)}<span style="flex: 1; font-size: 24px; font-weight: 600">Make the boards live: dates, destinations, countdowns</span><span style="{NUM}; font-size: 44px">{D["dynamic"]}</span></div>'
    body = f'<div style="margin-top: 48px; flex: 1; min-height: 0; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-template-rows: minmax(0, 1fr); gap: 24px">{cards}</div>{live}'
    return content(st, "27", "Measurement and add-ons", D["measure_head"], body, SRC["measure"], True, head_px=hp(st))


# ------------------------------------------------------------------ 29 NEXT STEPS
FLOW = [("flag", "Hold the screens", "Wed 25 Nov · sample", "Approve the plan"), ("doc", "Creative due", "Wed 25 Nov", "3 working days ahead"), ("screen", "Book summer", "Sun 29 Nov", "First board live"),
        ("plane", "Now boarding", "Fri 18 Dec", "Creative due Tue 15 Dec"), ("home", "Welcome home", "Sun 3 Jan", "Creative due Tue 29 Dec")]
NEXT_LINE = "Say yes by the hold date and the first board goes live four days later. We handle the switching between boards."


def v_next(st, D):
    if not light(st):
        return s_next(st, D)
    if st["id"] == "E":
        rows = "".join(f'''<div style="display: grid; grid-template-columns: 96px minmax(0, 1fr) 210px; column-gap: 24px; align-items: center; border-top: {"3px solid " + INK if i == 0 else "1px solid " + G200}; padding: 16px 0">
<span style="{NUM}; font-size: 56px; color: {st["acc"] if i == 0 else INK}">0{i + 1}</span><div><div style="display: flex; align-items: center; gap: 12px">{badge(st, ic)}<span style="font-size: 28px; font-weight: 600; letter-spacing: -0.02em">{t}</span></div><div style="font-size: 17px; color: {G700}; margin-top: 4px; padding-left: 42px">{n}</div></div>{label(w, st, size=12, color=st["acc"] if i == 0 else None, extra="; text-align: right")}</div>''' for i, (ic, t, w, n) in enumerate(FLOW))
        body = f'<div style="margin-top: auto">{rows}</div><div style="margin-top: 16px; font-size: 20px; line-height: 1.45; color: {G700}">{NEXT_LINE}</div>'
        return split(st, "29", "Next steps", D["next_head"], body, SRC["next"], True, SYD, "74% 36%", "right", 640, 60, "Lumo screen · Sydenham", "auto 140%")
    if st["id"] == "S":
        cols = ""
        for i, (ic, t, w, n) in enumerate(FLOW):
            hot = i == 0
            b = (f'<div style="width: 96px; height: 96px; border-radius: 999px; background: {st["acc"]}; display: flex; align-items: center; justify-content: center">{ico(ic, 40, WHITE)}</div>' if hot else badge(st, ic, 96))
            cols += f'''<div style="flex: 1; min-width: 0; position: relative; z-index: 1"><div style="{st["head"]}; font-size: 56px; line-height: 1; color: {st["acc"] if hot else G400}; margin-bottom: 28px">0{i + 1}</div>{b}
<div style="margin-top: 28px">{label(w, st, size=12, color=st["acc"] if hot else None)}</div><div style="{st["head"]}; font-size: 36px; line-height: 1.1; margin-top: 12px">{t}</div><div style="font-size: 18px; color: {G700}; margin-top: 8px">{n}</div></div>'''
        a = st["skin"]["dark_bg"] if st["skin"]["id"] != "lumo" else PURPLE
        line = f'<div style="position: absolute; left: 48px; right: calc(20% - 48px); top: 132px; height: 3px; border-radius: 2px; background: linear-gradient(90deg, {st["acc"]}, {a})"></div>'
        body = f'<div style="margin: auto 0; position: relative; display: flex; gap: 24px">{line}{cols}</div><div style=" display: flex; align-items: center; gap: 16px; border-top: 1px solid {G200}; padding-top: 20px">{badge(st, "check", 44)}<span style="font-size: 22px; color: {G700}">{NEXT_LINE}</span></div>'
        return content(st, "29", "Next steps", D["next_head"], body, SRC["next"], True, head_px=72)
    cards = []
    for i, (ic, t, w, n) in enumerate(FLOW):
        cards.append(card(st, f'''<div style="display: flex; flex-direction: column; height: 100%"><div style="display: flex; justify-content: space-between; align-items: flex-start">{badge(st, ic, 56)}<span style="{MONO}; font-size: 13px; color: {st["acc"] if i == 0 else G700}">Step 0{i + 1}</span></div>
<div style="margin-top: auto; display: flex; align-items: baseline; gap: 10px"><span style="{NUM}; font-size: 88px; line-height: 0.9; color: {st["acc"] if i == 0 else INK}">{w.split()[1]}</span><span style="font-size: 24px; font-weight: 600">{w.split()[2]}</span></div>
<div style="margin-top: 14px">{label(w.split()[0] + (" · sample" if "sample" in w else ""), st, size=12)}</div><div style="font-size: 30px; font-weight: 600; letter-spacing: -0.02em; margin-top: 12px">{t}</div><div style="font-size: 18px; color: {G700}; margin-top: 8px">{n}</div></div>''', "28px 28px", i == 0, fill=WHITE if i else None))
    arrow = f'<div style="display: flex; align-items: center; justify-content: center; width: 24px; flex: none">{ico("arrow", 22, G400)}</div>'
    row = arrow.join(f'<div style="flex: 1; min-width: 0; display: flex; {"" if i == 0 else "border: 1px solid " + G200 + ";"} border-radius: 10px">{c.replace('<div style="background:', '<div style="flex: 1; background:', 1)}</div>' for i, c in enumerate(cards))
    body = f'''<div style="margin-top: 40px; flex: 1; min-height: 0; display: flex; gap: 8px">{row}</div>
<div style="margin-top: 32px; display: flex; align-items: center; gap: 16px; border-top: 1px solid {G200}; padding-top: 20px">{badge(st, "check", 44)}<span style="font-size: 22px; color: {G700}">{NEXT_LINE}</span></div>'''
    return content(st, "29", "Next steps", D["next_head"], body, SRC["next"], True)


OVERRIDE = {"heard": v_heard, "insight": v_insight, "shape": v_shape, "formats": v_formats, "proof": v_proof, "quote": v_quote, "measure": v_measure, "next": v_next}


from lps_slides2 import TYPES as _T
TYPES = [(n, s, b, nm, OVERRIDE.get(s, f)) for n, s, b, nm, f in _T]
