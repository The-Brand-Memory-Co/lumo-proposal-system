"""LPS v1.3: the slide jobs the audit and the workshops call for that the library was missing.
Cover with the ask (answer depth), three territories, also consider, creative and specs, points of interest,
how you buy (share of time or direct impression buy), and the one-pager that ships with every depth."""
import math
from lps import *
from lps_icons import ico, badge, o_ring, ring_grad
from lps_slides import content, glow, layer, X, T, B
from lps_slides2 import hp
from lps_v12 import split, fbg, chip, light, NAT, FM, EP, AL, FLOW
from lps_data import D, SRC, N, DECK, PACK
from lps_map import market_map

RD = "/_blob/a1d3afbcb906ca6ac5b35946715aa0ee"   # Rongotai In, HD composite, Lumo tag kept
NAT[RD] = (2500, 1669)
RD_C = (0.468, 0.35)
ASK = "Reply to hold the screens by Wed 25 Nov"
import json as _json
IDEAS = _json.load(open("/home/claude/skill/lumo-proposal/engine/v3/packs/airnz.json"))["ideas"]


def kv(st, k, v, dark=False, big=False):
    c = WHITE if dark else st["fg"]
    m = "rgba(255,255,255,0.7)" if dark else st["mute"]
    return f'<div>{label(k, color=m, size=12)}<div style="{NUM if big else "font-weight: 600; letter-spacing: -0.02em"}; font-size: {44 if big else 30}px; color: {c}; margin-top: 10px; line-height: 1">{v}</div></div>'


# ------------------------------------------------------------------ COVER WITH THE ASK (answer depth)
def s_cover_ask(st, D):
    title = f'{D["answer_screen"]}, all summer.'
    facts = [("Screen", D["answer_screen"]), ("Dates", D["answer_dates"]), ("Impressions", D["answer_imp"]), ("Net, ex GST", D["answer_price"])]
    if st["id"] == "E":
        cols = "".join(f'<div style="border-top: {"2px solid " + st["acc"] if i == 3 else "1px solid rgba(255,255,255,0.35)"}; padding-top: 18px">{kv(st, k, v, True, i >= 2)}</div>' for i, (k, v) in enumerate(facts))
        return f'''<div style="position: absolute; inset: 0; {fbg(RD, *RD_C, 1920, 1080, 1.35)}"></div>
<div style="position: absolute; inset: 0; background: linear-gradient(180deg, rgba(18,19,21,0.6) 0%, rgba(18,19,21,0) 24%, rgba(18,19,21,0) 40%, rgba(18,19,21,0.92) 82%)"></div>
<div style="position: absolute; inset: 0; box-sizing: border-box; padding: {T}px {X}px 64px; display: flex; flex-direction: column">
<div style="display: flex; justify-content: space-between; align-items: center">{lockup(st, 30, on="dark")}{tag("Your request · illustrative ad", False)}</div>
<div style="margin-top: auto">{label("For " + D["client"], color=st["acc_text"])}<h1 style="margin: 20px 0 0; {st["head"]}; font-size: 128px; line-height: 0.95; color: {WHITE}">{title}</h1></div>
<div style="margin-top: 56px; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)) auto; gap: 40px; align-items: end">{cols}<div style="padding-bottom: 4px">{tag(ASK + " · sample", False)}</div></div></div>'''
    if st["id"] == "S":
        pills = "".join(f'''<div style="border-radius: 999px; border: 1.5px solid rgba(255,255,255,0.22); height: 112px; box-sizing: border-box; display: flex; align-items: center; gap: 22px; padding: 0 40px 0 20px">
{badge(st, ic, 72)}{kv(st, k, v, True)}</div>''' for ic, (k, v) in zip(["pin", "calendar", "eye", "wallet"], facts))
        return glow(st) + f'''<div style="position: absolute; inset: 0; box-sizing: border-box; padding: {T}px {X}px 64px; display: flex; flex-direction: column">
<div style="display: flex; justify-content: space-between; align-items: center">{lockup(st, 30, on="dark")}{label("Your request · " + D["client"], color=st["acc_text"])}</div>
<div style="margin-top: 72px; display: grid; grid-template-columns: minmax(0, 1fr) 900px; gap: 64px; align-items: center">
<h1 style="margin: 0; {st["head"]}; font-size: 120px; line-height: 0.98; color: {WHITE}">{title}</h1>
<div style="height: 455px; border-radius: 999px; overflow: hidden; {fbg(RD, *RD_C, 900, 455, 1.6)}"></div></div>
<div style="margin-top: auto; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 20px">{pills}</div>
<div style="margin-top: 24px; display: flex; justify-content: space-between">{label(ASK + " · sample", color=WHITE)}{label("Illustrative ad on Rongotai In", color=G400, size=12)}</div></div>'''
    rows = "".join(row_kv(st, k, v, i >= 2) for i, (k, v) in enumerate(facts))
    return f'''<div style="position: absolute; left: 0; top: 0; bottom: 0; width: 960px; {fbg(RD, *RD_C, 960, 1080, 1.7)}"><div style="position: absolute; left: 32px; bottom: 32px">{tag("Rongotai In · illustrative ad")}</div></div>
<div style="position: absolute; left: 960px; right: 0; top: 0; bottom: 0; box-sizing: border-box; padding: {T}px {X}px 64px 88px; display: flex; flex-direction: column">
<div style="display: flex; justify-content: space-between; align-items: center">{lockup(st, 28)}{label("Your request", st)}</div>
<div style="margin-top: 96px; border-top: 2px solid {INK}; padding-top: 18px">{label("For " + D["client"], color=st["acc"])}</div>
<h1 style="margin: 20px 0 0; {st["head"]}; font-size: 80px; line-height: 1">{title}</h1>
<div style="margin-top: auto">{rows}</div>
<div style="margin-top: 28px; background: {INK}; color: {WHITE}; border-radius: 10px; padding: 22px 28px; display: flex; align-items: center; gap: 16px">{ico("arrow", 26, WHITE)}<span style="font-size: 24px; font-weight: 600">{ASK}</span><span style="margin-left: auto">{sample_chip(st)}</span></div></div>'''


