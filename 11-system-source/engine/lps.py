"""LPS: Lumo Proposal System v1.0.
One library for the proposal engine's look: three styles, tokens, components, graph engine, diagram kit.
Every function returns an HTML string sized for a 1920 x 1080 slide. Slide templates live in lps_slides.py.
Rules this module keeps:
  - Geist family only: Geist for headlines, numbers and body, Geist Mono for labels, Geist Serif for Signal statements.
  - Numbers bold (700). Headlines semibold (600). Body regular (400).
  - One pink moment per slide. Photos and charts carry everything else in neutrals.
  - No CSS masks, blurs or shadows. Photo shades are baked into pixels by the engine (core.bake); CSS here for canvas.
"""
import math
import sys
sys.path.insert(0, '/home/claude/canvas')
from wm import wm

# ------------------------------------------------------------------ palette (LUMO Dynamic Design System v0.2)
INK, WHITE, NAVY = "#121315", "#FFFFFF", "#010628"
PINK, PURPLE, SOFT = "#DD078D", "#782B90", "#F5CBE4"
G050, G200, G400, G700, G900 = "#F5F5F5", "#E4E4E4", "#9E9E9E", "#4C4C4C", "#1B1B1B"
GRAD = {
    "rise": "radial-gradient(130% 160% at 50% 120%, #F5CBE4 0%, #DD078D 22%, #782B90 45%, #010628 72%)",
    "signal": "radial-gradient(60% 95% at 82% 50%, #DD078D 0%, #782B90 34%, #121315 74%)",
    "horizon": "linear-gradient(180deg, #010628 0%, #010628 46%, #782B90 70%, #DD078D 88%, #F5CBE4 100%)",
    "corner": "radial-gradient(120% 150% at 0% 100%, #F5CBE4 0%, #DD078D 20%, #782B90 42%, #010628 74%)",
}
SHADE_B = "linear-gradient(180deg, rgba(18,19,21,0) 38%, rgba(18,19,21,0.84) 100%)"
SHADE_T = "linear-gradient(0deg, rgba(18,19,21,0) 55%, rgba(18,19,21,0.72) 100%)"
SERIF_URL = "/_blob/86326593db52426f70207844bd9d9eef"

# ------------------------------------------------------------------ styles
STYLES = {
    "E": dict(id="E", name="Editorial", family="dark", bg=INK, fg=WHITE, mute=G400, rule="rgba(255,255,255,0.16)",
              panel=G900, acc=PINK, acc_text=SOFT, frame=10, card=10, wm=WHITE,
              head="font-family: Geist, sans-serif; font-weight: 600; letter-spacing: -0.045em",
              bar="rgba(255,255,255,0.24)", track="rgba(255,255,255,0.08)", axis="rgba(255,255,255,0.5)",
              use="Pitches and idea-led responses. Photography first."),
    "G": dict(id="G", name="Grid", family="grid", bg=WHITE, fg=INK, mute=G700, rule=G200,
              panel=G050, acc=PINK, acc_text=PINK, frame=10, card=10, wm=INK,
              head="font-family: Geist, sans-serif; font-weight: 600; letter-spacing: -0.04em",
              bar=G200, track=G050, axis=INK,
              use="Answers, bookings, renewals and number-led briefs."),
    "S": dict(id="S", name="Signal", family="dark", bg=NAVY, fg=WHITE, mute=G400, rule="rgba(255,255,255,0.14)",
              panel="#0B1036", acc=PINK, acc_text=SOFT, frame=999, card=30, wm=WHITE,
              head="font-family: 'Geist Serif', Georgia, serif; font-weight: 400; letter-spacing: -0.02em",
              bar="rgba(255,255,255,0.22)", track="rgba(255,255,255,0.07)", axis="rgba(255,255,255,0.5)",
              use="Brand-led pitches, partnerships and the argument. Gradient as light."),
}

# ------------------------------------------------------------------ type and space tokens
TYPE = {  # px at 1920 x 1080. Grid headlines run smaller and always one line; dark statements may run two.
    "display": {"E": 200, "G": 200, "S": 200},
    "statement": {"E": 104, "G": 72, "S": 108},
    "headline": {"E": 72, "G": 60, "S": 80},
    "title": 36, "body_l": 26, "body": 22, "note": 18, "label": 13,
}
NUMS = {"hero": 200, "xl": 160, "l": 120, "m": 88, "s": 56, "xs": 40}
SPACE = [8, 16, 24, 40, 64, 96, 152]
MARGIN = dict(x=96, top=72, bottom=56)
GRID12 = "display: grid; grid-template-columns: repeat(12, minmax(0, 1fr)); column-gap: 24px"
MONO = "font-family: 'Geist Mono', monospace; font-weight: 500; letter-spacing: 0.14em; text-transform: uppercase"
NUM = "font-family: Geist, sans-serif; font-weight: 700; letter-spacing: -0.05em; font-feature-settings: 'tnum' 1"


