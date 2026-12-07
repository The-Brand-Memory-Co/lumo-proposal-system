"""Round 5 slide types: more storytelling. Same rules, same components, every style, every skin."""
from lps import *
from lps_slides import content, glow, layer, X, T, B, s_cover, s_chapter, s_heard, s_insight, s_shape, s_idea, s_picture, s_close_to, \
    s_triptych, s_when, s_weight, s_buys, s_options, s_proof, s_summary, s_answer, s_close
from lps_data import D, SRC, N, DECK, ROAD, ROAD2, HOME, POS, SCREENS
from lps_map import network_map, market_map

dark = lambda st: st["family"] == "dark"
hp = lambda st, d=64: 60 if st["family"] == "grid" else d


# ------------------------------------------------------------------ WHERE: the network on real maps
def s_where(st, D):
    body = f'<div style="margin-top: auto">{network_map(st, D["markets"], 1728, 600)}</div>'
    return glow(st) + layer(content(st, "13", "Where", D["where"], body, SRC["map"], head_px=hp(st)))


# ------------------------------------------------------------------ CLOSE-UP MAP: one market, one measured line
def s_closeup(st, D):
    m0 = next(x for x in D["markets"] if x["market"] == D["closeup"])
    # the close-up only carries what the story needs: the focus screens and the one place they lead to
    m = dict(market=m0["market"], screens=[p for p in m0["screens"] if p["name"].startswith(D["closeup_focus"][0].rsplit(" ", 1)[0])],
             context=[p for p in m0["context"] if p["name"] == D["closeup_focus"][1]])
    mh = 984 if st["id"] == "S" else 1080
    mp = market_map(st, m, 1120 if st["id"] != "S" else 1072, mh, title=False, focus=D["closeup_focus"], pad=1.2)
    r = 0 if st["id"] != "S" else 30
    inset = "left: 0; top: 0; bottom: 0" if st["id"] != "S" else "left: 48px; top: 48px; bottom: 48px"
    rows = "".join(row_kv(st, a, b) for a, b in [("Screens", "Rongotai In and Out"), ("To the airport", D["km"]), ("Black Friday last summer", D["bf"])])
    return f'''<div style="position: absolute; {inset}; width: 1120px; border-radius: {r}px; overflow: hidden">{mp}</div>
<div style="position: absolute; right: 0; top: 0; bottom: 0; width: 800px; box-sizing: border-box; padding: {T}px {X}px {B}px 72px; display: flex; flex-direction: column">
<div style="display: flex; justify-content: space-between; align-items: center">{lockup(st, 28)}{label(st.get("deck", DECK) + " · 14", st)}</div>
<div style="margin-top: 96px">{kicker(st, "Close up · " + D["closeup"])}</div>
<div style="margin-top: 24px">{headline(st, D["closeup_head"], size=60 if st["family"] == "grid" else 72)}</div>
<div style="margin-top: auto; height: 250px; border-radius: {30 if st["id"] == "S" else 0 if st["id"] == "E" else 10}px; background: #1B1B1B url('/_blob/a1d3afbcb906ca6ac5b35946715aa0ee') 44.6% 30.4% / 1538px 1027px no-repeat; position: relative"><div style="position: absolute; left: 16px; bottom: 16px">{tag("Rongotai In · illustrative ad")}</div></div>
<div style="margin-top: 28px">{rows}</div>
<div style="margin-top: 40px">{foot_row(st, "Map data © OpenStreetMap contributors")}</div></div>'''


