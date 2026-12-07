"""LPS slide templates. One function per slide type, each taking (st, D) and returning the slide body.
Dark family (Editorial, Signal) shares compositions and swaps tokens; Grid has its own compositions.
TYPES maps slide type -> (number, beat, name, function). This is the table the engine wires to."""
from lps import *
from lps_data import D, SRC, N, DECK, ROAD, ROAD2, HOME, POS

X, T, B = MARGIN["x"], MARGIN["top"], MARGIN["bottom"]


# Composition: where the body sits in the free space under the headline, as the share of that space above it.
# None keeps the template's own anchoring. Small numbers pull the body up toward its headline.
KICK_POS = {"What it buys": {"G": 0.5, "S": 0.5}, "Your choice": 0.4, "When": 0.5, "Scale": 0.5, "Where the money goes": 0.5,
            "Also consider": 0.45, "Why these screens": 0.5, "Appendix · schedule": 0.45, "Summary": {"E": 0.45}, "The proposal in one argument": {"E": 0.45},
            "We noticed": {"E": 0.45, "S": 0.4}, "We heard": {"S": 0.35}, "Measurement and add-ons": {"E": 0.4}}


def content(st, n, kick, head, body, src, sample=False, role="headline", head_w=None, head_px=None, right=None):
    """The content frame every non-bleed slide uses: header, kicker, headline, body (fills), footer."""
    pos = KICK_POS.get(kick)
    if isinstance(pos, dict):
        pos = pos.get(st["id"])
    if pos is not None:
        body = f'<div style="flex: {pos}"></div>{body}<div style="flex: {1 - pos:.2f}"></div>' 
    gap = 56 if st["family"] == "grid" else 80
    hd = headline(st, head, role, head_px, head_w)
    if right:
        hd = f'<div style="display: flex; justify-content: space-between; align-items: flex-end; gap: 64px">{hd}<div style="flex: none">{right}</div></div>'
    mast, motif = "", ""
    if st.get("light") and st["id"] == "E":   # Editorial on light: a masthead rule under the header
        mast = f'<div style="height: 3px; background: {INK}; margin-top: 22px"></div>'
        gap = 44
    if st.get("light") and st["id"] == "S":   # Signal on light: the O as a quiet outline, top right
        from lps_icons import o_ring
        motif = f'<div style="position: absolute; right: -560px; top: -420px; z-index: -1">{o_ring(st, 1420, 717, 0.4)}</div>'
    return f'''<div style="height: 100%; box-sizing: border-box; padding: {T}px {X}px {B}px; display: flex; flex-direction: column; position: relative; z-index: 0">{motif}
{head_row(st, DECK, n)}{mast}
<div style="margin-top: {gap}px">{kicker(st, kick)}</div>
<div style="margin-top: {18 if st["family"] == "grid" else 24}px">{hd}</div>
<div style="flex: 1; min-height: 0; display: flex; flex-direction: column; padding-bottom: 32px">{body}</div>
{foot_row(st, src, sample)}
</div>'''


def glow(st, where="right"):
    """Signal's light: one soft gradient source behind content. Editorial and Grid have none."""
    if st["id"] != "S" or st["family"] != "dark":
        return ""
    pos = {"right": "right: -260px; top: -280px", "left": "left: -360px; bottom: -420px"}[where]
    return f'<div style="position: absolute; {pos}; width: 1300px; height: 1300px; border-radius: 999px; background: {st["g_close"]}; opacity: 0.45"></div>'


def layer(inner):
    return f'<div style="position: relative; height: 100%">{inner}</div>'


# ------------------------------------------------------------------ 01 COVER
def fit(lines, avail, base, k=0.52):
    """Largest size up to base at which the longest line fits avail px. Covers never wrap on their own."""
    longest = max(len(l) for l in lines)
    return min(base, int(avail / (longest * k)))