# ------------------------------------------------------------------ skins (co-brand)
# Client colour replaces Lumo pink as the one moment. Grounds stay neutral in Editorial and Grid.
# Signal takes the client's dark ground and builds its light from the client's colours.
LUMO_SKIN = dict(id="lumo", client=None, acc_light=PINK, acc_dark=PINK, text_dark=SOFT, tint=SOFT, dark_bg=NAVY,
                 g_cover=GRAD["horizon"], g_chapter=GRAD["corner"], g_glow=GRAD["rise"], g_signal=GRAD["signal"], g_close=GRAD["rise"])


def _grads(dark, mid, hi, glow):
    return dict(g_cover=f"linear-gradient(180deg, {dark} 0%, {dark} 46%, {mid} 74%, {hi} 100%)",
                g_chapter=f"radial-gradient(120% 150% at 0% 100%, {glow} 0%, {hi} 20%, {mid} 44%, {dark} 74%)",
                g_glow=f"radial-gradient(130% 160% at 50% 120%, {glow} 0%, {hi} 22%, {mid} 46%, {dark} 72%)",
                g_signal=f"radial-gradient(60% 95% at 82% 50%, {hi} 0%, {mid} 36%, {dark} 74%)",
                g_close=f"radial-gradient(130% 160% at 50% 120%, {glow} 0%, {hi} 22%, {mid} 46%, {dark} 72%)")


SKINS = {
    "lumo": LUMO_SKIN,
    "airnz": dict(id="airnz", client="Air New Zealand", logo_light="/_blob/9b055eb0aa470c0a6fb693cbe9db7eff", logo_dark="/_blob/157def3c9650229466b66c9083ae2fdb", ratio=5.2, scale=0.9,
                  acc_light="#008392", acc_dark="#0A93A3", text_dark="#5FC3CE", tint="#EBF5F6", dark_bg="#000000", **_grads("#000000", "#01343A", "#0A93A3", "#7FD3DC")),
    "z": dict(id="z", client="Z Energy", logo_light="/_blob/28daf5311fca195cc8321190a8db739d", logo_dark="/_blob/28daf5311fca195cc8321190a8db739d", ratio=1.0, scale=1.55,
              acc_light="#1E196A", acc_dark="#F26522", text_dark="#F89C14", tint="#FEF3ED", dark_bg="#1E196A", **_grads("#1E196A", "#B0401E", "#F26522", "#F89C14")),
    "whittakers": dict(id="whittakers", client="Whittaker's", logo_light="/_blob/52da6e1a9892e4081a46d13ebd10161d", logo_dark="/_blob/96dd76e79077f4835e745cd5c52b4a54", ratio=2.66, scale=1.45,
                       acc_light="#51301C", acc_dark="#CFAA70", text_dark="#E2C795", tint="#F8F1E6", dark_bg="#140603", page="#FEFAF1", page_panel="#F8F1E6",
                       **_grads("#140603", "#51301C", "#CFAA70", "#F5EDDC")),
    "onenz": dict(id="onenz", client="One NZ", logo_light="/_blob/a6069673061add6a11bcfa78449c5f85", logo_dark="/_blob/30368ed31ed4f1a569ff56449030c97c", ratio=3.85, scale=1.2,
                  acc_light="#0A7A45", acc_dark="#20E0A0", text_dark="#7FF0C8", tint="#EAF5EE", dark_bg="#011B12", **_grads("#011B12", "#0A5C35", "#0A7A45", "#20E0A0")),
}


def style(sid, skin_id="lumo", ground=None):
    """A style dressed in a skin. Every component reads st["acc"], st["acc_text"], st["tint"] and the gradients.
    ground="light" puts Editorial or Signal on a white page for data, maps and tables: same voice, light page."""
    st = dict(STYLES[sid]); sk = SKINS[skin_id]
    if ground == "light" and st["family"] == "dark":
        g = STYLES["G"]
        voice = {k: st[k] for k in ("id", "name", "head", "frame", "card")}
        st = dict(g); st.update(voice)
        st["light"] = True
        if sid == "S":
            st["kbar"] = True
    st["skin"] = sk
    dark = st["family"] == "dark"
    st["acc"] = sk["acc_dark"] if dark else sk["acc_light"]
    st["acc_text"] = sk["text_dark"] if dark else sk["acc_light"]
    st["tint"] = sk["tint"]
    for k in ("g_cover", "g_chapter", "g_glow", "g_signal", "g_close"):
        st[k] = sk[k]
    if sid == "S" and not st.get("light"):
        st["bg"] = sk["dark_bg"]
        if skin_id != "lumo":
            st["panel"] = "rgba(255,255,255,0.06)"
    if (sid == "G" or st.get("light")) and sk.get("page"):
        st["bg"], st["panel"] = sk["page"], sk["page_panel"]
    return st