# ------------------------------------------------------------------ SITE SHEETS: meet the screens
def s_sites(st, D):
    def card_(s):
        k = s["s"]
        r = 30 if st["id"] == "S" else 10
        facts = "".join(row_kv(st, a, b) for a, b in [("High Affluence index", N[f"s_{k}_ha"]), ("Adults 25+ a week", N[f"s_{k}_ap25wk"]), ("Impressions, flight", N[f"s_{k}_imp"])])
        mom = N.get(f"s_{k}_moment")
        momh = f'<div style="margin-top: 16px; font-size: 18px; line-height: 1.4; color: {st["acc_text"] if dark(st) else st["acc"]}">{mom}</div>' if mom else '<div style="margin-top: 16px; font-size: 18px; line-height: 1.4; color: transparent">.</div>'
        return f'''<div style="display: flex; flex-direction: column; min-height: 0"><div style="height: 300px; border-radius: {r}px; overflow: hidden; flex: none">{photo(s["photo"], s["name"], "width: 100%; height: 100%", s["pos"])}</div>
<div style="display: flex; justify-content: space-between; align-items: baseline; margin-top: 20px"><span style="font-size: 30px; font-weight: 600; letter-spacing: -0.02em">{s["name"]}</span>{label(s["market"], st, size=12)}</div>
<div style="margin-top: 8px">{facts}</div>{momh}</div>'''
    body = f'<div style="margin-top: auto; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 32px">{"".join(card_(s) for s in D["sites"])}</div>'
    return glow(st) + layer(content(st, "16", "Meet the screens", "Three of the eight, on the roads that matter.", body, "Source: knOOH audience exports, Lumo traffic counts · Illustrative ads", head_px=hp(st)))


# ------------------------------------------------------------------ RANKING: why these screens
def s_ranking(st, D):
    body = f'''<div style="{GRID12}; margin-top: auto; align-items: end">
<div style="grid-column: span 8">{chart_ranked(st, D["ranked"], 1100, 62, 0, ref=100, ref_label="100 = average")}</div>
<div style="grid-column: 10 / span 3">{figure(st, N["ha_idx_range"], "the High Affluence index across Lumo's roadside network, for comparison.", 72, False, "Network range")}</div></div>'''
    return glow(st) + layer(content(st, "17", "Why these screens", "Every screen we chose indexes above average.", body, SRC["ranking"], head_px=hp(st)))


# ------------------------------------------------------------------ AUDIENCE: who passes
def s_audience(st, D):
    mk = "".join(row_kv(st, m + " · adults 25+ share", N[f"m_{m.lower()}_share"], True) for m in ["Auckland", "Wellington", "Christchurch"])
    rows = sorted([(x["name"], int(x["ap"].replace(",", ""))) for x in SCREENS], key=lambda r: -r[1])
    bars = chart_ranked(st, rows, 1000, 44, hot=0)
    body = f'''<div style="{GRID12}; margin-top: 24px; flex: 1; align-items: end; align-content: center">
<div style="grid-column: span 7">{label("Adults 25+ passing each screen, a week", st, size=12)}<div style="margin-top: 16px">{bars}</div></div>
<div style="grid-column: 9 / span 4">{label("Adults 25+ share of impressions, screen by screen", st, size=12)}<div style="margin-top: 12px">{chart_range(st, 80, 86, 84, 600, mark_lab="Plan total")}</div><div style="margin-top: 24px">{mk}</div></div></div>'''
    return glow(st) + layer(content(st, "18", "Who passes", D["audience_head"], body, SRC["audience"], head_px=hp(st)))


# ------------------------------------------------------------------ MARKET SPLIT: where the money goes
def s_split(st, D):
    rows = "".join(f'''<div style="display: grid; grid-template-columns: minmax(0, 1fr) 160px 200px 160px 200px; column-gap: 24px; border-top: 1px solid {st["rule"]}; padding: 18px 0; align-items: baseline">
<span style="font-size: 26px; font-weight: 600">{m}</span><span style="{NUM}; font-size: 32px">{n}</span><span style="{NUM}; font-size: 32px{"; color: " + st["acc"] if i == 0 else ""}">{a}</span><span style="{NUM}; font-size: 32px">{x}</span><span style="{NUM}; font-size: 32px; text-align: right">{net}</span></div>''' for i, (m, n, a, x, net) in enumerate(D["markets_detail"]))
    hdr = f'<div style="display: grid; grid-template-columns: minmax(0, 1fr) 160px 200px 160px 200px; column-gap: 24px; padding-bottom: 12px">{label("Market", st, size=11)}{label("Screens", st, size=11)}{label("Weekly audience", st, size=11)}{label("HA index", st, size=11)}{label("Net · sample", st, size=11, extra="; text-align: right")}</div>'
    body = f'<div style="margin-top: 56px">{chart_split(st, D["split"], 1728, 150, 0)}</div><div style="margin-top: auto">{hdr}{rows}</div>'
    return glow(st) + layer(content(st, "19", "Where the money goes", D["split_head"], body, SRC["split"], True, head_px=hp(st)))


