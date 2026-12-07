"""Co-brand data and slides: each sample client's own idea, composited on real Lumo screens at full resolution."""
import json
from lps import *
from lps_v12 import fbg, NAT, chip
from lps_slides import X, T, B
from lps_data import D, POS

PK = "/home/claude/skill/lumo-proposal/engine/v3/packs/"
SZ = {"ferrymead": (3200, 2134), "albany": (3200, 2134), "epsom": (3199, 2133), "strand": (3000, 2000), "kingsland": (2648, 1770)}
CTR = {"ferrymead": (0.517, 0.37), "albany": (0.277, 0.33), "epsom": (0.645, 0.30), "strand": (0.52, 0.41), "kingsland": (0.48, 0.35)}
SITE = {"ferrymead": "Ferrymead In", "albany": "Albany Expressway In", "epsom": "Epsom In", "strand": "The Strand", "kingsland": "Kingsland In"}
BLOBS = {
    "airnz": dict(albany="80cfeaa6f906f43d62af569b0bf51bb8", epsom="07d4f87fd07368811088e997ac7161bb", ferrymead="a64c02ad8870eeb64b9f818cae72537b", kingsland="6fb3849875309256258e8f00d2784c03", strand="1820d356ef29d9f6cd104f6983f2d1e7"),
    "onenz": dict(albany="32e3e4c0f78831e714f71d026826e597", epsom="dc155a0319c17d822f2a21b326bfeb55", ferrymead="711183456455aa297f353c518017086b", kingsland="7bf01965598899940f46ecbc73b84d6a", strand="65a607c659d0f415e558c5467f746233"),
    "whittakers": dict(albany="d1a3f1a2b6fbaf9431453f1b1a0091d2", epsom="9420abc1a40f1efbe6e74481d70edcf6", ferrymead="f75b3de5d46beee324bc47fedce29571"),
    "z": dict(albany="ba787ca3f85de4985a1a39e1e72fd465", epsom="417a5426bd6fd52dbb55d3e7b931e6ff", ferrymead="02e64518bcd5f89db0781bdf50fa4ae4", kingsland="267ee263f25732532a707e10a285a1f7", strand="c013586e9c3bbc14f3041f77813049ba"),
}
LOCAL = {f"/_blob/{b}": f"/home/claude/sites/cb/up_{c}_{('lead_' if s == 'strand' else 'home_' if s == 'kingsland' else '')}{s}.jpg" for c, d in BLOBS.items() for s, b in d.items()}


def _src(c, s):
    u = f"/_blob/{BLOBS[c][s]}"
    NAT[u] = SZ[s]
    iw, ih = SZ[s]; rw = iw * 1080 / ih   # a 640 x 1080 triptych panel
    POS[u] = f"{max(0, min(100, (rw * CTR[s][0] - 320) / (rw - 640) * 100)):.0f}% 50%"
    return u


def client_data(cid, base):
    p = json.load(open(PK + cid + ".json"))
    cr = p["creative"]
    hero = cr[1] if len(cr) > 1 else cr[0]
    d = dict(base)
    d["shots"] = [("Landscape", SITE["ferrymead"], _src(cid, "ferrymead"), CTR["ferrymead"]),
                  ("Strip", SITE["albany"], _src(cid, "albany"), CTR["albany"]),
                  ("Portrait", SITE["epsom"], _src(cid, "epsom"), CTR["epsom"])]
    d["hero"] = dict(src=_src(cid, "ferrymead"), c=CTR["ferrymead"], line=hero["headline"], label=hero["label"].title(), site=SITE["ferrymead"])
    if len(cr) > 1:
        whens = ["Lead-up", "Getaway", "Home stretch"]
        sites = ["strand", "epsom", "kingsland"]
        d["phases"] = [(c["label"].title(), whens[i], c["headline"], _src(cid, sites[i]), SITE[sites[i]]) for i, c in enumerate(cr[:3])]
    pb = p.get("playback")
    if pb and cid != "airnz":
        d["heard"] = pb["headline"]
        d["reading"] = pb["reading"]["text"]
        d["tiles"] = [(t["label"], "Set in the plan" if "{{" in t["value"] else t["value"], t["note"]) for t in pb["tiles"]]
    if cid != "airnz":
        d["close_line"] = "Another city, more weight on one week, different dates: tell us and we will rework the plan."
    d["deck"] = {"airnz": "Air New Zealand · summer", "z": "Z Energy · summer road trip", "onenz": "One NZ · satellite summer", "whittakers": "Whittaker's · Christmas"}[cid]
    d["heard_img"] = (d["hero"]["src"], f'{CTR["ferrymead"][0] * 100:.0f}% {CTR["ferrymead"][1] * 100:.0f}%')
    return d


def s_hero(st, D):
    """Full bleed, at full resolution: the client's idea running on a real Lumo screen."""
    h = D["hero"]
    dark = st["family"] == "dark"
    if st["id"] == "G":
        return f'''<div style="position: absolute; inset: 0; {fbg(h["src"], *h["c"], 1920, 1080, 1.25)}"></div>
<div style="position: absolute; left: {X}px; top: {T}px">{tag(h["site"] + " · illustrative ad")}</div>
<div style="position: absolute; left: {X}px; bottom: 56px; width: 1040px; background: {WHITE}; border-radius: 10px; padding: 30px 40px 34px; box-sizing: border-box">
<div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid {G200}; padding-bottom: 16px">{lockup(st, 22, on="light")}{label("On the road", size=12)}</div>
<div style="margin-top: 22px">{label(h["label"], color=st["acc"])}</div><div style="margin-top: 12px">{headline(st, h["line"], size=56)}</div></div>'''
    radius = "border-radius: 30px; inset: 16px;" if st["id"] == "S" else "inset: 0;"
    return f'''<div style="position: absolute; {radius} overflow: hidden; {fbg(h["src"], *h["c"], 1920, 1080, 1.25)}"></div>
<div style="position: absolute; inset: 0; background: linear-gradient(180deg, rgba(18,19,21,0.55) 0%, rgba(18,19,21,0) 22%, rgba(18,19,21,0) 52%, rgba(18,19,21,0.85) 100%)"></div>
<div style="position: absolute; left: {X}px; right: {X}px; top: {T}px; display: flex; justify-content: space-between; align-items: center">{lockup(st, 28, on="dark")}{chip(h["site"] + " · illustrative ad", st) if st["id"] == "S" else tag(h["site"] + " · illustrative ad", False)}</div>
<div style="position: absolute; left: {X}px; right: {X}px; bottom: 72px">{label(h["label"], color=st["acc_text"])}<h1 style="margin: 18px 0 0; {st["head"]}; font-size: 104px; line-height: 0.98; color: {WHITE}; max-width: 1500px">{h["line"]}</h1></div>'''


s_hero.slug = "picture"