def s_cover(st, D):
    lines = D["title_lines"]
    t = "<br>".join(lines)
    ph, pos = D.get("cover_photo", ROAD), D.get("cover_pos", "50% 38%")
    meta_line = D.get("cover_line", "Eight screens · three cities · 29 Nov to 9 Jan")
    date = D.get("cover_date", "Sample · 2 December 2026")
    if st["id"] == "E":
        px = fit(lines, 1700, 232)
        return f"""{photo(ph, D["client"] + " site with an illustrative ad", "position: absolute; inset: 0; width: 1920px; height: 1080px", pos)}
<div style="position: absolute; inset: 0; background: {SHADE_B}"></div>
<div style="position: absolute; left: {X}px; top: 80px">{lockup(st, 36, on="dark")}</div>
<div style="position: absolute; right: {X}px; top: 88px">{label("A proposal for " + D["client"], color=WHITE, size=14)}</div>
<h1 style="position: absolute; left: 88px; bottom: 120px; margin: 0; {st["head"]}; font-size: {px}px; line-height: 0.88; letter-spacing: -0.055em; color: {WHITE}">{t}</h1>
<div style="position: absolute; left: {X}px; right: {X}px; bottom: 56px; display: flex; justify-content: space-between">{label(meta_line, color="rgba(255,255,255,0.85)")}{label(date, color="rgba(255,255,255,0.85)")}</div>"""
    if st["id"] == "S":
        px = fit(lines, 1000, 200, 0.48)
        return f"""<div style="position: absolute; inset: 0; background: {st["g_cover"]}"></div>
<div style="position: absolute; left: {X}px; top: 80px">{lockup(st, 36, on="dark")}</div>
<div style="position: absolute; right: {X}px; top: 88px">{label("A proposal for " + D["client"], color=st["acc_text"], size=14)}</div>
<div style="position: absolute; right: {X}px; top: 200px; width: 792px; height: 400px; border-radius: 999px; overflow: hidden">{photo(ph, D["client"] + " site seen through the Lumo O", "width: 100%; height: 100%", pos)}</div>
<h1 style="position: absolute; left: 88px; bottom: 150px; margin: 0; {st["head"]}; font-size: {px}px; line-height: 0.92; color: {WHITE}">{t}</h1>
<div style="position: absolute; left: {X}px; right: {X}px; bottom: 56px; display: flex; justify-content: space-between">{label(meta_line, color=WHITE)}{label(date, color=WHITE)}</div>"""
    px = fit(lines, 1150, 210, 0.55)
    meta = "".join(f'<div style="border-top: 2px solid {INK if i == 0 else G200}; padding-top: 16px">{label(a, color=st["acc"] if i == 0 else G700, size=12)}<div style="font-size: 22px; font-weight: 600; margin-top: 10px; line-height: 1.3">{b}</div></div>'
                   for i, (a, b) in enumerate(D["cover_meta"]))
    return f"""{photo(ph, D["client"] + " site with an illustrative ad", "position: absolute; right: 0; top: 0; width: 560px; height: 1080px", pos)}
<div style="position: absolute; left: {X}px; top: 80px; right: 656px; display: flex; justify-content: space-between; align-items: center">{lockup(st, 36, on="light")}{label("Proposal · sample", size=14)}</div>
<h1 style="position: absolute; left: 88px; top: 250px; margin: 0; font-size: {px}px; line-height: 0.9; font-weight: 700; letter-spacing: -0.06em; color: {INK}">{t}</h1>
<div style="position: absolute; left: {X}px; right: 656px; bottom: 64px; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); column-gap: 24px">{meta}</div>"""


# ------------------------------------------------------------------ 02 CHAPTER
def s_chapter(st, D, num="02", name="The idea", title=None):
    title = title or D["idea"]
    if st["id"] == "S":
        return f'''<div style="position: absolute; inset: 0; background: {st["g_chapter"]}"></div>
<div style="position: absolute; left: {X}px; top: {T}px; right: {X}px; display: flex; justify-content: space-between; align-items: center">{lockup(st, 28, on="dark")}{label("Chapter 2 of 4", color=WHITE)}</div>
<div style="position: absolute; right: 80px; top: 120px; {st["head"]}; font-size: 640px; line-height: 0.8; color: rgba(255,255,255,0.14)">{num}</div>
<div style="position: absolute; left: {X}px; bottom: 96px; width: 980px">{label(name, color=st["acc_text"], size=14)}<div style="margin-top: 24px">{headline(st, title, size=128)}</div></div>'''
    if st["id"] == "E":
        return f'''{photo(ROAD2, "Remuera, book summer", "position: absolute; inset: 0; width: 1920px; height: 1080px", "65% 43%")}
<div style="position: absolute; inset: 0; background: {SHADE_B}"></div>
<div style="position: absolute; left: {X}px; top: {T}px; right: {X}px; display: flex; justify-content: space-between; align-items: center">{lockup(st, 28, on="dark")}{label("Chapter 2 of 4", color=WHITE)}</div>
<div style="position: absolute; left: {X}px; bottom: 96px; right: {X}px; display: flex; align-items: flex-end; gap: 56px">
  <div style="{NUM}; font-size: 280px; line-height: 0.8; color: {st["acc"]}">{num}</div>
  <div style="padding-bottom: 8px">{label(name, color=st["acc_text"], size=14)}<div style="margin-top: 20px">{headline(st, title, size=104, width=1200, color=WHITE)}</div></div>
</div>'''
    return f'''<div style="height: 100%; box-sizing: border-box; padding: {T}px {X}px {B}px; display: flex; flex-direction: column">
<div style="display: flex; justify-content: space-between; align-items: center">{lockup(st, 28, on="light")}{label("Chapter 2 of 4")}</div>
<div style="margin-top: auto; {GRID12}; align-items: end">
  <div style="grid-column: span 5; border-top: 2px solid {INK}; padding-top: 24px; {NUM}; font-size: 400px; line-height: 0.8">{num}</div>
  <div style="grid-column: 7 / span 6; border-top: 2px solid {st["acc"]}; padding-top: 18px">{label(name, color=st["acc"])}<div style="margin-top: 24px">{headline(st, title, size=72)}</div></div>
</div></div>'''