# ------------------------------------------------------------------ THREE TERRITORIES
def s_territories(st, D):
    ideas = D.get("ideas") or IDEAS
    head = "Three ways in. We'd run the first."
    def body_of(i, x):
        hot = x["picked"]
        rows = f'''<div style="border-top: 1px solid {G200}; padding-top: 14px; margin-top: 20px">{label("Built on", st, size=11)}<div style="font-size: 18px; line-height: 1.4; color: {G700}; margin-top: 6px">{x["tied_to"]}</div></div>
<div style="border-top: 1px solid {G200}; padding-top: 14px; margin-top: 14px">{label("Only on a screen because", st, size=11)}<div style="font-size: 18px; line-height: 1.4; color: {G700}; margin-top: 6px">{x["dooh_only"]}</div></div>'''
        rec = f'<span style="{MONO}; font-size: 11px; color: {WHITE}; background: {st["acc"]}; border-radius: 999px; padding: 6px 12px 5px">Recommended</span>' if hot else ""
        return hot, rec, rows
    if st["id"] == "E":
        cols = ""
        for i, x in enumerate(ideas):
            hot, rec, rows = body_of(i, x)
            cols += f'''<div style="border-top: {"4px solid " + st["acc"] if hot else "1px solid " + INK}; padding-top: 24px; display: flex; flex-direction: column">
<div style="display: flex; justify-content: space-between; align-items: flex-start"><span style="{NUM}; font-size: 168px; line-height: 0.8; color: {st["acc"] if hot else INK}">{x["id"]}</span>{rec}</div>
<div style="font-size: 30px; font-weight: 600; letter-spacing: -0.025em; line-height: 1.15; margin-top: 36px">{x["line"]}</div><div style="margin-top: auto">{rows}</div></div>'''
        body = f'<div style="margin-top: 48px; flex: 1; min-height: 0; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 48px">{cols}</div>'
        return content(st, "08", "Creative territories", head, body, SRC["idea"] if "idea" in SRC else "Territories are ours · route A is the recommended idea", head_px=64)
    cards = ""
    for i, x in enumerate(ideas):
        hot, rec, rows = body_of(i, x)
        if st["id"] == "S":
            letter = f'<div style="width: 72px; height: 72px; border-radius: 999px; display: flex; align-items: center; justify-content: center; {"background: " + st["acc"] + "; color: " + WHITE if hot else "border: 1.5px solid transparent; background: linear-gradient(#fff,#fff) padding-box, " + ring_grad(st) + " border-box"}; {st["head"]}; font-size: 36px">{x["id"]}</div>'
            bd = f"border: 2px solid transparent; background: linear-gradient({st['bg']}, {st['bg']}) padding-box, {ring_grad(st)} border-box" if hot else f"border: 1.5px solid {G200}"
            cards += f'''<div style="border-radius: 30px; box-sizing: border-box; padding: 36px 36px 32px; display: flex; flex-direction: column; {bd}"><div style="display: flex; justify-content: space-between; align-items: center">{letter}{rec}</div>
<div style="{st["head"]}; font-size: 36px; line-height: 1.15; margin-top: 32px">{x["line"]}</div><div style="margin-top: auto">{rows}</div></div>'''
        else:
            cards += card(st, f'''<div style="display: flex; flex-direction: column; height: 100%"><div style="display: flex; justify-content: space-between; align-items: center"><span style="{NUM}; font-size: 72px; line-height: 0.9; color: {st["acc"] if hot else INK}">{x["id"]}</span>{rec}</div>
<div style="font-size: 28px; font-weight: 600; letter-spacing: -0.02em; line-height: 1.2; margin-top: 28px">{x["line"]}</div><div style="margin-top: auto">{rows}</div></div>''', "32px 32px", hot, fill=None if hot else WHITE).replace('<div style="background: #FFFFFF', f'<div style="border: 1px solid {G200}; background: #FFFFFF', 1)
    body = f'<div style="margin-top: 44px; flex: 1; min-height: 0; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-template-rows: minmax(0, 1fr); gap: 24px">{cards}</div>'
    return content(st, "08", "Creative territories", head, body, "Territories are ours · route A is the recommended idea", head_px=hp(st, 72))


