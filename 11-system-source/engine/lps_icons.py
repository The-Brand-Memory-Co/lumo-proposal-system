"""LPS icons: one quiet stroke set (24 grid, 1.5 stroke, round joins) and three ways to hold an icon.
Grid sits it in a square paper tile, Editorial sets it bare beside the label, Signal rings it in the O.
Icons label things; they never replace a number or a word, and they never take the pink moment."""

P = {
    "target": '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.5"/><circle cx="12" cy="12" r="0.8" fill="currentColor"/>',
    "people": '<circle cx="9" cy="8.5" r="3"/><path d="M3.5 19c.6-3 2.8-4.6 5.5-4.6s4.9 1.6 5.5 4.6"/><circle cx="16.5" cy="9.5" r="2.4"/><path d="M15.8 14.5c2.3.2 4 1.6 4.6 4"/>',
    "wallet": '<rect x="3.5" y="6.5" width="17" height="12" rx="2.5"/><path d="M3.5 10h17"/><circle cx="16.5" cy="14.2" r="1" fill="currentColor"/>',
    "calendar": '<rect x="4" y="5.5" width="16" height="14" rx="2.5"/><path d="M4 10h16M8.5 3.5v4M15.5 3.5v4"/><circle cx="12" cy="14.5" r="1" fill="currentColor"/>',
    "pin": '<path d="M12 21s-6.5-6.1-6.5-11a6.5 6.5 0 0 1 13 0c0 4.9-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.4"/>',
    "screen": '<rect x="3" y="5.5" width="18" height="10" rx="1.8"/><path d="M12 15.5v4M8.5 19.5h7"/>',
    "plane": '<path d="M10.5 13.5 4 12l1-1.6 7 .4 4.6-5.1c.8-.9 2.2-1.1 2.9-.4.7.7.5 2.1-.4 2.9l-5.1 4.6.4 7L12.4 21l-1.5-6.5"/>',
    "clock": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
    "trend": '<path d="M4 17l5-5 3.5 3.5L20 8"/><path d="M15 8h5v5"/>',
    "check": '<circle cx="12" cy="12" r="8.5"/><path d="M8.2 12.3l2.6 2.6 5-5.4"/>',
    "eye": '<path d="M2.8 12S6.2 6 12 6s9.2 6 9.2 6-3.4 6-9.2 6S2.8 12 2.8 12z"/><circle cx="12" cy="12" r="2.8"/>',
    "cursor": '<path d="M6 4l12 6.2-5.3 1.6L10.8 17z"/><path d="M12.7 11.8 17.5 17"/>',
    "footfall": '<path d="M8.5 13.5c-1.6 0-2.5-1.6-2.5-4S7 4.5 8.6 4.5s2.4 2.1 2.4 4.6-.9 4.4-2.5 4.4zM7 16.5h3"/><path d="M15.5 19.5c-1.6 0-2.5-1.6-2.5-4s1-5 2.6-5 2.4 2.1 2.4 4.6-.9 4.4-2.5 4.4z"/>',
    "chat": '<path d="M4.5 6.5a2 2 0 0 1 2-2h11a2 2 0 0 1 2 2v7.5a2 2 0 0 1-2 2H10l-4.5 3.5V16a2 2 0 0 1-1-1.7z"/>',
    "shield": '<path d="M12 3.5 19 6v5.5c0 4.3-3 7.6-7 9-4-1.4-7-4.7-7-9V6z"/><path d="M9 12l2.2 2.2L15.2 10"/>',
    "spark": '<path d="M12 3.5v4M12 16.5v4M3.5 12h4M16.5 12h4M6 6l2.6 2.6M15.4 15.4 18 18M18 6l-2.6 2.6M8.6 15.4 6 18"/>',
    "route": '<circle cx="6" cy="18" r="2.2"/><circle cx="18" cy="6" r="2.2"/><path d="M8.2 18H15a3 3 0 0 0 0-6H9a3 3 0 0 1 0-6h6.8"/>',
    "flag": '<path d="M5.5 21V4M5.5 4.5h11l-2.2 3.8 2.2 3.8h-11"/>',
    "doc": '<path d="M6.5 3.5h7.5l4 4v13h-11.5z"/><path d="M14 3.5v4h4M9.5 12.5h5M9.5 16h5"/>',
    "bolt": '<path d="M13 3 5.5 13.5H12L11 21l7.5-10.5H12z"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.6 5.6l1.4 1.4M17 17l1.4 1.4M18.4 5.6 17 7M7 17l-1.4 1.4"/>',
    "home": '<path d="M4 11 12 4.5 20 11"/><path d="M6.5 9.5V19.5h11V9.5"/><path d="M10.2 19.5v-5h3.6v5"/>',
    "layers": '<path d="M12 4 3.5 8.5 12 13l8.5-4.5z"/><path d="M3.5 12.5 12 17l8.5-4.5"/><path d="M3.5 16.5 12 21l8.5-4.5"/>',
    "quote": '<path d="M5 17.5c0-4.5 1.6-8 5-10.5M13.5 17.5c0-4.5 1.6-8 5-10.5"/><circle cx="7" cy="16" r="2.2"/><circle cx="15.5" cy="16" r="2.2"/>',
    "arrow": '<path d="M4.5 12h14M13.5 7l5 5-5 5"/>',
}


def ico(name, size=24, color="currentColor", sw=1.5):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round" style="display: block; flex: none; color: {color}" aria-hidden="true">{P[name]}</svg>')


def ring_grad(st):
    sk = st["skin"]
    a = sk["dark_bg"] if sk["id"] != "lumo" else "#782B90"
    return f"linear-gradient(135deg, {a}, {st['acc']})"


def badge(st, name, size=56):
    """The icon holder, per style. Grid: square paper tile. Editorial: bare stroke. Signal: the O, gradient-ringed."""
    dark = st["family"] == "dark"
    ink = "#FFFFFF" if dark else "#121315"
    i = int(size * 0.46)
    if st["id"] == "S":
        fill = "#0B1036" if dark else "#FFFFFF"
        return (f'<div style="width: {size}px; height: {size}px; border-radius: 999px; flex: none; box-sizing: border-box; display: flex; align-items: center; justify-content: center; '
                f'border: 1.5px solid transparent; background: linear-gradient({fill}, {fill}) padding-box, {ring_grad(st)} border-box">{ico(name, i, ink)}</div>')
    if st["id"] == "E":
        return f'<div style="width: {i + 4}px; height: {i + 4}px; flex: none; display: flex; align-items: center">{ico(name, i + 4, ink, 1.4)}</div>'
    return f'<div style="width: {size}px; height: {size}px; border-radius: 10px; flex: none; display: flex; align-items: center; justify-content: center; background: {st["panel"] if not dark else "rgba(255,255,255,0.08)"}">{ico(name, i, ink)}</div>'


def o_ring(st, w, h, op=0.35, sw=1.5):
    """Signal's O device as a thin outline: the stadium, 1.98:1, used as a quiet frame or motif."""
    return (f'<div style="width: {w}px; height: {h}px; box-sizing: border-box; border-radius: 999px; border: {sw}px solid transparent; opacity: {op}; '
            f'background: linear-gradient({st['bg']}, {st['bg']}) padding-box, {ring_grad(st)} border-box"></div>')