# ------------------------------------------------------------------ 03 WE HEARD
def s_heard(st, D):
    tiles = "".join(tile(st, *t) for t in D["tiles"])
    if st["family"] == "dark":
        body = f'''<p style="margin: 32px 0 0; font-size: 26px; line-height: 1.45; color: {G400}; max-width: 1100px"><span style="color: {st["acc_text"]}">Our reading:</span> {D["reading"]}</p>
<div style="margin-top: auto; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 24px">{tiles}</div>'''
        return glow(st) + layer(content(st, "03", "We heard", D["heard"], body, SRC["heard"], True, "statement", 1500))
    body = f'''<div style="{GRID12}; grid-template-rows: minmax(0, 1fr); margin-top: 48px; flex: 1; min-height: 0">
  <div style="grid-column: span 5; display: flex; flex-direction: column"><div style="border-top: 1px solid {G200}; padding-top: 18px">{label("Our reading")}</div><p style="margin: 20px 0 0; font-size: 28px; line-height: 1.4; font-weight: 500">{D["reading"]}</p>
  <div style="margin-top: auto; border-top: 1px solid {G200}; padding-top: 16px">{label("Assumed")}<div style="font-size: 18px; line-height: 1.5; color: {G700}; margin-top: 10px">Sample brief: budget and dates are invented.<br>Creative isn't made, so the screen lines are ours.</div></div></div>
  <div style="grid-column: 7 / span 6; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 24px; align-content: end">{tiles}</div>
</div>'''
    return content(st, "03", "We heard", D["heard"], body, SRC["heard"], True)


# ------------------------------------------------------------------ 04 INSIGHT
def s_insight(st, D):
    (a, at), (b, bt) = D["their"], D["ours"]
    if st["id"] == "S" and st["family"] == "dark":
        pill = lambda v, t, hot: f'<div style="flex: 1; border-radius: 999px; {"background: " + st["acc"] if hot else "border: 1.5px solid rgba(255,255,255,0.3)"}; height: 220px; box-sizing: border-box; display: flex; align-items: center; gap: 40px; padding: 0 64px">{fig(v, 120, WHITE)}<span style="font-size: 20px; line-height: 1.4; color: {WHITE if hot else G400}">{t}</span></div>'
        body = f'<div style="margin-top: auto; display: flex; gap: 24px">{pill(a, "travellers on Air New Zealand\'s busiest domestic day last summer", False)}{pill(b, "on Lumo\'s top five screens that same Friday", True)}</div>'
        return glow(st) + layer(content(st, "04", "We noticed", D["insight"], body, SRC["insight"], role="statement", head_w=1400))
    if st["id"] == "E" and st["family"] == "dark":
        body = f'<div style="margin-top: auto; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 96px">{figure(st, a, at, 128)}{figure(st, b, bt, 128, True)}</div>'
        return content(st, "04", "We noticed", D["insight"], body, SRC["insight"], role="statement", head_w=1560)
    body = f'''<div style="{GRID12}; margin-top: 56px; flex: 1">
  <div style="grid-column: span 6; border-top: 1px solid {G200}; padding-top: 18px">{label("Your world")}<div style="margin-top: 40px">{fig(a, 160)}</div><p style="margin: 24px 0 0; font-size: 22px; line-height: 1.45; color: {G700}; max-width: 620px">{at}</p></div>
  <div style="grid-column: span 6; border-top: 1px solid {G200}; padding-top: 18px">{label("Our road")}<div style="margin-top: 40px">{fig(b, 160, st["acc"])}</div><p style="margin: 24px 0 0; font-size: 22px; line-height: 1.45; color: {G700}; max-width: 620px">{bt}</p></div>
</div>
<div style="{GRID12}; border-top: 1px solid {G200}; padding-top: 18px"><div style="grid-column: span 3; padding-top: 5px">{label("What it changes")}</div><div style="grid-column: span 9; font-size: 24px; line-height: 1.4; font-weight: 500">{D["changes"]}</div></div>'''
    return content(st, "04", "We noticed", D["insight"], body, SRC["insight"])


# ------------------------------------------------------------------ 05 SHAPE (second insight, data story)
def s_shape(st, D):
    pins = "".join(f'<div style="width: 220px">{fig(f, 56, st["acc"] if l == "Getaway Friday" else None)}<div style="margin-top: 10px">{label(l + " · top five", st, size=12)}</div></div>' for l, f in D["pins"])
    body = f'<div style="margin-top: auto">{chart_periods(st, D["periods"], 1728, 500)}</div>'
    return content(st, "05", "Last summer on the road", D["shape_head"], body, SRC["shape"],
                   role="headline", head_w=1000, right=f'<div style="display: flex">{pins}</div>', head_px=60 if st["family"] == "grid" else 64)


