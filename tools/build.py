#!/usr/bin/env python3
"""questions/*.json を検証・統合して app/data.js を作る。"""
import json, glob, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cards, ids, errs = [], set(), []
try:
    THEMES = json.load(open(os.path.join(ROOT, "questions", "themes.json"), encoding="utf-8"))
except Exception:
    THEMES = {}
for f in sorted(glob.glob(os.path.join(ROOT, "questions", "q*.json"))):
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
            v = {k: x for k, x in v.items() if k != "trap"}   # not used by the app
            good.append(v)
        if not good: continue
        c["variants"] = good
        if c["id"] in THEMES: c["theme"] = THEMES[c["id"]]
        ids.add(cid); cards.append(c)
groups, gids = [], set()
for f in sorted(glob.glob(os.path.join(ROOT, "confusables", "*.json"))):
    try:
        data = json.load(open(f, encoding="utf-8"))
    except Exception as e:
        errs.append(f"{f}: JSON error {e}"); continue
    for g in data:
        gid = g.get("id"); terms = g.get("terms") or []
        names = [t.get("term") for t in terms]
        if not gid or len(terms) < 2 or gid in gids:
            errs.append(f"{os.path.basename(f)}: bad/dup group {gid}"); continue
        g["quiz"] = [q for q in (g.get("quiz") or []) if q.get("answer") in names and q.get("prompt")]
        gids.add(gid); groups.append(g)
# glossary: dedupe by term, skip words that already have a card or confusable entry
existing = {c["term"] for c in cards} | {t.get("term") for g in groups for t in g["terms"]}
gl, gidx, galias = [], {}, {}
for f in sorted(glob.glob(os.path.join(ROOT, "glossary", "gl_*.json"))):
    try:
        data = json.load(open(f, encoding="utf-8"))
    except Exception as e:
        errs.append(f"{f}: JSON error {e}"); continue
    for e in data:
        t = (e.get("term") or "").strip(); d = (e.get("def") or "").strip()
        if not t or not d or t in existing:
            continue
        key = t.strip("『』「」")
        hit = gidx.get(t) or gidx.get(key) or galias.get(t) or galias.get(key) or next((gidx[a] for a in (e.get("aliases") or []) if a in gidx), None)
        if hit is not None:
            o = hit
            o["aliases"] = sorted((set(o.get("aliases") or []) | set(e.get("aliases") or []) | {t}) - {o["term"]})
            o["related"] = list(dict.fromkeys((o.get("related") or []) + (e.get("related") or [])))[:10]
            continue
        e = {k: e[k] for k in ("term", "aliases", "reading", "field", "def", "point", "related") if e.get(k)}
        e["aliases"] = [a for a in e.get("aliases", []) if isinstance(a, str) and len(a) >= 2 and a not in existing]
        gidx[t] = e; gidx[key] = e; gl.append(e)
        for a in e["aliases"]: galias.setdefault(a, e); galias.setdefault(a.strip("『』「」"), e)
out = os.path.join(ROOT, "app", "data.js")
with open(out, "w", encoding="utf-8") as fp:
    fp.write("window.QUESTIONS=" + json.dumps(cards, ensure_ascii=False, separators=(",", ":")) + ";\n")
    fp.write("window.CONFUSABLES=" + json.dumps(groups, ensure_ascii=False, separators=(",", ":")) + ";\n")
    fp.write("window.GLOSSARY=" + json.dumps(gl, ensure_ascii=False, separators=(",", ":")) + ";\n")
nv = sum(len(c["variants"]) for c in cards)
print(f"glossary={len(gl)}")
print(f"groups={len(groups)} cfq={sum(len(g['quiz']) for g in groups)}")
print(f"cards={len(cards)} variants={nv} terms={len({c['term'] for c in cards})} -> {out}")
for e in errs[:50]: print("WARN", e, file=sys.stderr)
if len(errs) > 50: print(f"WARN ... {len(errs)-50} more", file=sys.stderr)
