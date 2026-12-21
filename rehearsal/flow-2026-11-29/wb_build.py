"""Writes one JSON file per whiteboard element into wb/ (for the Claude Whiteboard copy of the flow)."""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import build_flow as b
BLOB = """bfa822b293f53cd7703aab7da0e07589 446bac4f419887d6a66e86a1c8caa104 07308abfa5e7b09b5eddd43c20b1b7f1 8cd0e0f231d1304b0ca3d74dc9139624 a9663b526d7912d99c476f798243e197 8b5b749db9f2edda5f7ec044c43e33a5 5f0332163ac98e25a4b9754ab3d08243 407369395a2a7cf1af13dcba583ad4aa 29d855e67fe2546db7ee31af8bf4d21c 23e11b9f3c83e3c79182f8c5f9df5b6b 3285e9893df9709f9c771d39cd397a02 a500bf3d97edcbf9d0d3bffca6afc821 8bef471c705722290f814f0078979554 18a934e8d0d338a459d1478f82af08c1 9d56de1e1e93d18e6bd8d7f423565f47 3d91d6f6ac1eec707075162bb92deb18 c11720f828b7df2416e75bfa80539a1a ee839b9eb2fcf911fe06e2b06e973ef9 db474d6f58a02d6deb498b50bb29c279 446a39c66c334e72157f858470aaff89 80d370bee9fbdac572dbd2cdafbb78b9 4c8eb1389ca1dd35c3b4f371b5b21850 4f8ce4b9708a58f8cc315916e0dcdbd4 edb698676bc9c542723f572ba2fdc855 3f77a8dd12a354c8a243778f860bcf74 c0f6f861a57479b79f2f7be9bd9c376e 1a16b98aad9fc823a68dfe825becf0c0 532f774b4bef177e82a2d83a93deb92a de8fe9813dad5b90c0badcd437c5d505 a40d03894f8562a46942bcbf998d983d d43f4fe0a6ac0a937961faa06ac49f49 1cd657b60eafa1d1d4417f6d6af8b606 fd631f432caec78bfbf8a4c6869419e5 902baadcafc94b26e50fb76b7792f4df d9a7bde910d16edc7e03fd19214ac6f0 f02d9982377e054204375405aa6d64e1 ce15a047d32685e2514851a252091e46""".split()
assert len(BLOB) == 37 and len(set(BLOB)) == 37
W, H, GAP, PAD, COLS, PITCH = 320, 180, 24, 24, 6, 254
BW = COLS * W + (COLS - 1) * GAP + 2 * PAD          # 2088
MARK = {"new": "green", "chg": "terracotta", "mov": "purple"}
els = {}
y = 0
for n, (letter, name, a, z, desc) in enumerate(b.CH, 1):
    rows = -(-(z - a + 1) // COLS)
    els["e%d" % n] = {"type": "container", "x": 0, "y": y, "w": BW, "h": PAD + rows * PITCH, "color": "white",
                      "text": "%s · %s · שקפים %d–%d" % (letter, name, a, z)}
    for k in range(a, z + 1):
        i = k - a
        x = PAD + (COLS - 1 - i % COLS) * (W + GAP)   # right to left
        yy = y + PAD + (i // COLS) * PITCH
        t, at = b.slides[k - 1]
        g = "e%d" % (100 + k)
        els["e%d" % (9 + k)] = {"type": "image", "x": x, "y": yy, "w": W, "h": H, "src": "/_blob/" + BLOB[k - 1], "groups": [g]}
        cap = {"type": "text", "x": x, "y": yy + H + 8, "wrap": W, "size": "small", "textAlign": "right", "groups": [g]}
        badge = b.BADGE.get(t)
        cap["text"] = ("**%s** · " % badge[0] if badge else "") + "%d · %s · %s" % (k, b.HE[t], at)
        if badge: cap["color"] = MARK[badge[1]]
        els["e%d" % (46 + k)] = cap
    y += PAD + rows * PITCH + 76
els["e5"] = {"type": "text", "x": 0, "y": -250, "wrap": BW, "textAlign": "right", "size": "title", "text": "שלושה שערים · הפלואו של הטיסה"}
els["e6"] = {"type": "text", "x": 0, "y": -166, "wrap": BW, "textAlign": "right", "size": "large", "text": "37 שקפים בארבעה פרקים. השקף האחרון עולה ב־16:31."}
for j, (eid, col, txt) in enumerate([("e7", "green", "**חדש** · שקף שנבנה עכשיו"), ("e8", "terracotta", "**נוסח חדש** · אותו שקף, טקסט אחר"), ("e9", "purple", "**עבר לכאן** · שקף קיים במקום חדש")]):
    els[eid] = {"type": "text", "x": BW - W - j * (W + GAP), "y": -104, "wrap": W, "textAlign": "right", "color": col, "text": txt}
order = sorted(els, key=lambda e: int(e[1:]))
assert order == ["e%d" % i for i in range(1, 84)]
json.dump({"v": 1, "title": "שלושה שערים · הפלואו של הטיסה", "order": order}, open(os.path.join(HERE, "wb", "meta.json"), "w", encoding="utf-8"), ensure_ascii=False)
for e in order:
    json.dump(els[e], open(os.path.join(HERE, "wb", e + ".json"), "w", encoding="utf-8"), ensure_ascii=False)
print(len(order), "elements | board", BW, "x", y - 76)
