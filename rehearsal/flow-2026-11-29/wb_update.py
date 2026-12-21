"""Whiteboard update after /ship moved to right after G2 and the illustration slide was added (38 slides).
Writes only the changed fields of each element into wb/u_<id>.json, and the two new elements into wb/e84.json, wb/e85.json."""
import sys, os, json, glob
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import build_flow as b
READ = sys.argv[1]
W, H, GAP, PAD, COLS, PITCH = 320, 180, 24, 24, 6, 254
BW = COLS * W + (COLS - 1) * GAP + 2 * PAD
MARK = {"new": "green", "chg": "terracotta", "mov": "purple"}
for f in glob.glob(os.path.join(HERE, "wb", "u_*.json")): os.remove(f)
def ids(n):   # new slide number -> (image id, caption id, group id, new src or None)
    if n == 23: return "e34", "e71", "e125", "/_blob/ac24f5eec4d7d122946bcd5a4d4c34a9"
    if n == 24: return "e84", "e85", "e138", "/_blob/cc867262a9d0bb59d8c87e3b6734c622"
    o = n if n <= 22 else (n - 2 if n <= 26 else n - 1)
    return "e%d" % (9 + o), "e%d" % (46 + o), "e%d" % (100 + o), None
want = {}
y = 0
for c, (letter, name, a, z, desc) in enumerate(b.CH, 1):
    rows = -(-(z - a + 1) // COLS)
    want["e%d" % c] = {"y": y, "h": PAD + rows * PITCH, "text": "%s · %s · שקפים %d–%d" % (letter, name, a, z)}
    for n in range(a, z + 1):
        i = n - a
        x = PAD + (COLS - 1 - i % COLS) * (W + GAP); yy = y + PAD + (i // COLS) * PITCH
        t, at = b.slides[n - 1]; im, cp, g, src = ids(n)
        want[im] = {"type": "image", "x": x, "y": yy, "w": W, "h": H, "groups": [g]}
        if src: want[im]["src"] = src
        badge = b.BADGE.get(t)
        want[cp] = {"type": "text", "x": x, "y": yy + H + 8, "wrap": W, "size": "small", "textAlign": "right", "groups": [g],
                    "text": ("**%s** · " % badge[0] if badge else "") + "%d · %s · %s" % (n, b.HE[t], at)}
        if badge: want[cp]["color"] = MARK[badge[1]]
    y += PAD + rows * PITCH + 76
want["e6"] = {"text": "38 שקפים בארבעה פרקים. השקף האחרון עולה ב־%s." % b.slides[-1][1]}
changed = []
for eid, w in sorted(want.items(), key=lambda kv: int(kv[0][1:])):
    fp = os.path.join(READ, "elements", eid + ".json")
    if not os.path.exists(fp):
        json.dump(w, open(os.path.join(HERE, "wb", eid + ".json"), "w", encoding="utf-8"), ensure_ascii=False); changed.append(("set", eid)); continue
    doc = json.load(open(fp, encoding="utf-8")); cur = doc.get("data", doc)
    diff = {k: v for k, v in w.items() if cur.get(k) != v}
    if "color" in cur and "color" not in w and cur.get("type") == "text" and eid not in ("e7", "e8", "e9"): diff["color"] = "ink"
    if diff:
        json.dump(diff, open(os.path.join(HERE, "wb", "u_" + eid + ".json"), "w", encoding="utf-8"), ensure_ascii=False); changed.append(("update", eid, sorted(diff)))
for c in changed: print(c)
print(len(changed))