# ------------------------------------------------------------------ ALSO CONSIDER
def _n(s):
    s = s.replace("$", "").replace(",", "")
    return float(s[:-1]) * 1e6 if s.endswith("m") else float(s)


def s_also(st, D):
    a = dict(name="As planned", screens=N["opt_rec_screens"], imp=N["opt_rec_imp"], net=N["opt_rec_net"])
    b = dict(name="Also consider", screens=N["opt_stretch_screens"], imp=N["opt_stretch_imp"], net=N["opt_stretch_net"])
    d_scr = int(_n(b["screens"]) - _n(a["screens"]))
    d_imp = (_n(b["imp"]) - _n(a["imp"])) / 1e6
    d_net = int(_n(b["net"]) - _n(a["net"]))
    delta = [("Screens", f"+{d_scr}"), ("Impressions", f"+{d_imp:.2f}m"), ("Net, ex GST", f"+${d_net:,}")]
    adds = N["opt_stretch_adds"]
    head = "The plan as briefed, and one that does more."
    note = f"Adds {adds}: the next strongest screens on the same rule."
    def panel(x, hot):
        figs = "".join(f'<div>{label(k, st, size=11)}<div style="margin-top: 10px">{fig(v, 64 if k != "Net" else 64, st["acc"] if hot and k == "Net" else None)}</div></div>' for k, v in [("Screens", x["screens"]), ("Impressions", x["imp"]), ("Net", x["net"])])
        return f'{label(x["name"], color=st["acc"] if hot else st["mute"])}<div style="margin-top: 36px; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 24px">{figs}</div>'
    dl = "".join(f'<div style="display: flex; justify-content: space-between; align-items: baseline; border-top: 1px solid {G200}; padding: 14px 0">{label(k, st, size=12)}<span style="{NUM}; font-size: 36px">{v}</span></div>' for k, v in delta)
    if st["id"] == "S":
        blk = lambda x, hot: f'<div style="flex: 1; height: 330px; border-radius: 999px; box-sizing: border-box; padding: 0 110px; display: flex; flex-direction: column; justify-content: center; {"border: 2px solid transparent; background: linear-gradient(#fff,#fff) padding-box, " + ring_grad(st) + " border-box" if hot else "border: 1.5px solid " + G200}">{panel(x, hot)}</div>'
        plus = f'<div style="width: 72px; height: 72px; flex: none; border-radius: 999px; background: {st["acc"]}; color: {WHITE}; display: flex; align-items: center; justify-content: center; {st["head"]}; font-size: 44px; margin: 0 -40px; z-index: 1">+</div>'
        body = f'''<div style="margin-top: auto; display: flex; align-items: center">{blk(a, False)}{plus}{blk(b, True)}</div>
<div style="margin-top: 36px; display: grid; grid-template-columns: minmax(0, 1fr) 560px; gap: 64px; align-items: end"><div style="display: flex; gap: 16px; align-items: center">{badge(st, "trend", 52)}<span style="{st["head"]}; font-size: 30px; line-height: 1.3">{note}</span></div><div>{dl}</div></div>'''
        return content(st, "24", "Also consider", head, body, SRC["options"], True, head_px=72)
    if st["id"] == "E":
        col = lambda x, hot: f'<div style="border-top: {"4px solid " + st["acc"] if hot else "3px solid " + INK}; padding-top: 22px">{panel(x, hot)}</div>'
        body = f'''<div style="margin-top: auto; display: grid; grid-template-columns: minmax(0, 1fr) 120px minmax(0, 1fr); align-items: center">{col(a, False)}<div style="{NUM}; font-size: 120px; color: {st["acc"]}; text-align: center">+</div>{col(b, True)}</div>
<div style="margin-top: 48px; display: grid; grid-template-columns: minmax(0, 1fr) 560px; gap: 64px; align-items: end"><div style="font-size: 26px; line-height: 1.4; color: {G700}">{note}</div><div>{dl}</div></div>'''
        return content(st, "24", "Also consider", head, body, SRC["options"], True, head_px=64)
    body = f'''<div style="margin-top: 48px; {GRID12}; align-items: stretch">
<div style="grid-column: span 5">{card(st, panel(a, False), "32px 36px")}</div>
<div style="grid-column: span 2; display: flex; align-items: center; justify-content: center">{ico("arrow", 48, G400)}</div>
<div style="grid-column: span 5">{card(st, panel(b, True), "32px 36px", True)}</div></div>
<div style="margin-top: auto; {GRID12}; align-items: end"><div style="grid-column: span 6; display: flex; gap: 16px; align-items: center">{badge(st, "trend", 52)}<span style="font-size: 24px; line-height: 1.4; font-weight: 500">{note}</span></div><div style="grid-column: 8 / span 5">{dl}</div></div>'''
    return content(st, "24", "Also consider", head, body, SRC["options"], True)