def lockup(st, h=28, fill=None, on=None):
    """Lumo wordmark alone, or Lumo | client when a skin is on. The client logo is the client's own file."""
    on = on or ("dark" if st["family"] == "dark" else "light")
    f = fill or (WHITE if on == "dark" else INK)
    sk = st.get("skin") or LUMO_SKIN
    if not sk.get("client"):
        return wm(f, h)
    lh = round(h * sk["scale"])
    logo = sk["logo_dark"] if on == "dark" else sk["logo_light"]
    rule = "rgba(255,255,255,0.45)" if on == "dark" else "rgba(18,19,21,0.3)"
    return f'<div style="display: inline-flex; align-items: center; gap: {round(h * 0.75)}px">{wm(f, h)}<span style="width: 1.5px; height: {round(h * 1.5)}px; background: {rule}"></span><img src="{logo}" alt="{sk["client"]}" style="height: {lh}px; width: {round(lh * sk["ratio"])}px; display: block; object-fit: contain"></div>'


def page(title, body, st, w=1920, h=1080, bg=None):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600;700&family=Geist+Mono:wght@500&display=swap" rel="stylesheet">
<style>
@font-face{{font-family:'Geist Serif';src:url('{SERIF_URL}') format('woff2');font-weight:400;font-style:normal;font-display:swap}}
body{{margin:0}}
a{{color:#4C4C4C}}a:hover{{color:#121315}}
</style>
</helmet>
<div data-frame style="width: {w}px; height: {h}px; box-sizing: border-box; position: relative; overflow: hidden; background: {bg or st['bg']}; color: {st['fg']}; font-family: Geist, system-ui, sans-serif">
{body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
  renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''


# ================================================================== COMPONENTS
def label(text, st=None, color=None, size=13, extra=""):
    c = color or (st["mute"] if st else G700)
    return f'<span style="{MONO}; font-size: {size}px; color: {c}{extra}">{text}</span>'


def kicker(st, text):
    """Section label above a headline. Grid: 2px ink rule over a pink label. Dark: soft-pink label.
    Editorial on light: a solid accent block and an ink label, set like a magazine section marker."""
    if st.get("light") and st["id"] == "E":
        return f'<div style="display: flex; align-items: center; gap: 14px"><span style="width: 14px; height: 14px; background: {st["acc"]}; flex: none"></span><span style="{MONO}; font-size: 13px; color: {INK}">{text}</span></div>'
    if st.get("kbar"):
        return f'<div><div style="width: 120px; height: 4px; border-radius: 2px; background: linear-gradient(90deg, {st["skin"]["dark_bg"] if st["skin"]["id"] != "lumo" else PURPLE}, {st["acc"]})"></div><div style="margin-top: 16px; {MONO}; font-size: 13px; color: {st["acc"]}">{text}</div></div>'
    if st["family"] == "grid":
        return f'<div style="border-top: 2px solid {INK}; padding-top: 18px; {MONO}; font-size: 13px; color: {st["acc"]}">{text}</div>'
    return f'<div style="{MONO}; font-size: 13px; color: {st["acc_text"]}">{text}</div>'


def headline(st, text, role="headline", size=None, width=None, color=None, lh=None):
    px = size or TYPE[role][st["id"]]
    l = lh or (0.98 if px >= 100 else 1.04)
    w = f"; max-width: {width}px" if width else ""
    return f'<h1 style="margin: 0; {st["head"]}; font-size: {px}px; line-height: {l}; color: {color or st["fg"]}{w}">{text}</h1>'


def fig(value, size="m", color=None, extra=""):
    px = NUMS.get(size, size) if isinstance(size, str) else size
    c = f"; color: {color}" if color else ""
    return f'<div style="{NUM}; font-size: {px}px; line-height: 0.95{c}{extra}">{value}</div>'


def figure(st, value, note, size="m", accent=False, lab=None, rule=True, top_rule=None):
    """Figure component: optional label, number, one-line note. The workhorse of every data slide."""
    tr = top_rule or (f"2px solid {INK}" if st["family"] == "grid" else f"1px solid {st['rule']}")
    lb = f'<div style="margin-bottom: 20px">{label(lab, st)}</div>' if lab else ""
    return f'''<div style="{"border-top: " + tr + "; padding-top: 20px" if rule else ""}">{lb}{fig(value, size, st["acc"] if accent else None)}<div style="font-size: 20px; line-height: 1.4; color: {st["mute"]}; margin-top: 14px">{note}</div></div>'''


def tag(text, dark=True):
    bg, fg = (INK, WHITE) if dark else (WHITE, INK)
    return f'<span style="{MONO}; font-size: 12px; color: {fg}; background: {bg}; border-radius: 999px; padding: 8px 14px 7px; white-space: nowrap">{text}</span>'


def sample_chip(st=None):
    return f'<span style="{MONO}; font-size: 11px; color: {INK}; background: {st["tint"] if st else SOFT}; border-radius: 999px; padding: 6px 12px 5px; white-space: nowrap">Sample</span>'


def head_row(st, deck, n=None, fill=None):
    deck = st.get("deck", deck)
    right = f"{deck} · {n}" if n else deck
    return f'<div style="display: flex; justify-content: space-between; align-items: center">{lockup(st, 28, fill)}{label(right, st)}</div>'


def foot_row(st, src, sample=False, mute=None, rule=None):
    return f'''<div style="border-top: 1px solid {rule or st["rule"]}; padding-top: 18px; display: flex; justify-content: space-between; align-items: center; gap: 24px"><span style="{MONO}; font-size: 12px; letter-spacing: 0.1em; color: {mute or st["mute"]}">{src}</span>{sample_chip(st) if sample else ""}</div>'''


def photo(src, alt, style="", pos="50% 50%"):
    return f'<img src="{src}" alt="{alt}" style="display: block; object-fit: cover; object-position: {pos}; {style}">'


def frame_photo(st, src, alt, w, h, pos="50% 50%", pill=None):
    """Framed photo. Signal frames in the O (pill) when the box is wide enough to read as one; else 30px."""
    r = st["frame"]
    if r == 999 and not (pill or w / max(h, 1) >= 1.6):
        r = 30
    return f'<div style="width: {w}px; height: {h}px; border-radius: {r}px; overflow: hidden; flex: none">{photo(src, alt, "width: 100%; height: 100%", pos)}</div>'


def card(st, inner, pad="28px 32px", accent=False, fill=None):
    bg = fill or st["panel"]
    bd = f"border: 2px solid {st["acc"]}" if accent and st["family"] != "grid" else ""
    top = f"border-top: 4px solid {st["acc"]}" if accent and st["family"] == "grid" else ""
    rad = f"0 0 {st['card']}px {st['card']}px" if top else f"{st['card']}px"
    return f'<div style="background: {bg}; border-radius: {rad}; padding: {pad}; box-sizing: border-box; {bd}; {top}">{inner}</div>'


def tile(st, lab, value, note):
    return card(st, f'{label(lab, st, size=12)}<div style="font-size: 30px; font-weight: 600; letter-spacing: -0.02em; margin-top: 16px; color: {st["fg"]}">{value}</div><div style="font-size: 18px; line-height: 1.4; color: {st["mute"]}; margin-top: 8px">{note}</div>')


def row_kv(st, k, v, big=False):
    vs = f"font-size: 40px; {NUM}" if big else "font-size: 24px; font-weight: 600"
    return f'<div style="border-top: 1px solid {st["rule"]}; padding: 16px 0; display: flex; justify-content: space-between; align-items: baseline; gap: 24px">{label(k, st, size=12)}<span style="{vs}; text-align: right">{v}</span></div>'


def device_board(st, title, rows, sub="", size=1.0):
    """The idea's device: a departures board. Generic: any list of (destination, status). One status runs pink."""
    bg = G900 if st["family"] == "dark" else INK
    r = "".join(
        f'<div style="display: flex; justify-content: space-between; padding: {int(18*size)}px 0; border-top: 1px solid rgba(255,255,255,0.12)"><span style="{MONO}; font-size: {int(26*size)}px; letter-spacing: 0.08em; color: {WHITE}">{a}</span><span style="{MONO}; font-size: {int(26*size)}px; letter-spacing: 0.08em; color: {st["acc"] if b in ("BOARDING", "LANDED") else G400}">{b}</span></div>'
        for a, b in rows)
    rad = 30 if st["id"] == "S" else 10
    return f'''<div style="background: {bg}; border-radius: {rad}px; padding: {int(36*size)}px {int(40*size)}px {int(28*size)}px; box-sizing: border-box">
<div style="display: flex; justify-content: space-between; align-items: baseline; padding-bottom: {int(16*size)}px; gap: 16px"><span style="font-size: {int(30*size)}px; font-weight: 600; letter-spacing: -0.02em; color: {WHITE}">{title}</span>{label(sub, None, G400, int(14*size))}</div>{r}</div>'''


# ================================================================== GRAPH ENGINE
def _c(st):
    dark = st["family"] == "dark"
    return dict(txt=WHITE if dark else INK, mute=G400 if dark else G700, bar=st["bar"], track=st["track"], axis=st["axis"], rule=st["rule"])


def _svg(W, H, inner, aria):
    return f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{aria}" style="display: block; overflow: visible">{inner}</svg>'


def _t(x, y, s, size, c, w=500, anchor="start", mono=False, ls=None):
    fam = "Geist Mono" if mono else "Geist"
    l = f' letter-spacing="{ls}"' if ls is not None else (' letter-spacing="2"' if mono else "")
    s = s.upper() if mono else s
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-family="{fam}" font-weight="{w}" font-size="{size}"{l} fill="{c}">{s}</text>'


def chart_columns(st, rows, W=1728, H=500, hot=None, money=True, sub_label="", sub_key=None):
    """Column series. rows: [(label, value, phase, sub_value)]. A zero value draws a 'Dark' marker."""
    c = _c(st)
    n, gap = len(rows), 24
    bw = (W - gap * (n - 1)) / n
    top, base = 64, H - (150 if sub_key else 100)
    mx = max(r[1] for r in rows) or 1
    o = []
    for i, (lab, v, ph, sv) in enumerate(rows):
        x = i * (bw + gap)
        h = (base - top) * v / mx
        is_hot = i == hot
        if v:
            o.append(f'<rect x="{x:.1f}" y="{base - h:.1f}" width="{bw:.1f}" height="{h:.1f}" rx="6" fill="{st["acc"] if is_hot else c["bar"]}"/>')
            o.append(_t(x + 20, base - h - 18, f"${v:,}" if money else f"{v:,}", 34, c["txt"], 700, ls=-1.2))
        else:
            o.append(f'<rect x="{x:.1f}" y="{base - 6}" width="{bw:.1f}" height="6" rx="3" fill="{c["bar"]}"/>')
            o.append(_t(x + 20, base - 26, "Dark", 15, c["mute"], mono=True))
        o.append(_t(x, base + 44, lab, 22, c["txt"], 600))
        o.append(_t(x, base + 74, ph, 14, st["acc"] if is_hot else c["mute"], mono=True))
        if sub_key:
            o.append(_t(x, base + 140, str(sv), 40, c["txt"], 700, ls=-1.6))
    o.append(f'<line x1="0" y1="{base}" x2="{W}" y2="{base}" stroke="{c["axis"]}" stroke-width="1.5"/>')
    if sub_key:
        o.append(f'<line x1="0" y1="{base + 96}" x2="{W}" y2="{base + 96}" stroke="{c["rule"]}" stroke-width="1"/>')
    return _svg(W, H, "".join(o), "Column chart")


def chart_periods(st, rows, W=1728, H=520, hot=0):
    """Period columns against a normal line. rows: [(label, value, basis)]. Value 100 = normal."""
    c = _c(st)
    n, gap = len(rows), 24
    cw = (W - gap * (n - 1)) / n
    base, top = H - 110, 120
    sc = (base - top) / max(110, max(r[1] for r in rows))
    o = []
    hot_fill = st["tint"] if st["family"] == "grid" else st["acc"]
    for i, (lab, v, basis) in enumerate(rows):
        x = i * (cw + gap)
        h = v * sc
        fill = hot_fill if i == hot else (G050 if st["family"] == "grid" else c["track"].replace("0.08", "0.12").replace("0.07", "0.12"))
        o.append(f'<rect x="{x:.1f}" y="{base - h:.1f}" width="{cw:.1f}" height="{h:.1f}" rx="10" fill="{fill}"/>')
        numc = INK if st["family"] == "grid" else WHITE
        o.append(_t(x + 28, base - h + 78 if h > 110 else base - h - 16, str(v), 72, numc if h > 110 else c["txt"], 700, ls=-3.5))
        o.append(_t(x, base + 40, lab, 22, c["txt"], 600))
        o.append(_t(x, base + 70, basis, 13, c["mute"], mono=True, ls=1.8))
    y100 = base - 100 * sc
    o.append(f'<line x1="0" y1="{y100:.1f}" x2="{W}" y2="{y100:.1f}" stroke="{c["mute"]}" stroke-width="1.5" stroke-dasharray="3 8"/>')
    o.append(_t(W, y100 - 12, "Normal = 100", 13, c["mute"], anchor="end", mono=True, ls=1.8))
    o.append(f'<line x1="0" y1="{base}" x2="{W}" y2="{base}" stroke="{c["axis"]}" stroke-width="1.5"/>')
    return _svg(W, H, "".join(o), "Period chart")


def chart_ranked(st, rows, W=800, row_h=56, hot=None, unit="", ref=None, ref_label=""):
    """Ranked horizontal bars. rows: [(label, value)] sorted high to low. Optional reference line (e.g. 100 = average)."""
    c = _c(st)
    lw, vw = 250, 90
    bw = W - lw - vw
    mx = max(v for _, v in rows)
    o = []
    for i, (lab, v) in enumerate(rows):
        y = i * row_h
        w = bw * v / mx
        is_hot = i == hot
        o.append(_t(0, y + row_h / 2 + 7, lab, 20, c["txt"], 600 if is_hot else 500))
        o.append(f'<rect x="{lw}" y="{y + 12}" width="{bw}" height="{row_h - 24}" rx="4" fill="{c["track"]}"/>')
        o.append(f'<rect x="{lw}" y="{y + 12}" width="{w:.1f}" height="{row_h - 24}" rx="4" fill="{st["acc"] if is_hot else (c["bar"] if st["family"] == "dark" else G400)}"/>')
        o.append(_t(W, y + row_h / 2 + 9, (f"{v:,}" if isinstance(v, int) and v >= 1000 else f"{v}") + unit, 26, st["acc"] if is_hot else c["txt"], 700, anchor="end", ls=-0.8))
    if ref:
        rx = lw + bw * ref / mx
        H = len(rows) * row_h
        o.append(f'<line x1="{rx:.1f}" y1="0" x2="{rx:.1f}" y2="{H}" stroke="{c["axis"]}" stroke-width="1.5" stroke-dasharray="3 6"/>')
        o.append(_t(rx + 8, H + 24, ref_label, 12, c["mute"], mono=True, ls=1.6))
    return _svg(W, len(rows) * row_h + (30 if ref else 0), "".join(o), "Ranked bars")


def chart_split(st, parts, W=800, H=150, hot=0, unit=""):
    """One stacked bar split into parts: [(label, value, display)]. Hot part pink, the rest stepped neutrals."""
    c = _c(st)
    tot = sum(p[1] for p in parts)
    x, o = 0, []
    shades = ([INK, G700, G400] if st["family"] == "grid" else ["rgba(255,255,255,0.55)", "rgba(255,255,255,0.32)", "rgba(255,255,255,0.18)"])
    for i, (lab, v, disp) in enumerate(parts):
        w = W * v / tot
        fill = st["acc"] if i == hot else shades[min(i, len(shades) - 1)]
        o.append(f'<rect x="{x + (2 if i else 0):.1f}" y="0" width="{w - (2 if i else 0):.1f}" height="56" rx="4" fill="{fill}"/>')
        o.append(_t(x + (2 if i else 0), 96, disp, 30, st["acc"] if i == hot else c["txt"], 700, ls=-1))
        o.append(_t(x + (2 if i else 0), 128, lab, 13, c["mute"], mono=True, ls=1.6))
        x += w
    return _svg(W, H, "".join(o), "Split bar")


def chart_range(st, lo, hi, mark, W=800, unit="%", lo_lab="", hi_lab="", mark_lab=""):
    """Range on a 0 to 100 scale with one marker: e.g. share of audience across screens, plan total marked."""
    c = _c(st)
    sx = lambda v: W * v / 100
    o = [f'<rect x="0" y="40" width="{W}" height="12" rx="6" fill="{c["track"]}"/>',
         f'<rect x="{sx(lo):.1f}" y="34" width="{sx(hi) - sx(lo):.1f}" height="24" rx="12" fill="{c["bar"] if st["family"] == "dark" else G400}"/>',
         f'<circle cx="{sx(mark):.1f}" cy="46" r="16" fill="{st["acc"]}"/>']
    o.append(_t(sx(mark), 18, f"{mark}{unit}", 26, st["acc"], 700, anchor="middle", ls=-0.8))
    o.append(_t(sx(lo), 92, f"{lo}{unit}", 22, c["txt"], 700, anchor="end"))
    o.append(_t(sx(hi), 92, f"{hi}{unit}", 22, c["txt"], 700))
    o.append(_t(0, 130, "0", 13, c["mute"], mono=True))
    o.append(_t(W, 130, "100", 13, c["mute"], anchor="end", mono=True))
    if mark_lab:
        o.append(_t(sx(mark), 130, mark_lab, 13, c["mute"], anchor="middle", mono=True, ls=1.6))
    return _svg(W, 140, "".join(o), "Range")


def chart_picto(st, total, hot, cols=21, cell=30, gap=10, W=None):
    """Pictogram: one dot per unit, the plan's units in pink. e.g. 8 of 105 screens."""
    c = _c(st)
    o = []
    for i in range(total):
        r, k = divmod(i, cols)
        fill = st["acc"] if i < hot else (c["bar"] if st["family"] == "dark" else G200)
        o.append(f'<rect x="{k * (cell + gap)}" y="{r * (cell + gap)}" width="{cell}" height="{cell}" rx="{cell / 2}" fill="{fill}"/>')
    rows = math.ceil(total / cols)
    return _svg(cols * (cell + gap) - gap, rows * (cell + gap) - gap, "".join(o), f"{hot} of {total}")


def chart_delta(st, a_lab, b_lab, a_val, b_val, a_disp, b_disp, W=1000):
    """Two bars, before and after (contracted vs delivered). The gap is the story, set in pink."""
    c = _c(st)
    mx = max(a_val, b_val)
    lw = 240
    bw = W - lw
    wa, wb = bw * a_val / mx, bw * b_val / mx
    o = [_t(0, 50, a_lab, 20, c["txt"], 600), f'<rect x="{lw}" y="20" width="{wa:.1f}" height="44" rx="4" fill="{c["bar"] if st["family"] == "dark" else G400}"/>',
         _t(lw + wa - 16, 52, a_disp, 24, c["txt"] if st["family"] == "dark" else INK, 700, anchor="end"),
         _t(0, 130, b_lab, 20, c["txt"], 600), f'<rect x="{lw}" y="100" width="{wb:.1f}" height="44" rx="4" fill="{c["txt"]}"/>',
         _t(lw + wb - 16, 132, b_disp, 24, INK if st["family"] == "dark" else WHITE, 700, anchor="end"),
         f'<rect x="{lw + wa:.1f}" y="100" width="{wb - wa:.1f}" height="44" rx="0" fill="{st["acc"]}"/>',
         f'<line x1="{lw + wa:.1f}" y1="10" x2="{lw + wa:.1f}" y2="160" stroke="{c["mute"]}" stroke-width="1.5" stroke-dasharray="3 6"/>']
    return _svg(W, 170, "".join(o), "Delta bars")


# ================================================================== DIAGRAM KIT
def diag_distance(st, a, b, note, W=860):
    c = _c(st)
    line = INK if st["family"] == "grid" else "rgba(255,255,255,0.5)"
    o = [f'<circle cx="24" cy="100" r="24" fill="{st["acc"]}"/>',
         f'<line x1="60" y1="100" x2="{W - 60}" y2="100" stroke="{line}" stroke-width="2.5" stroke-dasharray="2 10" stroke-linecap="round"/>',
         f'<rect x="{W - 48}" y="76" width="48" height="48" rx="10" fill="none" stroke="{c["txt"]}" stroke-width="2.5"/>',
         _t(0, 170, a, 24, c["txt"], 600), _t(W, 170, b, 24, c["txt"], 600, anchor="end"),
         _t(W / 2, 72, note, 15, c["mute"], anchor="middle", mono=True)]
    return _svg(W, 200, "".join(o), f"{a} to {b}")


def diag_phases(st, phases, W=1728, start="2026-11-29", end="2027-01-09", marks=()):
    """Flight timeline: phases as bands, off phases hatched, dated marks (go-live, moments) as pins."""
    import datetime as dt
    c = _c(st)
    d0, d1 = dt.date.fromisoformat(start), dt.date.fromisoformat(end)
    span = (d1 - d0).days + 1
    sx = lambda d: W * ((dt.date.fromisoformat(d) - d0).days) / span
    o = []
    for name, s, e, on, why in phases:
        x0, x1 = sx(s), sx(e) + W / span
        fill = (c["bar"] if st["family"] == "dark" else G200) if on else "none"
        stroke = "" if on else f' stroke="{c["mute"]}" stroke-width="1.5" stroke-dasharray="4 6"'
        o.append(f'<rect x="{x0 + 2:.1f}" y="120" width="{x1 - x0 - 4:.1f}" height="96" rx="8" fill="{fill}"{stroke}/>')
        o.append(_t(x0 + 16, 160, name, 22, c["txt"], 600))
        o.append(_t(x0 + 16, 192, why if on else "Dark", 13, c["mute"], mono=True, ls=1.6))
    for i, (d, lab, hot) in enumerate(marks):
        x = sx(d)
        o.append(f'<line x1="{x:.1f}" y1="40" x2="{x:.1f}" y2="120" stroke="{st["acc"] if hot else c["axis"]}" stroke-width="2"/>')
        o.append(f'<circle cx="{x:.1f}" cy="40" r="7" fill="{st["acc"] if hot else c["txt"]}"/>')
        o.append(_t(x + 14, 46, lab, 13, st["acc"] if hot else c["txt"], mono=True, ls=1.6))
    # month ticks
    for d, lab in [("2026-12-01", "1 Dec"), ("2027-01-01", "1 Jan")]:
        x = sx(d)
        o.append(f'<line x1="{x:.1f}" y1="226" x2="{x:.1f}" y2="246" stroke="{c["mute"]}" stroke-width="1.5"/>')
        o.append(_t(x + 8, 244, lab, 13, c["mute"], mono=True))
    o.append(_t(0, 244, "29 Nov", 13, c["mute"], mono=True))
    o.append(_t(W, 244, "9 Jan", 13, c["mute"], anchor="end", mono=True))
    return _svg(W, 260, "".join(o), "Flight timeline")


def diag_flow(st, steps, W=1728, hot=None):
    """Process flow: dated steps left to right. steps: [(title, when, note)]."""
    c = _c(st)
    n = len(steps)
    gap = 40
    bw = (W - gap * (n - 1)) / n
    o = []
    for i, (t, when, note) in enumerate(steps):
        x = i * (bw + gap)
        is_hot = i == hot
        stroke = st["acc"] if is_hot else c["axis"]
        o.append(f'<rect x="{x:.1f}" y="0" width="{bw:.1f}" height="150" rx="{14 if st["id"] != "S" else 75}" fill="none" stroke="{stroke}" stroke-width="{2.5 if is_hot else 1.5}"/>')
        o.append(_t(x + 28, 52, when, 13, st["acc"] if is_hot else c["mute"], mono=True))
        o.append(_t(x + 28, 94, t, 26, c["txt"], 600))
        o.append(_t(x + 28, 124, note, 16, c["mute"]))
        if i < n - 1:
            ax = x + bw + 8
            o.append(f'<path d="M{ax:.1f} 75 h{gap - 16} m-8 -7 l8 7 l-8 7" fill="none" stroke="{c["mute"]}" stroke-width="2"/>')
    return _svg(W, 150, "".join(o), "Process flow")


def diag_markets(st, markets, W=1728, H=640, lead=None):
    """Schematic map mosaic: no tiles, true positions. Lead market (most screens) gets the big panel.
    markets: [{market, screens:[{name, lat, lng}], context:[{name, lat, lng}]}]"""
    c = _c(st)
    ms = sorted(markets, key=lambda m: -len(m["screens"]))
    panels = [(0, 0, W * 0.58, H)] + [(W * 0.58 + 24, i * (H / 2 + 12), W * 0.42 - 24, H / 2 - 12) for i in range(2)]
    out = []
    for (px, py, pw, ph), m in zip(panels, ms):
        pts = m["screens"] + m["context"]
        lat0 = sum(p["lat"] for p in pts) / len(pts)
        kx = 111.32 * math.cos(math.radians(lat0))
        xs = [p["lng"] * kx for p in pts]
        ys = [-p["lat"] * 110.57 for p in pts]
        pad_l, pad_r, pad_t, pad_b = 48, 200, 84, 70
        sx = (pw - pad_l - pad_r) / max(max(xs) - min(xs), 0.5)
        sy = (ph - pad_t - pad_b) / max(max(ys) - min(ys), 0.5)
        s = min(sx, sy)
        ox = px + pad_l + ((pw - pad_l - pad_r) - (max(xs) - min(xs)) * s) / 2
        oy = py + pad_t + ((ph - pad_t - pad_b) - (max(ys) - min(ys)) * s) / 2
        P = lambda p: (ox + (p["lng"] * kx - min(xs)) * s, oy + (-p["lat"] * 110.57 - min(ys)) * s)
        rad = 30 if st["id"] == "S" else 10
        out.append(f'<rect x="{px:.1f}" y="{py:.1f}" width="{pw:.1f}" height="{ph:.1f}" rx="{rad}" fill="{st["panel"]}"/>')
        out.append(_t(px + 32, py + 48, m["market"], 28, c["txt"], 600, ls=-0.6))
        n = len(m["screens"])
        out.append(_t(px + pw - 32, py + 46, f'{n} screen{"s" if n != 1 else ""}', 13, st["acc"] if m is ms[0] else c["mute"], anchor="end", mono=True))
        # scale bar
        for km in (1, 2, 5, 10, 20):
            if km * s >= 90:
                break
        out.append(f'<line x1="{px + 32}" y1="{py + ph - 30}" x2="{px + 32 + km * s:.1f}" y2="{py + ph - 30}" stroke="{c["mute"]}" stroke-width="2"/>')
        out.append(_t(px + 40 + km * s, py + ph - 25, f"{km} km", 12, c["mute"], mono=True))
        placed = []

        def place(x, y, text, size, r):
            w, h = len(text) * size * 0.56, size * 1.2
            for dx, dy, anc in [(r + 10, size * 0.35, "start"), (-(r + 10), size * 0.35, "end"), (r + 6, -(r + 8), "start"), (r + 6, r + size + 4, "start"), (-(r + 6), -(r + 8), "end"), (-(r + 6), r + size + 4, "end")]:
                bx = x + dx if anc == "start" else x + dx - w
                box = (bx, y + dy - size, bx + w, y + dy - size + h)
                if box[0] < px + 8 or box[2] > px + pw - 8:
                    continue
                if not any(not (box[2] < b[0] or box[0] > b[2] or box[3] < b[1] or box[1] > b[3]) for b in placed):
                    placed.append(box)
                    return x + dx, y + dy, anc
            return x + r + 10, y + size * 0.35, "start"

        for p in m["context"]:
            x, y = P(p)
            placed.append((x - 10, y - 10, x + 10, y + 10))
        seen = {}
        for p in m["screens"]:
            x, y = P(p)
            placed.append((x - 12, y - 12, x + 12, y + 12))
        for p in m["context"]:
            x, y = P(p)
            out.append(f'<rect x="{x - 9:.1f}" y="{y - 9:.1f}" width="18" height="18" rx="4" fill="none" stroke="{c["txt"]}" stroke-width="2"/>')
            lx, ly, anc = place(x, y, p["name"], 15, 10)
            out.append(_t(lx, ly, p["name"], 15, c["mute"], 500, anchor=anc))
        for p in m["screens"]:
            key = (round(p["lat"], 3), round(p["lng"], 3))
            seen.setdefault(key, []).append(p)
        for j, (key, grp) in enumerate(seen.items()):
            x, y = P(grp[0])
            name = grp[0]["name"] if len(grp) == 1 else grp[0]["name"].rsplit(" ", 1)[0] + " In and Out"
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="{st["acc"]}"/>')
            if len(grp) > 1:
                out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="18" fill="none" stroke="{st["acc"]}" stroke-width="2"/>')
            lx, ly, anc = place(x, y, name, 18, 14 if len(grp) == 1 else 20)
            out.append(_t(lx, ly, name, 18, c["txt"], 600, anchor=anc))
    return _svg(W, H, "".join(out), "Screens by market")
