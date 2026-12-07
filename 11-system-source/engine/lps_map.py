"""Real maps for the proposal system: OpenStreetMap vector tiles (OpenFreeMap) drawn as SVG in each style's palette.
Opaque fills only. Attribution goes in the slide footer: Map data © OpenStreetMap contributors."""
import sys, math
sys.path.insert(0, "/home/claude/skill/lumo-proposal/engine/v2")
import maps_v2 as M
import json, os, hashlib
from lps import INK, WHITE, G400, G700, G900, MONO

# Basemaps are rendered once to JPG and uploaded; pins and labels stay live SVG on top.
BASE_DIR = "/home/claude/canvas/basemaps"; os.makedirs(BASE_DIR, exist_ok=True)
REG_F = "/home/claude/canvas/gen/basemaps.json"
REG = json.load(open(REG_F)) if os.path.exists(REG_F) else {}
PENDING = {}


CLEAN = {"land": "#F3F3F1", "water": "#DCE5EB", "casing": "#E1E1DD", "road": "#FFFFFF"}
CLEAN_ROADS = {"motorway": 6.5, "trunk": 5.0, "primary": 3.4, "secondary": 2.2}


def clean_basemap(points, W, H, pad=0.22, max_zoom=14):
    """A quiet basemap: land, water and the main roads only. No parks, no suburb names, no clutter.
    Pins and our own labels carry the story."""
    lats = [p[0] for p in points]; lngs = [p[1] for p in points]
    z = max_zoom
    while z > 8:
        x0, y0 = M.gpx(max(lats), min(lngs), z); x1, y1 = M.gpx(min(lats), max(lngs), z)
        if (x1 - x0) * (1 + 2 * pad) <= W and (y1 - y0) * (1 + 2 * pad) <= H:
            break
        z -= 1
    cx, cy = M.gpx((max(lats) + min(lats)) / 2, (max(lngs) + min(lngs)) / 2, z)
    ox, oy = cx - W / 2, cy - H / 2
    proj = lambda lat, lng: (M.gpx(lat, lng, z)[0] - ox, M.gpx(lat, lng, z)[1] - oy)
    tx0, ty0, tx1, ty1 = int(ox // 256), int(oy // 256), int((ox + W) // 256), int((oy + H) // 256)
    show = {"motorway", "trunk", "primary"} | ({"secondary"} if z >= 13 else set())
    water, roads = [], {k: [] for k in CLEAN_ROADS}

    def path(geom, gx, gy, ext):
        sc = 256 / ext
        def ring(r): return "M" + "L".join(f"{gx + p[0]*sc - ox:.0f},{gy + p[1]*sc - oy:.0f}" for p in r)
        t, c = geom["type"], geom["coordinates"]
        if t == "Polygon": return "".join(ring(r) + "Z" for r in c)
        if t == "MultiPolygon": return "".join(ring(r) + "Z" for poly in c for r in poly)
        if t == "LineString": return ring(c)
        if t == "MultiLineString": return "".join(ring(l) for l in c)
        return ""
    for tx in range(tx0, tx1 + 1):
        for ty in range(ty0, ty1 + 1):
            try: d = M.tile(z, tx, ty)
            except Exception: continue
            gx, gy = tx * 256, ty * 256
            for f in d.get("water", {}).get("features", []):
                water.append(path(f["geometry"], gx, gy, d["water"]["extent"]))
            for f in d.get("transportation", {}).get("features", []):
                cl = f["properties"].get("class")
                if cl in show and f["properties"].get("brunnel") != "tunnel":
                    roads[cl].append(path(f["geometry"], gx, gy, d["transportation"]["extent"]))
    o = [f'<rect width="{W}" height="{H}" fill="{CLEAN["land"]}"/>']
    for d_ in water:
        o.append(f'<path d="{d_}" fill="{CLEAN["water"]}" stroke="{CLEAN["water"]}" stroke-width="0.8" fill-rule="evenodd"/>')
    order_ = ["secondary", "primary", "trunk", "motorway"]
    for cl in order_:
        if roads[cl]: o.append(f'<path d="{"".join(roads[cl])}" fill="none" stroke="{CLEAN["casing"]}" stroke-width="{CLEAN_ROADS[cl] + 2}" stroke-linecap="round" stroke-linejoin="round"/>')
    for cl in order_:
        if roads[cl]: o.append(f'<path d="{"".join(roads[cl])}" fill="none" stroke="{CLEAN["road"]}" stroke-width="{CLEAN_ROADS[cl]}" stroke-linecap="round" stroke-linejoin="round"/>')
    return "".join(o), proj, z


def _palkey(st):
    if st["family"] == "grid":
        return "light"
    return "S" if (st["id"] == "S" and st["skin"]["id"] == "lumo") else "E"


def basemap_url(pk, key, inner, W, H):
    if key in REG:
        return REG[key]
    f = f"{BASE_DIR}/{key}.jpg"
    if not os.path.exists(f):
        PENDING[key] = (f, f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{inner}</svg>', W, H)
    return "file://" + f


def render_pending():
    from playwright.sync_api import sync_playwright
    from PIL import Image
    if not PENDING:
        return []
    out = []
    with sync_playwright() as p:
        b = p.chromium.launch(); 
        for key, (f, svg, W, H) in PENDING.items():
            pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=2)
            pg.set_content(f"<html><body style='margin:0'>{svg}</body></html>")
            pg.screenshot(path=f.replace(".jpg", ".png"))
            Image.open(f.replace(".jpg", ".png")).convert("RGB").save(f, quality=84)
            os.remove(f.replace(".jpg", ".png")); pg.close(); out.append((key, f))
        b.close()
    return out

ATTR = "Map data © OpenStreetMap contributors, OpenMapTiles, OpenFreeMap"
PAL = {
    "light": {"land": "#F4F3F0", "water": "#D6E3EA", "park": "#E4EBDF", "aero": "#E9E8E4", "casing": "#D9D7D2", "road": "#FFFFFF", "label": "#8B8A86"},
    "E": {"land": "#1A1B1E", "water": "#0E171D", "park": "#1C211D", "aero": "#212226", "casing": "#26272B", "road": "#36383D", "label": "#77777C"},
    "S": {"land": "#08123A", "water": "#050C2A", "park": "#0A1A3C", "aero": "#0D1840", "casing": "#122048", "road": "#1C2C5C", "label": "#7280AA"},
}


def _pal(st):
    if st["family"] == "grid":
        return PAL["light"]
    if st["id"] == "S":
        p = dict(PAL["S"])
        if st["skin"]["id"] != "lumo":  # client dark ground: neutral charcoal map so the client colour carries the pins
            p = dict(PAL["E"])
        return p
    return PAL["E"]


def _chip(x, y, text, st, anchor="start", size=17, bold=True):
    w = len(text) * size * 0.58 + 20
    bx = x if anchor == "start" else x - w
    bg, fg = WHITE, INK
    return (f'<rect x="{bx:.1f}" y="{y - size - 4:.1f}" width="{w:.1f}" height="{size + 14}" rx="6" fill="{bg}"/>'
            f'<text x="{bx + 10:.1f}" y="{y + 2:.1f}" font-family="Geist" font-weight="{600 if bold else 500}" font-size="{size}" fill="{fg}">{text}</text>'), (bx, y - size - 4, bx + w, y + 10)


def market_map(st, m, W, H, title=True, focus=None, pad=0.22, ctx_labels=True):
    """One market on a real basemap. Screens as accent pins, context points (airport, CBD) as squares.
    focus: optional (screen_name, context_name) to draw a measured line between them."""
    pts = [(p["lat"], p["lng"]) for p in m["screens"] + m["context"]]
    inner, proj, z = clean_basemap(pts, W, H, pad=pad)
    pk = "clean"
    key = hashlib.md5(f'{m["market"]}|{W}|{H}|{pad}|{pk}'.encode()).hexdigest()[:12]
    url = basemap_url(pk, key, inner, W, H)
    o = []
    boxes = []
    acc = st["acc"]
    if focus:
        a = next(p for p in m["screens"] if p["name"] == focus[0]); b = next(p for p in m["context"] if p["name"] == focus[1])
        (x1, y1), (x2, y2) = proj(a["lat"], a["lng"]), proj(b["lat"], b["lng"])
        o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{acc}" stroke-width="4" stroke-dasharray="2 10" stroke-linecap="round"/>')
    for p in m["context"]:
        x, y = proj(p["lat"], p["lng"])
        if not (0 < x < W and 0 < y < H):
            continue
        o.append(f'<rect x="{x - 10:.1f}" y="{y - 10:.1f}" width="20" height="20" rx="5" fill="{WHITE}" stroke="{INK}" stroke-width="2.5"/>')
        boxes.append((x - 12, y - 12, x + 12, y + 12))
        if ctx_labels:
            c, bx = _chip(x + 20, y + 6, p["name"], st, size=15, bold=False)
            if bx[2] > W - 8:
                c, bx = _chip(x - 20, y + 6, p["name"], st, "end", 15, False)
            o.append(c); boxes.append(bx)
    groups = {}
    for p in m["screens"]:
        groups.setdefault((round(p["lat"], 3), round(p["lng"], 3)), []).append(p)
    for grp in groups.values():
        x, y = proj(grp[0]["lat"], grp[0]["lng"])
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{20 if len(grp) > 1 else 14}" fill="{acc}" stroke="{WHITE}" stroke-width="3"/>')
        if len(grp) > 1:
            o.append(f'<text x="{x:.1f}" y="{y + 6:.1f}" text-anchor="middle" font-family="Geist" font-weight="700" font-size="17" fill="{WHITE}">{len(grp)}</text>')
        boxes.append((x - 20, y - 20, x + 20, y + 20))
    for grp in groups.values():
        x, y = proj(grp[0]["lat"], grp[0]["lng"])
        name = grp[0]["name"] if len(grp) == 1 else grp[0]["name"].rsplit(" ", 1)[0] + " In and Out"
        for dx, dy, anc in [(26, 7, "start"), (-26, 7, "end"), (22, -26, "start"), (22, 40, "start"), (-22, -26, "end"), (-22, 40, "end")]:
            c, bx = _chip(x + dx, y + dy, name, st, anc)
            if bx[0] < 6 or bx[2] > W - 6 or bx[1] < 6 or bx[3] > H - 6:
                continue
            if any(not (bx[2] < b[0] or bx[0] > b[2] or bx[3] < b[1] or bx[1] > b[3]) for b in boxes):
                continue
            o.append(c); boxes.append(bx); break
    # scale bar from the projection
    lat0 = sum(p[0] for p in pts) / len(pts)
    m_per_px = 156543.03 * math.cos(math.radians(lat0)) / (2 ** z)
    for km in (0.5, 1, 2, 5, 10, 20):
        if km * 1000 / m_per_px >= 90:
            break
    L = km * 1000 / m_per_px
    lc = INK
    o.append(f'<line x1="{W - 28 - L:.1f}" y1="{H - 28}" x2="{W - 28}" y2="{H - 28}" stroke="{lc}" stroke-width="3"/>')
    o.append(f'<text x="{W - 28:.1f}" y="{H - 40}" text-anchor="end" font-family="Geist Mono" font-weight="500" font-size="12" letter-spacing="1.5" fill="{lc}">{km:g} KM</text>')
    if title:
        n = len(m["screens"])
        c, _ = _chip(24, 46, f'{m["market"]} · {n} screen{"s" if n != 1 else ""}', st, size=20)
        o.append(c)
    return f'<div style="position: relative; width: {W}px; height: {H}px"><img src="{url}" alt="Map of {m["market"]}" style="position: absolute; inset: 0; width: {W}px; height: {H}px; display: block"><svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Screens in {m["market"]}" style="position: absolute; inset: 0; display: block">{"".join(o)}</svg></div>'


def network_map(st, markets, W=1728, H=640, gap=16):
    """Mosaic: the market with most screens leads at 58% width, the next two stack on the right."""
    ms = sorted(markets, key=lambda m: -len(m["screens"]))
    r = 10 if st["id"] != "S" else 30
    lw = round(W * 0.58)
    rw, rh = W - lw - gap, (H - gap) // 2
    cell = lambda svg, w, h: f'<div style="width: {w}px; height: {h}px; border-radius: {r}px; overflow: hidden; flex: none">{svg}</div>'
    left = cell(market_map(st, ms[0], lw, H), lw, H)
    right = "".join(cell(market_map(st, m, rw, rh, ctx_labels=True), rw, rh) for m in ms[1:3])
    return f'<div style="display: flex; gap: {gap}px; height: {H}px">{left}<div style="display: flex; flex-direction: column; gap: {gap}px">{right}</div></div>'