# ------------------------------------------------------------------ CREATIVE AND SPECS
SPECS = [("Strip", 1764, 468), ("Portrait", 512, 1280), ("Landscape", None, None)]
DUE = [(f[1], f[2], f[3]) for f in FLOW[2:]]


def s_specs(st, D):
    head = "What we need from you, and when."
    def glyph(w, h, size=120):
        if not w:
            w, h = 16, 9
        k = size / max(w, h); gw, gh = w * k, h * k
        if st["id"] == "S":
            return f'<div style="width: {gw:.0f}px; height: {gh:.0f}px; border-radius: 12px; box-sizing: border-box; border: 2px solid transparent; background: linear-gradient(#fff,#fff) padding-box, {ring_grad(st)} border-box"></div>'
        if st["id"] == "E":
            return f'<div style="width: {gw:.0f}px; height: {gh:.0f}px; background: {INK}"></div>'
        return f'<div style="width: {gw:.0f}px; height: {gh:.0f}px; border-radius: 4px; border: 2px solid {INK}; box-sizing: border-box"></div>'
    rows = "".join(f'''<div style="display: grid; grid-template-columns: 150px minmax(0, 1fr) auto; column-gap: 28px; align-items: center; border-top: 1px solid {G200}; padding: 18px 0">
<div style="height: 120px; display: flex; align-items: center; justify-content: center">{glyph(w, h)}</div><div><div style="font-size: 28px; font-weight: 600; letter-spacing: -0.02em">{n}</div><div style="margin-top: 6px">{label("From the screen library" if not w else "Lumo screen family", st, size=11)}</div></div>
<span style="{NUM}; font-size: {44 if w else 26}px; {"" if w else "color: " + G700}">{f"{w} × {h} px" if w else "[px · confirm]"}</span></div>''' for n, w, h in SPECS)
    due = "".join(f'''<div style="display: grid; grid-template-columns: 48px minmax(0, 1fr); column-gap: 16px; align-items: center; border-top: 1px solid {G200}; padding: 16px 0">{badge(st, ic, 44)}
<div><div style="font-size: 22px; font-weight: 600">{t} · live {w}</div><div style="font-size: 18px; color: {G700}; margin-top: 4px">{n}</div></div></div>''' for (ic, t, w, n) in FLOW[2:])
    dyn = f'''<div style="margin-top: 24px; {"border-radius: 999px; padding: 22px 36px" if st["id"] == "S" else "border-radius: 10px; padding: 22px 28px"}; background: {G050}; display: flex; align-items: center; gap: 18px">{badge(st, "bolt", 48)}<div style="flex: 1"><div style="font-size: 22px; font-weight: 600">Live dynamic build</div><div style="font-size: 17px; color: {G700}; margin-top: 4px">Dates, destinations and countdowns, switched for you</div></div><span style="{NUM}; font-size: 40px; color: {st["acc"]}">{D["dynamic"]}</span></div>'''
    body = f'''<div style="margin-top: 44px; flex: 1; min-height: 0; display: grid; grid-template-columns: minmax(0, 1fr) 720px; gap: 72px">
<div style="display: flex; flex-direction: column">{label("Formats", st)}<div style="margin-top: 14px">{rows}</div><div style="margin-top: auto; font-size: 18px; color: {G700}">File types and loop length come from the screen library for each screen in the plan.</div></div>
<div style="display: flex; flex-direction: column">{label("Creative due", st)}<div style="margin-top: 14px">{due}</div><div style="margin-top: auto">{dyn}</div></div></div>'''
    if st["id"] == "E":
        body = body.replace('grid-template-columns: minmax(0, 1fr) 720px; gap: 72px', 'grid-template-columns: minmax(0, 1fr) 680px; gap: 96px')
    return content(st, "12", "Creative and specs", head, body, "Screen sizes from the LUMO Dynamic Design System screen families · dates are sample", True, head_px=hp(st, 72))