# ------------------------------------------------------------------ SCALE: 8 of 105
def s_scale(st, D):
    body = f'''<div style="{GRID12}; margin-top: auto; align-items: end">
<div style="grid-column: span 8">{chart_picto(st, 105, 8, 15, 52, 16)}</div>
<div style="grid-column: 10 / span 3">{figure(st, "8 of 105", "roadside screens in Lumo's network, picked for the airport trip and the High Affluence index.", 88, False)}</div></div>'''
    return glow(st) + layer(content(st, "20", "Scale", D["scale_head"], body, SRC["scale"], head_px=hp(st)))


# ------------------------------------------------------------------ CALENDAR: the flight, day by day
def s_calendar(st, D):
    import datetime as dt
    d0 = dt.date(2026, 11, 29)
    phase = lambda d: "Book summer" if d < dt.date(2026, 12, 18) else "Now boarding" if d < dt.date(2026, 12, 25) else "The break" if d < dt.date(2027, 1, 3) else "Welcome home"
    marks = {dt.date(2026, 11, 29): "Book summer live", dt.date(2026, 12, 18): "Getaway Friday", dt.date(2026, 12, 25): "Christmas Day", dt.date(2027, 1, 3): "Welcome home live"}
    cells = []
    for i in range(42):
        d = d0 + dt.timedelta(days=i)
        ph = phase(d)
        off = ph == "The break"
        hot = d == dt.date(2026, 12, 18)
        bg = st["acc"] if hot else ("transparent" if off else st["panel"])
        bd = f"border: 1.5px dashed {st['mute']}" if off else ""
        fg = WHITE if hot else st["fg"]
        mk = marks.get(d, "")
        cells.append(f'''<div style="height: 96px; border-radius: 8px; background: {bg}; {bd}; box-sizing: border-box; padding: 10px 12px; display: flex; flex-direction: column; justify-content: space-between">
<span style="{NUM}; font-size: 24px; letter-spacing: -0.02em; color: {fg}">{d.day}{" " + d.strftime("%b") if d.day == 1 or i == 0 else ""}</span><span style="{MONO}; font-size: 10px; letter-spacing: 0.08em; color: {WHITE if hot else st["mute"]}; line-height: 1.2">{mk}</span></div>''')
    days = "".join(f'<div>{label(x, st, size=11)}</div>' for x in ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"])
    key = "".join(f'<div style="display: flex; gap: 10px; align-items: center"><span style="width: 18px; height: 18px; border-radius: 4px; {s}"></span>{label(t, st, size=11)}</div>' for s, t in [(f"background: {st['panel']}", "On air"), (f"border: 1.5px dashed {st['mute']}; box-sizing: border-box", "Dark"), (f"background: {st['acc']}", "Getaway Friday · +38% last summer")])
    body = f'''<div style="margin-top: auto; display: grid; grid-template-columns: repeat(7, minmax(0, 1fr)); gap: 8px">{days}{"".join(cells)}</div>
<div style="display: flex; gap: 40px; margin-top: 20px">{key}</div>'''
    return glow(st) + layer(content(st, "21", "The flight", "Six weeks, three boards, nine dark days.", body, SRC["calendar"], head_px=hp(st)))


# ------------------------------------------------------------------ FORMATS: one idea across screen shapes
def creative(st, w, h, line, rows, phase):
    """An illustrative board in the client's look: dark panel, client logo, the line, a mini departures board."""
    sk = st["skin"]
    logo = f'<img src="{sk["logo_dark"]}" alt="" style="height: {max(14, int(h * 0.07))}px; width: auto">' if sk.get("client") else ""
    size = max(16, min(int(h * 0.16), int(w / max(len(line), 8) * 1.7)))
    if h > w:  # portrait: stack the line, size from the width so the longest word fits
        size = int(w * 0.18)
    fs = max(9, int(min(w * 0.042, h * 0.04)))
    board_rows = "".join(f'<div style="display: flex; justify-content: space-between; gap: 8px; border-top: 1px solid rgba(255,255,255,0.15); padding: {max(3, int(fs * 0.45))}px 0"><span style="{MONO}; font-size: {fs}px; letter-spacing: 0.04em; color: {WHITE}; white-space: nowrap">{a}</span><span style="{MONO}; font-size: {fs}px; letter-spacing: 0.04em; color: {st["acc"] if b == "BOARDING" else G400}; white-space: nowrap">{b}</span></div>' for a, b in rows[:3])
    portrait = h > w
    inner = f'''<div style="display: flex; {"flex-direction: column" if portrait else ""}; height: 100%; box-sizing: border-box; padding: {int(min(w, h) * 0.08)}px; gap: {int(min(w, h) * 0.08)}px">
<div style="flex: 1; display: flex; flex-direction: column; justify-content: space-between; min-width: 0">{label(phase, color=st["acc_text"] if st["family"] == "dark" else st["acc"], size=max(9, int(min(w * 0.04, h * 0.035))))}<div style="font-size: {size}px; line-height: 1; font-weight: 600; letter-spacing: -0.03em; color: {WHITE}">{line}</div>{logo}</div>
<div style="flex: 1; display: flex; flex-direction: column; justify-content: flex-end; min-width: 0">{board_rows}</div></div>'''
    return f'<div style="width: {w}px; height: {h}px; background: #000000; border-radius: 6px; overflow: hidden; flex: none">{inner}</div>'


def s_formats(st, D):
    line = D["phases"][1][2]
    shapes = [("Landscape · 16:9", 576, 324), ("Strip · 4.8:1", 816, 170), ("Portrait · 2:5", 216, 540)]
    frames = "".join(f'<div style="display: flex; flex-direction: column; gap: 14px; align-items: flex-start">{creative(st, w, h, line, D["board"], "Now boarding")}{label(n, st, size=11)}</div>' for n, w, h in shapes)
    body = f'<div style="margin-top: auto; display: flex; gap: 48px; align-items: flex-end">{frames}</div>'
    return glow(st) + layer(content(st, "11", "How it looks", D["formats_head"], body, SRC["formats"], head_px=hp(st)))


# ------------------------------------------------------------------ MEASUREMENT: prove it
def s_measure(st, D):
    cards = "".join(card(st, f'{label(n, st, size=12)}<div style="margin-top: 28px">{fig(p, 72, st["acc"] if i == 0 else None)}</div><div style="font-size: 18px; color: {st["mute"]}; margin-top: 12px">ex GST · {r}</div>', "28px 32px", i == 0) for i, (n, p, r) in enumerate(D["uplifts"]))
    live = f'<div style="margin-top: 32px; border-top: 1px solid {st["rule"]}; padding-top: 18px; display: flex; justify-content: space-between; align-items: baseline"><span style="font-size: 24px; font-weight: 600">Make the boards live: dates, destinations, countdowns</span><span style="{NUM}; font-size: 40px">{D["dynamic"]}</span></div>'
    body = f'<div style="margin-top: auto; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 24px">{cards}</div>{live}'
    return glow(st) + layer(content(st, "27", "Measurement and add-ons", D["measure_head"], body, SRC["measure"], True, head_px=hp(st)))


# ------------------------------------------------------------------ NEXT STEPS
def s_next(st, D):
    flow = [("Hold the screens", "Wed 25 Nov · sample", "Approve the plan"), ("Creative due", "Wed 25 Nov", "3 working days ahead"), ("Book summer", "Sun 29 Nov", "First board live"),
            ("Now boarding", "Fri 18 Dec", "Creative due Tue 15 Dec"), ("Welcome home", "Sun 3 Jan", "Creative due Tue 29 Dec")]
    body = f'<div style="margin-top: auto">{diag_flow(st, flow, 1728, hot=0)}</div><div style="margin-top: 48px; {GRID12}"><div style="grid-column: span 6; font-size: 24px; line-height: 1.45; color: {st["mute"]}">Say yes by the hold date and the first board goes live four days later. We handle the switching between boards.</div></div>'
    return glow(st) + layer(content(st, "29", "Next steps", D["next_head"], body, SRC["next"], True, head_px=hp(st)))


# ------------------------------------------------------------------ SCHEDULE (appendix table)
def s_schedule(st, D):
    cols = "minmax(0, 1.4fr) minmax(0, 1fr) 150px 190px 200px 160px"
    hdr = f'<div style="display: grid; grid-template-columns: {cols}; column-gap: 24px; padding-bottom: 12px">' + "".join(label(h, st, size=11, extra="; text-align: right" if i > 1 else "") for i, h in enumerate(["Screen", "Market", "HA index", "Adults 25+ a week", "Impressions", "Net · sample"])) + "</div>"
    zebra = st["panel"]
    rows = "".join(f'''<div style="display: grid; grid-template-columns: {cols}; column-gap: 24px; padding: 13px 16px; margin: 0 -16px; border-radius: 6px; background: {zebra if i % 2 == 0 else "transparent"}; align-items: baseline; font-size: 21px">
<span style="font-weight: 600">{s["name"]}</span><span style="color: {st["mute"]}">{s["market"]}</span><span style="text-align: right; {NUM}; font-size: 22px">{s["ha"]}</span><span style="text-align: right; {NUM}; font-size: 22px">{s["ap"]}</span><span style="text-align: right; {NUM}; font-size: 22px">{s["imp"]}</span><span style="text-align: right; {NUM}; font-size: 22px">{s["net"]}</span></div>''' for i, s in enumerate(SCREENS))
    tot = f'<div style="display: grid; grid-template-columns: {cols}; column-gap: 24px; border-top: 2px solid {st["fg"]}; padding-top: 14px; margin-top: 8px; font-size: 21px; align-items: baseline"><span style="font-weight: 600">Total, eight screens</span><span></span><span></span><span></span><span style="text-align: right; {NUM}; font-size: 24px">{D["imp"]}</span><span style="text-align: right; {NUM}; font-size: 24px; color: {st["acc"]}">{N["budget"]}</span></div>'
    body = f'<div style="margin-top: auto">{hdr}{rows}{tot}</div>'
    return content(st, "A1", "Appendix · schedule", D["schedule_head"], body, SRC["schedule"], True, head_px=hp(st))


# ------------------------------------------------------------------ QUOTE (template)
def s_quote(st, D):
    mark = f'<div style="{st["head"]}; font-size: 240px; line-height: 0.7; color: {st["acc"]}">“</div>'
    body = f'<div style="margin-top: auto; display: flex; gap: 48px"><div style="flex: none">{mark}</div><div><div style="{st["head"]}; font-size: {64 if dark(st) else 56}px; line-height: 1.1">{D["quote"]}</div><div style="margin-top: 32px">{label(D["quote_by"], st)}</div></div></div>'
    return glow(st) + layer(content(st, "26", "In their words", "What clients say after a summer like this.", body, SRC["quote"], head_px=hp(st)))


# ------------------------------------------------------------------ AGENDA (long form)
def s_agenda(st, D):
    rows = "".join(f'''<div style="display: grid; grid-template-columns: 200px minmax(0, 1fr) 560px; column-gap: 40px; border-top: {"2px solid " + st["acc"] if i == 1 else "1px solid " + st["rule"]}; padding: 28px 0; align-items: baseline">
<span style="{NUM}; font-size: 72px; color: {st["acc"] if i == 1 else st["fg"]}">{n}</span><span style="{st["head"]}; font-size: 52px; line-height: 1">{t}</span><span style="font-size: 21px; line-height: 1.45; color: {st["mute"]}">{d}</span></div>''' for i, (n, t, d) in enumerate(D["agenda"]))
    return glow(st) + layer(content(st, "02", "In this proposal", "Four chapters, one argument.", f'<div style="margin-top: auto">{rows}</div>', "Long-form proposal · chapters set by the story stage", head_px=hp(st)))


# ------------------------------------------------------------------ STATEMENT (one line, full stop)
def s_statement(st, D):
    if st["family"] == "grid":
        return f'''<div style="height: 100%; box-sizing: border-box; padding: {T}px {X}px {B}px; display: flex; flex-direction: column">
{head_row(st, DECK, "05")}
<div style="margin-top: auto; {GRID12}"><div style="grid-column: span 10; border-top: 2px solid {INK}; padding-top: 28px">{headline(st, D["statement"], size=112, lh=1)}</div></div>
<div style="{GRID12}; margin-top: 40px"><div style="grid-column: span 6; font-size: 28px; line-height: 1.4; color: {G700}">{D["statement_line"]}</div></div>
<div style="margin-top: 120px">{foot_row(st, "Our reading of the brief")}</div></div>'''
    bg = f'<div style="position: absolute; inset: 0; background: {st["g_signal"]}"></div>' if st["id"] == "S" else ""
    return bg + f'''<div style="position: relative; height: 100%; box-sizing: border-box; padding: {T}px {X}px {B}px; display: flex; flex-direction: column">
{head_row(st, DECK, "05")}
<div style="margin-top: auto">{headline(st, D["statement"], size=128, width=1600, lh=0.98)}</div>
<p style="margin: 40px 0 0; font-size: 30px; line-height: 1.4; color: {G400 if st["id"] == "E" else WHITE}; max-width: 1100px">{D["statement_line"]}</p>
<div style="margin-top: 120px">{foot_row(st, "Our reading of the brief")}</div></div>'''


# ================================================================== ground rules
# Light and dark are both the brand. Dark is for moments: covers, chapters, statements and photographs.
# Data, maps, tables and plans sit on a light page in every style. Signal keeps its colour for its moments only.
DARK = {"E": {"cover", "cover-ask", "chapter", "statement", "insight", "idea", "triptych", "picture", "close-to", "buys", "quote", "summary", "close"},
        "S": {"cover", "cover-ask", "chapter", "statement", "idea", "triptych", "picture", "close-to", "close"},
        "G": set()}


def ground(sid, slug):
    return None if (sid == "G" or slug in DARK[sid]) else "light"


# ================================================================== the library, in long-form deck order
TYPES = [
    ("01", "cover", "open", "Cover", s_cover),
    ("02", "agenda", "(long form)", "Agenda", s_agenda),
    ("03", "chapter", "(long form)", "Chapter", s_chapter),
    ("04", "heard", "heard", "We heard", s_heard),
    ("05", "statement", "heard 2", "Statement", s_statement),
    ("06", "insight", "insight", "Insight", s_insight),
    ("07", "shape", "insight 2", "Data story", s_shape),
    ("08", "idea", "idea", "Idea", s_idea),
    ("09", "triptych", "idea 2", "Idea over time", s_triptych),
    ("10", "picture", "picture", "Full bleed", s_picture),
    ("11", "formats", "picture 2", "How it looks", s_formats),
    ("12", "calendar", "when", "Flight calendar", s_calendar),
    ("13", "where", "where", "Network map", s_where),
    ("14", "closeup", "close_to", "Close-up map", s_closeup),
    ("15", "close-to", "close_to 2", "How close", s_close_to),
    ("16", "sites", "where 2", "Meet the screens", s_sites),
    ("17", "ranking", "where 3", "Why these screens", s_ranking),
    ("18", "audience", "who", "Who passes", s_audience),
    ("19", "split", "weight", "Where the money goes", s_split),
    ("20", "scale", "where 4", "Scale", s_scale),
    ("21", "when", "when 2", "When", s_when),
    ("22", "weight", "weight 2", "Weighting", s_weight),
    ("23", "buys", "buys", "Buys", s_buys),
    ("24", "options", "choice", "Options", s_options),
    ("25", "proof", "proof", "Proof", s_proof),
    ("26", "quote", "proof 2", "Quote", s_quote),
    ("27", "measure", "value", "Measurement", s_measure),
    ("28", "summary", "summary", "Summary", s_summary),
    ("29", "next", "close_to ask", "Next steps", s_next),
    ("30", "answer", "answer", "Answer", s_answer),
    ("31", "close", "close", "Close", s_close),
    ("A1", "schedule", "appendix", "Schedule", s_schedule),
]