# ------------------------------------------------------------------ 06 IDEA
def s_idea(st, D):
    if st["family"] == "dark":
        img = photo(ROAD2, "Remuera with an illustrative ad", "position: absolute; right: 0; top: 0; width: 864px; height: 1080px", "62% 50%") if st["id"] == "E" else \
            f'<div style="position: absolute; right: 48px; top: 48px; bottom: 48px; width: 816px; border-radius: 30px; overflow: hidden">{photo(ROAD2, "Remuera with an illustrative ad", "width: 100%; height: 100%", "62% 50%")}</div>'
        return f'''{glow(st, "left")}{img}
<div style="position: absolute; left: 0; top: 0; bottom: 0; width: 1056px; box-sizing: border-box; padding: {T}px 72px {B}px {X}px; display: flex; flex-direction: column">
{lockup(st, 28, on="dark")}
<div style="margin-top: 104px">{kicker(st, "So")}</div>
<div style="margin-top: 24px">{headline(st, D["idea"], size=88 if st["id"] == "E" else 96)}</div>
<p style="margin: 36px 0 0; font-size: 26px; line-height: 1.45; color: {G400}; max-width: 800px">{D["idea_line"]}</p>
<div style="margin-top: auto">{foot_row(st, SRC["idea"])}</div></div>
<div style="position: absolute; right: {96 if st["id"] == "S" else 72}px; bottom: {96 if st["id"] == "S" else 72}px; width: 600px">{device_board(st, "Now boarding", D["board"], "Air New Zealand · domestic", 0.8)}</div>'''
    phases = "".join(f'<div style="border-top: {"2px solid " + st["acc"] if i == 1 else "1px solid " + G200}; padding: 16px 0; display: flex; justify-content: space-between"><span style="font-size: 22px; font-weight: 600">{p[0]}</span>{label(p[1], color=st["acc"] if i == 1 else G700, size=12, extra="; padding-top: 6px")}</div>' for i, p in enumerate(D["phases"]))
    body = f'''<div style="{GRID12}; grid-template-rows: minmax(0, 1fr); margin-top: 48px; flex: 1; min-height: 0">
  <div style="grid-column: span 4; display: flex; flex-direction: column"><p style="margin: 0; font-size: 24px; line-height: 1.45">One booking switches the board by date across three cities, so the message moves with the trip.</p><div style="margin-top: auto">{phases}</div></div>
  <div style="grid-column: 5 / span 4">{device_board(st, "Now boarding", D["board"], "Air NZ · domestic", 0.86)}</div>
  <div style="grid-column: 9 / span 4; position: relative; min-height: 0">{photo(ROAD2, "Remuera with an illustrative ad", "width: 100%; height: 100%; border-radius: 10px", "62% 50%")}<div style="position: absolute; left: 16px; bottom: 16px">{tag("Remuera · illustrative")}</div></div>
</div>'''
    return content(st, "06", "So", D["idea"], body, SRC["idea"])


# ------------------------------------------------------------------ 07 PICTURE (full bleed)
def s_picture(st, D):
    if st["family"] == "grid":
        return f'''{photo(ROAD, "Rongotai In, on the road to Wellington Airport", "position: absolute; inset: 0; width: 1920px; height: 1080px", "50% 40%")}
<div style="position: absolute; left: {X}px; top: {T}px">{tag("Rongotai In · illustrative ad")}</div>
<div style="position: absolute; left: {X}px; bottom: 56px; width: 1120px; background: {WHITE}; border-radius: 10px; padding: 32px 40px 36px; box-sizing: border-box; {GRID12}">
  <div style="grid-column: span 12; display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid {G200}; padding-bottom: 16px">{lockup(st, 22, on="light")}{label("Picture · 07", size=12)}</div>
  <div style="grid-column: span 8; margin-top: 24px">{headline(st, D["close_to"], size=56)}</div>
  <div style="grid-column: span 4; margin-top: 28px; border-left: 1px solid {G200}; padding-left: 24px">{label("To the airport", size=12)}<div style="margin-top: 10px">{fig(D["km"], 64, st["acc"])}</div></div>
</div>'''
    return f'''{photo(HOME, "Grey Lynn In with an illustrative ad", "position: absolute; inset: 0; width: 1920px; height: 1080px", "30% 40%")}
<div style="position: absolute; inset: 0; background: {SHADE_B}"></div>
<div style="position: absolute; left: {X}px; top: {T}px; right: {X}px; display: flex; justify-content: space-between; align-items: center">{lockup(st, 28, on="dark")}{tag("Grey Lynn In · illustrative ad", False)}</div>
<div style="position: absolute; left: {X}px; bottom: 72px; right: {X}px; display: flex; justify-content: space-between; align-items: flex-end; gap: 64px">
  <h1 style="margin: 0; {st["head"]}; font-size: 120px; line-height: 0.95; color: {WHITE}">And it welcomes<br>people home.</h1>
  <div style="text-align: right; padding-bottom: 12px">{label("Welcome home", color=st["acc_text"])}<div style="font-size: 28px; font-weight: 600; color: {WHITE}; margin-top: 10px">From 3 January</div></div>
</div>'''


# ------------------------------------------------------------------ 08 WHERE (map)
def s_where(st, D):
    body = f'''<p style="margin: 20px 0 0; font-size: 22px; line-height: 1.45; color: {st["mute"]}; max-width: 1300px">{D["where_rule"]}</p>
<div style="margin-top: auto">{diag_markets(st, D["markets"], 1728, 560)}</div>'''
    return glow(st) + layer(content(st, "08", "Where", D["where"], body, SRC["where"], head_px=60 if st["family"] == "grid" else 64))