# ------------------------------------------------------------------ POINTS OF INTEREST
def _km(a, b):
    R = 6371.0
    p1, p2 = math.radians(a["lat"]), math.radians(b["lat"])
    dp, dl = p2 - p1, math.radians(b["lng"] - a["lng"])
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * R * math.asin(math.sqrt(h))


def s_poi(st, D):
    head = "Every place that matters, and the screen nearest it."
    rows = []
    for m in D["markets"]:
        for p in m["context"]:
            s = min(m["screens"], key=lambda x: _km(p, x))
            rows.append((p["name"], m["market"], s["name"], _km(p, s)))
    rows.sort(key=lambda r: r[3])
    tbl = "".join(f'''<div style="display: grid; grid-template-columns: 40px minmax(0, 1fr) auto; column-gap: 14px; align-items: center; border-top: 1px solid {G200}; padding: 13px 0">
{badge(st, "plane" if "Airport" in p else "home" if False else "pin", 36)}<div><div style="font-size: 20px; font-weight: 600">{p}</div><div style="font-size: 16px; color: {G700}; margin-top: 2px">{s}</div></div><span style="{NUM}; font-size: 30px; {"color: " + st["acc"] if i == 0 else ""}">{k:.1f} km</span></div>''' for i, (p, mk, s, k) in enumerate(rows))
    m = D["markets"][0]
    r = 30 if st["id"] == "S" else (0 if st["id"] == "E" else 10)
    W, H = 1100, 660
    mp = f'<div style="width: {W}px; height: {H}px; border-radius: {r}px; overflow: hidden; flex: none">{market_map(st, m, W, H, title=False, ctx_labels=True)}</div>'
    body = f'''<div style="margin-top: 36px; flex: 1; min-height: 0; display: flex; gap: 56px; align-items: flex-end">{mp}
<div style="flex: 1; min-width: 0">{label("Points of interest · nearest screen", st)}<div style="margin-top: 12px">{tbl}</div></div></div>'''
    return content(st, "15", "Points of interest", head, body, "Distances in a straight line from Lumo site coordinates · points from the brief · map data © OpenStreetMap contributors", head_px=hp(st, 64))


