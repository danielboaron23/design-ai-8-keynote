"""Sync the Claude Whiteboard with the deck by slide title. Usage: python3 wb_sync.py <dir of a fresh board read>
Element ids per slide title are kept in wb_ids.json, so a slide keeps its image and caption when the order changes."""
import sys, os, json, re, glob
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import build_flow as b
READ = sys.argv[1]
IDS_F = os.path.join(HERE, "wb_ids.json")
if os.path.exists(IDS_F): ids = json.load(open(IDS_F, encoding="utf-8"))
else:   # first run: rebuild the map from the 38-slide deck the board was last written from
    old = open(os.path.join(HERE, "..", "..", "_backup-2026-11-29", "index.before-parallel-link.html"), encoding="utf-8").read()
    ot = re.findall(r'<section class="slide[^"]*"[^>]*data-title="([^"]*)"', old); assert len(ot) == 38
    ids = {}
    for n, t in enumerate(ot, 1):
        if n == 23: ids[t] = ["e34", "e71", "e125"]
        elif n == 24: ids[t] = ["e84", "e85", "e138"]
        else:
            o = n if n <= 22 else (n - 2 if n <= 26 else n - 1); ids[t] = ["e%d" % (9 + o), "e%d" % (46 + o), "e%d" % (100 + o)]
BLOB = json.load(open(os.path.join(HERE, "wb_blobs.json"), encoding="utf-8")) if os.path.exists(os.path.join(HERE, "wb_blobs.json")) else {}
cur = {os.path.basename(f)[:-5]: json.load(open(f, encoding="utf-8")) for f in glob.glob(os.path.join(READ, "elements", "*.json"))}
# new element ids start at e200, clear of the group labels e101..e199
nxt = max(200, max(int(k[1:]) for k in cur) + 1); gnx = max(int(v[2][1:]) for v in ids.values()) + 1
W, H, GAP, PAD, COLS, PITCH = 320, 180, 24, 24, 6, 254
BW = COLS * W + (COLS - 1) * GAP + 2 * PAD
MARK = {"new": "green", "chg": "terracotta", "mov": "purple"}
for f in glob.glob(os.path.join(HERE, "wb", "u_*.json")) + glob.glob(os.path.join(HERE, "wb", "n_*.json")): os.remove(f)
want, live = {}, set()
y = 0
for c, (letter, name, a, z, desc) in enumerate(b.CH, 1):
    rows = -(-(z - a + 1) // COLS)
    want["e%d" % c] = {"y": y, "h": PAD + rows * PITCH, "text": "%s · %s · שקפים %d–%d" % (letter, name, a, z)}
    for n in range(a, z + 1):
        t, at = b.slides[n - 1]
        if t not in ids: ids[t] = ["e%d" % nxt, "e%d" % (nxt + 1), "e%d" % gnx]; nxt += 2; gnx += 1
        im, cp, g = ids[t]; live |= {im, cp}
        i = n - a; x = PAD + (COLS - 1 - i % COLS) * (W + GAP); yy = y + PAD + (i // COLS) * PITCH
        want[im] = {"type": "image", "x": x, "y": yy, "w": W, "h": H, "groups": [g]}
        if t in BLOB: want[im]["src"] = BLOB[t]
        badge = b.BADGE.get(t)
        want[cp] = {"type": "text", "x": x, "y": yy + H + 8, "wrap": W, "size": "small", "textAlign": "right", "groups": [g],
                    "text": ("**%s** · " % badge[0] if badge else "") + "%d · %s · %s" % (n, b.HE[t], at), "color": MARK[badge[1]] if badge else "ink"}
    y += PAD + rows * PITCH + 76
want["e6"] = {"text": "%d שקפים בארבעה פרקים. השקף האחרון עולה ב־%s." % (len(b.slides), b.slides[-1][1])}
gone = sorted(e for t, v in ids.items() if t not in dict(b.slides) for e in v[:2] if e in cur)
ids = {t: v for t, v in ids.items() if t in dict(b.slides)}
ops = []
for eid, w in sorted(want.items(), key=lambda kv: int(kv[0][1:])):
    if eid not in cur:
        assert "src" in w or w["type"] == "text", eid
        json.dump(w, open(os.path.join(HERE, "wb", "n_" + eid + ".json"), "w", encoding="utf-8"), ensure_ascii=False); ops.append(("set", eid)); continue
    diff = {k: v for k, v in w.items() if cur[eid].get(k, "ink" if k == "color" else None) != v}
    if diff:
        json.dump(diff, open(os.path.join(HERE, "wb", "u_" + eid + ".json"), "w", encoding="utf-8"), ensure_ascii=False); ops.append(("update", eid))
ops += [("delete", e) for e in gone]
json.dump(ids, open(IDS_F, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
meta = json.load(open(os.path.join(READ, "board", "meta.json"), encoding="utf-8"))
json.dump({"order": [e for e in meta["order"] if e not in gone]}, open(os.path.join(HERE, "wb", "u_meta.json"), "w", encoding="utf-8"))
VER = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
writes = []
for op, eid in ops:
    wv = {"op": op, "collection": "elements", "doc_id": eid}
    if op == "set": wv["file_path"] = "wb/n_%s.json" % eid
    else:
        wv["if_version"] = VER.get(eid, 1)
        if op == "update": wv["file_path"] = "wb/u_%s.json" % eid
    writes.append(wv)
if gone: writes.append({"op": "update", "collection": "board", "doc_id": "meta", "file_path": "wb/u_meta.json", "if_version": VER.get("meta", 1)})
print(len(writes), "writes | deletes:", gone)
print("CLAIM", json.dumps(sorted({w["doc_id"] for w in writes if w["collection"] == "elements" and w["op"] != "set"}, key=lambda e: int(e[1:]))))
for k in range(0, len(writes), 48): print("BATCH", json.dumps(writes[k:k + 48]))