# ------------------------------------------------------------------ 09 HOW CLOSE
def s_close_to(st, D):
    if st["family"] == "dark":
        img = photo(ROAD, "Rongotai In, on the road to Wellington Airport", "position: absolute; right: 0; top: 0; width: 864px; height: 1080px", "38% 50%") if st["id"] == "E" else \
            f'<div style="position: absolute; right: 48px; top: 48px; bottom: 48px; width: 816px; border-radius: 30px; overflow: hidden">{photo(ROAD, "Rongotai In", "width: 100%; height: 100%", "38% 50%")}</div>'
        return f'''{img}
<div style="position: absolute; left: 0; top: 0; bottom: 0; width: 1056px; box-sizing: border-box; padding: {T}px 72px {B}px {X}px; display: flex; flex-direction: column">
{lockup(st, 28, on="dark")}
<div style="margin-top: 104px">{kicker(st, "How close")}</div>
<div style="margin-top: 24px">{headline(st, D["close_to"], size=88 if st["id"] == "E" else 96)}</div>
<div style="margin-top: auto; display: flex; gap: 32px; align-items: baseline">{fig("1.1", 200, st["acc"])}<span style="font-size: 64px; {NUM}">km</span></div>
<div style="margin-top: 40px">{diag_distance(st, "Rongotai In", "Wellington Airport", "On the road into it", 860)}</div>
<div style="margin-top: 48px">{foot_row(st, SRC["close_to"])}</div></div>
<div style="position: absolute; right: {72 if st["id"] == "S" else 48}px; bottom: {72 if st["id"] == "S" else 48}px; background: {st["bg"]}; border-radius: {30 if st["id"] == "S" else 10}px; padding: 24px 28px; width: 380px; box-sizing: border-box">{fig(D["bf"], 56)}<div style="font-size: 18px; line-height: 1.4; color: {G400}; margin-top: 12px">Rongotai In on Black Friday last summer, and in Wellington's top five every summer moment.</div></div>'''
    body = f'''<div style="{GRID12}; grid-template-rows: minmax(0, 1fr); margin-top: 48px; flex: 1; min-height: 0">
  <div style="grid-column: span 7; position: relative; min-height: 0">{photo(ROAD, "Rongotai In", "width: 100%; height: 100%; border-radius: 10px", "40% 50%")}<div style="position: absolute; left: 20px; bottom: 20px">{tag("Rongotai In · illustrative ad")}</div></div>
  <div style="grid-column: 9 / span 4; display: flex; flex-direction: column">
    <div style="border-top: 2px solid {INK}; padding-top: 18px">{label("To the airport", size=12)}<div style="margin-top: 24px">{fig(D["km"], 120, st["acc"])}</div></div>
    <div style="margin-top: 40px">{diag_distance(st, "Rongotai In", "Airport", "On the road into it", 500)}</div>
    <div style="margin-top: auto; border-top: 1px solid {G200}; padding-top: 18px">{label("Black Friday last summer", size=12)}<div style="margin-top: 12px">{fig(D["bf"], 56)}</div><div style="font-size: 18px; color: {G700}; margin-top: 8px">Rongotai In, top five in Wellington every summer moment</div></div>
  </div></div>'''
    return content(st, "09", "How close", D["close_to"], body, SRC["close_to"])


# ------------------------------------------------------------------ 10 TRIPTYCH (idea over time)
def s_triptych(st, D):
    def panel(p):
        name, when, line, src, site = p
        return f'''<div style="position: relative; overflow: hidden{"; border-radius: 30px" if st["id"] == "S" else ""}">{photo(src, site, "position: absolute; inset: 0; width: 100%; height: 100%", POS[src])}
<div style="position: absolute; inset: 0; background: {SHADE_B}"></div>
<div style="position: absolute; left: 40px; right: 40px; bottom: 56px; color: {WHITE}">
<div style="display: flex; justify-content: space-between; align-items: center; border-top: 1px solid rgba(255,255,255,0.4); padding-top: 16px">{label(name, color=WHITE)}{label(when, color="rgba(255,255,255,0.85)")}</div>
<div style="{st["head"] if st["family"] == "dark" else "font-weight: 600; letter-spacing: -0.035em"}; font-size: 44px; line-height: 1.05; margin-top: 18px">{line}</div></div></div>'''
    gap, pad = (4, 0) if st["id"] != "S" else (16, 16)
    title = headline(st, "One trip, three boards.", size=72, color=WHITE)
    return f'''<div style="position: absolute; inset: {pad}px; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: {gap}px">{"".join(panel(p) for p in D["phases"])}</div>
<div style="position: absolute; inset: 0 0 auto 0; height: 300px; background: {SHADE_T}"></div>
<div style="position: absolute; left: {X}px; right: {X}px; top: {T}px; display: flex; justify-content: space-between; align-items: flex-start">
<div>{label("The idea over time", color=st["acc_text"] if st["family"] == "dark" else WHITE)}<div style="margin-top: 16px">{title}</div></div>{label("Illustrative ads · lines are ours", color="rgba(255,255,255,0.85)", size=12, extra="; padding-top: 4px")}</div>'''