# ------------------------------------------------------------------ HOW YOU BUY (share of time or direct impression buy)
HOURS = ["5 to 9", "9 to 12", "12 to 3", "3 to 6", "6 to 9", "9 to 12"]
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def s_buying(st, D):
    head = "Two ways to buy the same screens."
    ways = [("clock", "Share of time", "Your ad holds a fixed share of every loop, all day, for the whole flight.", "Simple, always on, priced per screen per week."),
            ("target", "Direct impression buy", "You buy impressions. They run in the hours and on the screens your audience is on the road.", "Time targeted, bought through the platforms your agency already uses.")]
    def wcard(ic, t, d, n, hot):
        inner = f'<div style="display: flex; align-items: center; gap: 16px">{badge(st, ic, 56)}<span style="font-size: 30px; font-weight: 600; letter-spacing: -0.02em">{t}</span></div><div style="font-size: 21px; line-height: 1.45; margin-top: 20px">{d}</div><div style="font-size: 18px; line-height: 1.4; color: {G700}; margin-top: 12px">{n}</div>'
        if st["id"] == "S":
            return f'<div style="border-radius: 30px; padding: 32px 36px; box-sizing: border-box; border: 1.5px solid {G200}">{inner}</div>'
        if st["id"] == "E":
            return f'<div style="border-top: 3px solid {INK}; padding-top: 22px">{inner}</div>'
        return card(st, inner, "28px 32px")
    cards = "".join(wcard(*w, False) for w in ways)
    cell_r = "999px" if st["id"] == "S" else ("0" if st["id"] == "E" else "6px")
    hdr = "".join(f'<div style="text-align: center">{label(h, st, size=11)}</div>' for h in HOURS)
    grid = f'<div style="display: grid; grid-template-columns: 64px repeat(6, minmax(0, 1fr)); gap: 8px; align-items: center"><div></div>{hdr}' + "".join(
        f'<div>{label(d, st, size=11)}</div>' + "".join(f'<div style="height: 46px; border-radius: {cell_r}; background: {G050}; border: 1px dashed {G200}; box-sizing: border-box"></div>' for _ in HOURS) for d in DAYS) + "</div>"
    body = f'''<div style="margin-top: 44px; flex: 1; min-height: 0; display: grid; grid-template-columns: 720px minmax(0, 1fr); gap: 72px">
<div style="display: grid; grid-template-rows: repeat(2, minmax(0, 1fr)); gap: 24px">{cards}</div>
<div style="display: flex; flex-direction: column">{label("When it plays · direct impression buy", st)}<div style="margin-top: 18px">{grid}</div>
<div style="margin-top: auto; display: flex; align-items: center; gap: 12px">{ico("clock", 20, G700)}<span style="font-size: 18px; color: {G700}">Template · the hours fill from the direct impression buy schedule, each in the brief's audience hours.</span></div></div></div>'''
    return content(st, "22", "How you buy", head, body, "Buying method is set on the brief pack · hours are a template until the schedule fills them", head_px=hp(st, 72))


