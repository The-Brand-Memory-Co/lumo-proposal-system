import json, os, re, sys, collections
sys.path.insert(0, "/home/claude/canvas/gen")
import check
check.BLOB.update({"1dc84befda7651ce671d09e5a6198544":"/home/claude/kit/extra/1dc84b.jpg","f5cbd21b4c2592e4c20dc171c1cee92c":"/home/claude/kit/extra/f5cbd2.jpg","fc4386b6aa3a37c91a943857aeb5274e":"/home/claude/kit/extra/fc4386.jpg"})
from playwright.sync_api import sync_playwright

PROJ = "/home/claude/canvas/root/project"
OUT = "/home/claude/kit/lumo-proposal-system-kit"
c = json.load(open(f"{PROJ}/canvas.json"))
STYLE = {"E": "editorial", "G": "grid", "S": "signal"}
SEC = {"lib": "01-slide-library", "cb": "02-co-brand", "site": "03-site-imagery", "f": "04-foundations",
       "c": "05-components", "g": "06-graph-engine", "d": "07-diagram-kit", "w": "08-wiring"}
WS = {"map": "00-workshop-map", "s1": "01-what-we-had", "s2": "02-slide-grammar-round-1", "s3": "03-framework",
      "s4": "04-two-styles-round-2", "s5": "05-round-3", "s6": "06-formats"}

def dest(name, b):
    stem = name.replace(".dc.html", "")
    p = b["page"]
    if p == "lib":
        _, st, rest = stem.split("-", 2)
        return f"{SEC[p]}/{STYLE[st]}/{rest}.png"
    if p == "cb":
        parts = stem.split("-")
        if parts[1] == "00": return f"{SEC[p]}/00-lockups.png"
        client = parts[1]; rest = "-".join(parts[2:])
        return f"{SEC[p]}/{client}/{rest}.png"
    if p in SEC:
        return f"{SEC[p]}/{stem.lower()}.png"
    return f"09-workshop-history/{WS[p]}/{stem.lower()}.png"

missing = set()
jobs = []
for name, b in c["boards"].items():
    jobs.append((name, b, dest(name, b)))
only = sys.argv[1] if len(sys.argv) > 1 else None
with sync_playwright() as pw:
    br = pw.chromium.launch()
    ctx = {}
    for name, b, d in jobs:
        if only and only not in name: continue
        key = (b["w"], b["h"])
        if key not in ctx:
            ctx[key] = br.new_context(viewport={"width": b["w"], "height": b["h"]}, device_scale_factor=2).new_page()
        pg = ctx[key]
        h = check.harness(f"{PROJ}/{name}")
        for m in re.findall(r"/_blob/([0-9a-f]{32})", h): missing.add((m, name))
        tmp = "/tmp/kit_board.html"; open(tmp, "w").write(h)
        pg.goto(f"file://{tmp}"); pg.wait_for_load_state("networkidle"); pg.wait_for_timeout(250)
        out = f"{OUT}/{d}"; os.makedirs(os.path.dirname(out), exist_ok=True)
        el = pg.query_selector("[data-frame]")
        (el or pg).screenshot(path=out)
    br.close()
print("rendered", len(jobs)); print("missing blobs", sorted(missing))
json.dump({n: {"page": b["page"], "title": b.get("title", ""), "w": b["w"], "h": b["h"], "file": d} for n, b, d in jobs}, open("/home/claude/kit/manifest.json", "w"), indent=1)