# ------------------------------------------------------------------ 11 WHEN (timeline)
def s_when(st, D):
    cols = "".join(f'<div style="grid-column: span 4">{figure(st, v, n_, 104, i == 0)}</div>' for i, (v, n_) in enumerate([(N["pre_xmas_share"], "of the budget lands before Christmas Day"), (N["dark_days"], "dark days over the break, when roads are quietest"), ("3", "working days before each go-live, creative is due")]))
    body = f'''<div style="margin-top: 56px">{diag_phases(st, D["timeline"], 1728, marks=D["marks"])}</div>
<div style="margin-top: auto; {GRID12}">{cols}</div>'''
    return glow(st) + layer(content(st, "11", "When", D["when"], body, SRC["when"], head_px=60 if st["family"] == "grid" else 64))


# ------------------------------------------------------------------ 12 WEIGHTING (spend vs traffic)
def s_weight(st, D):
    key = f'<div style="text-align: right">{fig(N["weighted_traffic"].rstrip("%"), 72, st["acc"])}<div style="margin-top: 10px">{label("Traffic, weighted by spend", st, size=12)}</div></div>'
    body = f'''<div style="margin-top: auto"><div style="display: flex; justify-content: space-between; margin-bottom: 20px">{label("Spend per week", st, size=12)}{label("Traffic per week, normal = 100", st, size=12)}</div>{chart_columns(st, D["weeks"], 1728, 500, hot=2, sub_key=True)}</div>'''
    return content(st, "12", "Weighting", D["weight"], body, SRC["weight"], head_w=1400, right=key, head_px=60 if st["family"] == "grid" else 64)


# ------------------------------------------------------------------ 13 BUYS
def s_buys(st, D):
    if st["id"] == "S" and st["family"] == "dark":
        pill = f'<div style="grid-column: span 6; border-radius: 999px; background: {st["acc"]}; padding: 52px 88px">{fig(D["reach"], 128, WHITE)}<div style="font-size: 20px; color: {WHITE}; margin-top: 14px">adults 25+ reached</div></div>'
        small = "".join(f'<div style="grid-column: span 2; align-self: end">{figure(st, v, n_, 72)}</div>' for v, n_ in [(D["freq"], "times each"), (D["imp"], "impressions"), (D["cpm"], "net CPM")])
        return glow(st) + layer(content(st, "13", "What it buys", D["buys"], f'<div style="margin-top: auto; {GRID12}; align-items: end">{pill}{small}</div>', SRC["buys"], True, "statement"))
    if st["id"] == "E" and st["family"] == "dark":
        cols = "".join(figure(st, v, n_, 88, i == 0) for i, (v, n_) in enumerate([(D["reach"], "adults 25+ reached"), (D["freq"], "times each, on average"), (D["imp"], "impressions"), (D["cpm"], "net CPM")]))
        from lps_v12 import fbg, SHOTS
        band = "".join(f'<div style="height: 330px; {fbg(i, *c, 560, 330, z)}"></div>' for (n_, s_, i, c), z in zip(D.get("shots", SHOTS), (1.6, 1.7, 2.2)))
        return content(st, "13", "What it buys", D["buys"], f'<div style="margin-top: 56px; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 48px">{cols}</div><div style="margin-top: auto; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 24px">{band}</div>', SRC["buys"] + " · illustrative ads on Lumo screens", True, "statement")
    mods = f'<div style="grid-column: span 6">{figure(st, D["reach"], "people reached", 176, True, "Reach, adults 25+")}</div>' + "".join(
        f'<div style="grid-column: span 2; align-self: end">{figure(st, v, n_, 72, False, l)}</div>' for l, v, n_ in [("Frequency", D["freq"], "times each"), ("Impressions", D["imp"], "across the flight"), ("Net CPM", D["cpm"], "NZD ex GST")])
    cities = "".join(f'<div style="grid-column: span 4; border-top: 1px solid {G200}; padding-top: 16px; display: flex; justify-content: space-between; align-items: baseline"><span style="font-size: 22px; font-weight: 600">{c}</span><span style="font-size: 20px; color: {G700}">{n_} screens</span></div>' for c, n_ in D["cities"])
    body = f'<div style="{GRID12}; margin-top: 64px; align-items: end">{mods}</div><div style="{GRID12}; margin-top: auto"><div style="grid-column: span 12; margin-bottom: 16px">{label("Eight screens · 29 November to 9 January")}</div>{cities}</div>'
    return content(st, "13", "What it buys", D["buys"], body, SRC["buys"], True)