# ------------------------------------------------------------------ ONE-PAGER (A4, every depth)
def s_onepager(st, D):
    W, H = 1240, 1754
    tiles = "".join(f'<div style="border-top: 1px solid {G200}; padding-top: 12px">{label(l, st, size=10)}<div style="font-size: 21px; font-weight: 600; margin-top: 8px">{v}</div><div style="font-size: 14px; color: {G700}; margin-top: 4px">{t}</div></div>' for l, v, t in D["tiles"])
    figs = "".join(f'<div>{label(l, st, size=10)}<div style="margin-top: 10px">{fig(v, 56, st["acc"] if i == 0 else None)}</div><div style="font-size: 14px; color: {G700}; margin-top: 6px">{n}</div></div>' for i, (l, v, n) in enumerate([("Reach", D["reach"], "adults 25+"), ("Frequency", D["freq"], "times each"), ("Impressions", D["imp"], "across the flight"), ("Net CPM", D["cpm"], "NZD ex GST")]))
    pr = "999px" if st["id"] == "S" else ("0" if st["id"] == "E" else "10px")
    pics = "".join(f'<div style="height: 360px; border-radius: {pr if st["id"] != "S" else "30px"}; {fbg(i, *c, 352, 360, z)}"></div>' for i, c, z in [(FM, (0.517, 0.37), 1.6), (AL, (0.277, 0.33), 1.7), (EP, (0.645, 0.30), 2.0)])
    from lps_data import SCREENS
    agg = {}
    for x in SCREENS:
        a = agg.setdefault(x["market"], [0, 0.0])
        a[0] += 1; a[1] += _n(x["net"])
    plan = "".join(f'<div style="display: grid; grid-template-columns: minmax(0, 1fr) 140px 160px; border-top: 1px solid {G200}; padding: 12px 0; align-items: baseline"><span style="font-size: 20px; font-weight: 600">{m}</span><span style="font-size: 18px; color: {G700}">{n} screens</span><span style="{NUM}; font-size: 24px; text-align: right">${v:,.0f}</span></div>' for m, (n, v) in agg.items())
    sec = lambda t: f'<div style="margin-top: 52px">{kicker(st, t)}</div>'
    mast = f'<div style="height: 3px; background: {INK}; margin-top: 18px"></div>' if st["id"] == "E" else ""
    ring = f'<div style="position: absolute; right: -420px; top: -300px; z-index: -1">{o_ring(st, 1000, 505, 0.45)}</div>' if st["id"] == "S" else ""
    title = " ".join(D["title_lines"])
    return f'''<div style="position: relative; z-index: 0; height: 100%; box-sizing: border-box; padding: 64px 72px 52px; display: flex; flex-direction: column">{ring}
<div style="display: flex; justify-content: space-between; align-items: center">{lockup(st, 26)}{label("One-page summary · " + D["client"], st, size=11)}</div>{mast}
<h1 style="margin: 48px 0 0; {st["head"]}; font-size: 84px; line-height: 0.98">{title}</h1>
<p style="margin: 22px 0 0; font-size: 22px; line-height: 1.45; color: {G700}">{D["argument"]}</p>
{sec("What we heard")}<div style="margin-top: 16px; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 20px">{tiles}</div>
{sec("The idea, on real Lumo screens")}<div style="margin-top: 16px; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px">{pics}</div>
<div style="font-size: 18px; line-height: 1.45; margin-top: 14px">{D["idea_line"]}</div>
{sec("Where the money goes")}<div style="margin-top: 12px">{plan}</div>
{sec("What it buys")}<div style="margin-top: 18px; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 20px">{figs}</div>
<div style="margin-top: auto; display: flex; align-items: center; gap: 14px; {"border-radius: 999px; padding: 18px 28px" if st["id"] == "S" else "border-radius: 10px; padding: 18px 24px" if st["id"] == "G" else "border-top: 3px solid " + INK + "; padding: 18px 0"}; background: {G050 if st["id"] != "E" else "transparent"}">{badge(st, "flag", 40)}<span style="font-size: 20px; font-weight: 600">{ASK}</span><span style="margin-left: auto; font-size: 16px; color: {G700}">Eight screens · {D["answer_dates"]} · {N["budget"]} net</span></div>
<div style="margin-top: 20px">{foot_row(st, "Sample brief · figures are the engine's sample until Lumo prices the schedule · illustrative ads", True)}</div></div>'''


# ================================================================== the library v1.3, renumbered in long-form deck order
from lps_v12 import TYPES as _T12
_F = {s: (b, nm, f) for _, s, b, nm, f in _T12}
_F.update({"cover-ask": ("open (answer)", "Cover with the ask", s_cover_ask), "territories": ("idea options", "Three territories", s_territories),
           "specs": ("creative", "Creative and specs", s_specs), "poi": ("where", "Points of interest", s_poi),
           "buying": ("how you buy", "How you buy", s_buying), "also": ("choice", "Also consider", s_also),
           "onepager": ("summary (A4)", "One-pager", s_onepager)})
ORDER = ["cover", "cover-ask", "agenda", "chapter", "heard", "statement", "insight", "shape", "idea", "territories", "triptych", "picture", "formats", "specs",
         "calendar", "where", "closeup", "poi", "close-to", "sites", "ranking", "audience", "split", "scale", "when", "weight", "buying", "buys", "options", "also",
         "proof", "quote", "measure", "summary", "next", "answer", "close"]
TYPES = [(f"{i + 1:02d}", s, *_F[s]) for i, s in enumerate(ORDER)] + [("A1", "schedule", *_F["schedule"]), ("A2", "onepager", *_F["onepager"])]
NEW = {"cover-ask", "territories", "specs", "poi", "buying", "also", "onepager"}
