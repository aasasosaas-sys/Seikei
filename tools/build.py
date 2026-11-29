#!/usr/bin/env python3
"""questions/*.json を検証・統合して app/data.js を作る。"""
import json, glob, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cards, ids, errs = [], set(), []
for f in sorted(glob.glob(os.path.join(ROOT, "questions", "*.json"))):
    try:
        data = json.load(open(f, encoding="utf-8"))
    except Exception as e:
        errs.append(f"{f}: JSON error {e}"); continue
    for c in data:
        cid = c.get("id")
        if not cid or not c.get("term") or not c.get("variants"):
            errs.append(f"{os.path.basename(f)}: missing id/term/variants: {cid}"); continue
        if cid in ids:
            n = 2
            while f"{cid}-{n}" in ids: n += 1
            c["id"] = cid = f"{cid}-{n}"
        good = []
        for v in c["variants"]:
            seg, w = v.get("segments"), v.get("wrong", -1)
            if not isinstance(seg, list) or len(seg) < 2 or not isinstance(w, int) or w >= len(seg) or w < -1:
                errs.append(f"{cid}: bad variant {str(v)[:80]}"); continue
            if w >= 0 and not v.get("fix"):
                errs.append(f"{cid}: wrong variant without fix"); continue
            good.append(v)
        if not good: continue
        c["variants"] = good
        ids.add(cid); cards.append(c)
out = os.path.join(ROOT, "app", "data.js")
with open(out, "w", encoding="utf-8") as fp:
    fp.write("window.QUESTIONS=" + json.dumps(cards, ensure_ascii=False, separators=(",", ":")) + ";\n")
nv = sum(len(c["variants"]) for c in cards)
print(f"cards={len(cards)} variants={nv} terms={len({c['term'] for c in cards})} -> {out}")
for e in errs[:50]: print("WARN", e, file=sys.stderr)
if len(errs) > 50: print(f"WARN ... {len(errs)-50} more", file=sys.stderr)