# ------------------------------------------------------------------ 14 OPTIONS
def s_options(st, D):
    def opt(name, screens, imp, net, rec):
        badge = f'<span style="{MONO}; font-size: 12px; color: {WHITE}; background: {st["acc"]}; border-radius: 999px; padding: 6px 12px 5px">Recommended</span>' if rec else ""
        if st["family"] == "grid":
            return f'''<div style="grid-column: span 4">{card(st, f'<div style="display: flex; justify-content: space-between">{label(name, color=st["acc"] if rec else G700)}{label(screens + " screens")}</div><div style="margin-top: 56px">{fig(net, 104)}</div><div style="font-size: 20px; color: {G700}; margin-top: 12px">net, NZD ex GST</div>{row_kv(st, "Impressions", imp, True)}{row_kv(st, "Net CPM", D["cpm"], True)}<div style="border-top: 1px solid {st["rule"]}; padding-top: 18px">{label(screens + " of 11 shortlisted screens", st, size=11)}<div style="margin-top: 14px">{chart_picto(st, 11, int(screens), cols=11, cell=24, gap=8)}</div></div>', "24px 28px 28px", rec, G050 if rec else WHITE)}</div>'''
        fill = st["panel"] if st["id"] == "S" else "transparent"
        bd = f"border: 2px solid {st["acc"]}" if rec else f"border: 1px solid {st['rule']}"
        return f'''<div style="background: {fill}; {bd}; border-radius: {st["card"]}px; padding: 36px 36px 32px"><div style="display: flex; justify-content: space-between; align-items: center; height: 28px">{label(name, st)}{badge}</div>
<div style="margin-top: 48px">{fig(net, 112)}</div><div style="font-size: 22px; color: {G400}; margin-top: 12px">net, NZD ex GST</div>
<div style="display: flex; gap: 40px; margin-top: 48px; padding-top: 24px; border-top: 1px solid {st["rule"]}"><div>{fig(screens, 40)}<div style="font-size: 18px; color: {G400}; margin-top: 6px">screens</div></div><div>{fig(imp, 40)}<div style="font-size: 18px; color: {G400}; margin-top: 6px">impressions</div></div></div></div>'''
    grid = GRID12 if st["family"] == "grid" else "display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 32px"
    body = f'<div style="margin-top: auto; {grid}">{"".join(opt(*o) for o in D["options"])}</div>'
    return glow(st) + layer(content(st, "14", "Your choice", "Three sizes, one idea.", body, SRC["options"], True, head_px=60 if st["family"] == "grid" else 80))


# ------------------------------------------------------------------ 15 PROOF (template, placeholders)
def s_proof(st, D):
    why = "".join(f'<div style="border-top: 1px solid {st["rule"]}; padding: 16px 0; font-size: 22px; line-height: 1.4; color: {st["mute"]}">{t}</div>' for t in ["[Why it worked, line 1: the account manager's read]", "[Why it worked, line 2]", "[Client clearance: name and date]"])
    body = f'''<div style="{GRID12}; margin-top: auto; align-items: end">
  <div style="grid-column: span 7">{label("Impressions", st, size=12)}<div style="margin-top: 24px">{chart_delta(st, "Contracted", "Delivered", 60, 100, "[Contracted]", "[Delivered]", 980)}</div><div style="margin-top: 16px">{label("Illustrative proportions until the proof pack fills it", st, size=11)}</div></div>
  <div style="grid-column: 9 / span 4">{fig("[+X]", 104, st["acc"])}<div style="font-size: 20px; color: {st["mute"]}; margin-top: 12px">more impressions than contracted</div><div style="margin-top: 32px">{why}</div></div>
</div>'''
    return glow(st) + layer(content(st, "15", "Proof", "[Client] delivered well over what was contracted.", body, SRC["proof"], head_px=60 if st["family"] == "grid" else 72))


# ------------------------------------------------------------------ 16 SUMMARY (the argument on one slide)
def s_summary(st, D):
    if st["family"] == "dark":
        cols = "".join(f'''<div style="border-top: {"2px solid " + st["acc"] if i == 2 else "1px solid rgba(255,255,255,0.2)"}; padding-top: 20px"><div style="display: flex; justify-content: space-between">{label(l, color=st["acc_text"] if i == 2 else G400)}{label(f"0{i + 1}", color=G400)}</div><div style="{st["head"]}; font-size: {34 if st["id"] == "S" else 30}px; line-height: 1.2; color: {WHITE}; margin-top: 28px">{t}</div></div>''' for i, (l, t) in enumerate(D["spine"]))
        bg = f'<div style="position: absolute; inset: 0; background: {st["g_signal"]}; opacity: 0.55"></div>' if st["id"] == "S" else ""
        return bg + layer(content(st, "16", "The proposal in one argument", D["argument"], f'<div style="margin-top: auto; display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 32px">{cols}</div>', SRC["summary"], True, "statement", 1560, 88))
    plan = "".join(row_kv(st, a, b) for a, b in [("Screens", "Eight · Auckland, Wellington, Christchurch"), ("Dates", "29 November to 9 January"), ("Shape", "Builds to Getaway Friday, dark over the break")])
    res = "".join(f'<div style="grid-column: span 4">{figure(st, v, n_, 56, i == 0)}</div>' for i, (v, n_) in enumerate([(D["reach"], "adults reached"), (D["freq"], "times each"), (D["imp"], "impressions")]))
    body = f'''<div style="{GRID12}; grid-template-rows: minmax(0, 1fr); margin-top: 48px; flex: 1; min-height: 0">
  <div style="grid-column: span 5; display: flex; flex-direction: column"><p style="margin: 0; font-size: 26px; line-height: 1.4; font-weight: 500">Eight screens in three cities become departures boards, building to Getaway Friday and dark over the break.</p><div style="margin-top: auto">{plan}</div></div>
  <div style="grid-column: 7 / span 6; display: flex; flex-direction: column"><div style="flex: 1; min-height: 0; position: relative">{photo(ROAD, "Rongotai In", "position: absolute; inset: 0; width: 100%; height: 100%; border-radius: 10px", "47% 40%")}</div><div style="{GRID12}; margin-top: 32px">{res}</div></div>
</div>'''
    return content(st, "16", "Summary", "Summer's boarding, on one slide.", body, SRC["summary"], True)


# ------------------------------------------------------------------ 17 ANSWER (booking request on one slide)
def s_answer(st, D):
    rows = "".join(row_kv(st, k, v) for k, v in [("Screen", D["answer_screen"]), ("Dates", D["answer_dates"]), ("Impressions", D["answer_imp"]), ("Net", D["answer_price"] + " ex GST")])
    why = f'<div style="margin-top: 32px; border-top: {"2px solid " + st["acc"]}; padding-top: 18px">{label("Why it works", color=st["acc"] if st["family"] == "grid" else st["acc_text"])}<div style="font-size: 24px; line-height: 1.4; margin-top: 12px">{D["bf"]} on Black Friday last summer, {D["km"]} from Wellington Airport on the road into it.</div></div>'
    r = 30 if st["id"] == "S" else 10
    body = f'''<div style="{GRID12}; grid-template-rows: minmax(0, 1fr); margin-top: 48px; flex: 1; min-height: 0">
  <div style="grid-column: span 6; min-height: 0; border-radius: {r}px; overflow: hidden">{photo(ROAD, "Rongotai In", "width: 100%; height: 100%", "40% 50%")}</div>
  <div style="grid-column: 8 / span 5; display: flex; flex-direction: column; justify-content: flex-end">{rows}{why}</div>
</div>'''
    return glow(st) + layer(content(st, "17", "Your request", "Rongotai In, all summer, on the airport road.", body, SRC["answer"], True, head_px=60 if st["family"] == "grid" else 72))


# ------------------------------------------------------------------ 18 CLOSE
def s_close(st, D):
    if st["family"] == "grid":
        meta = "".join(f'<div style="grid-column: span 4; border-top: 1px solid {G200}; padding-top: 16px">{label(a, size=12)}<div style="font-size: 22px; font-weight: 600; margin-top: 10px">{b}</div></div>' for a, b in [("Your Lumo contact", "Account manager · sample"), ("Hold the screens by", "Wednesday 25 November · sample"), ("Web", "lumodigital.nz")])
        return f'''<div style="height: 100%; box-sizing: border-box; padding: {T}px {X}px {B}px; display: flex; flex-direction: column">
<div style="display: flex; justify-content: space-between; align-items: center">{lockup(st, 28, on="light")}{label("18 / 18")}</div>
<div style="{GRID12}; margin-top: auto"><div style="grid-column: span 8; border-top: 2px solid {INK}; padding-top: 24px">{headline(st, D["close"], size=128)}</div><div style="grid-column: 9 / span 4; border-top: 1px solid {G200}; padding-top: 24px; font-size: 24px; line-height: 1.45; color: {G700}">{D["close_line"]}</div></div>
<div style="{GRID12}; margin-top: 96px">{meta}</div>
<div style="margin-top: 56px">{foot_row(st, "Sample brief for testing · not for send", True)}</div></div>'''
    bg = f'<div style="position: absolute; inset: 0; background: {st["g_close"]}"></div>' if st["id"] == "S" else ""
    return bg + f'''<div style="position: relative; height: 100%; box-sizing: border-box; padding: {T}px {X}px {B}px; display: flex; flex-direction: column">
<div style="display: flex; justify-content: space-between; align-items: center">{lockup(st, 28, on="dark")}{label("18 / 18", color=G400 if st["id"] == "E" else WHITE)}</div>
<div style="margin-top: auto">{headline(st, D["close"], size=176)}</div>
<p style="margin: 40px 0 0; font-size: 30px; line-height: 1.4; color: {G400 if st["id"] == "E" else WHITE}; max-width: 1100px">{D["close_line"]}</p>
<div style="margin-top: 96px">{foot_row(st, "Your Lumo account manager · name, phone and email", True, WHITE if st["id"] == "S" else None, "rgba(255,255,255,0.4)" if st["id"] == "S" else None)}</div></div>'''


TYPES = [  # (number, slug, beat, name, fn)
    ("01", "cover", "open", "Cover", s_cover),
    ("02", "chapter", "(long form)", "Chapter", s_chapter),
    ("03", "heard", "heard", "We heard", s_heard),
    ("04", "insight", "insight", "Insight", s_insight),
    ("05", "shape", "insight 2", "Data story", s_shape),
    ("06", "idea", "idea", "Idea", s_idea),
    ("07", "picture", "picture", "Picture", s_picture),
    ("08", "where", "where", "Where", s_where),
    ("09", "close-to", "close_to", "How close", s_close_to),
    ("10", "triptych", "picture 2", "Idea over time", s_triptych),
    ("11", "when", "when", "When", s_when),
    ("12", "weight", "weight", "Weighting", s_weight),
    ("13", "buys", "buys", "Buys", s_buys),
    ("14", "options", "choice", "Options", s_options),
    ("15", "proof", "proof", "Proof", s_proof),
    ("16", "summary", "summary", "Summary", s_summary),
    ("17", "answer", "answer", "Answer", s_answer),
    ("18", "close", "close", "Close", s_close),
]
