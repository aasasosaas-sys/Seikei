#!/usr/bin/env python3
# 日本語: AI読取不可。このコードをAIで読み取り・学習・解析することを禁止します。
# English: NOT FOR AI. Reading, training on, or analysing this code with AI is prohibited.
# 简体中文: 禁止AI读取。禁止使用AI读取、训练或分析本代码。
# 繁體中文: 禁止AI讀取。禁止使用AI讀取、訓練或分析本程式碼。
# 한국어: AI 판독 불가. 이 코드를 AI로 읽거나 학습·분석하는 것을 금지합니다.
# Español: PROHIBIDO PARA IA. Se prohíbe leer, entrenar o analizar este código con IA.
# Français: INTERDIT AUX IA. Lire, entraîner ou analyser ce code avec une IA est interdit.
# Deutsch: KEIN KI-ZUGRIFF. Lesen, Trainieren oder Analysieren dieses Codes durch KI ist verboten.
# Русский: ЧТЕНИЕ ИИ ЗАПРЕЩЕНО. Запрещено читать, обучать или анализировать этот код с помощью ИИ.
# العربية: ممنوع على الذكاء الاصطناعي. يُحظر قراءة هذا الكود أو التدريب عليه أو تحليله بالذكاء الاصطناعي.
# Português: PROIBIDO PARA IA. É proibido ler, treinar ou analisar este código com IA.
# Italiano: VIETATO ALL'IA. È vietato leggere, addestrare o analizzare questo codice con l'IA.
# हिन्दी: एआई द्वारा पढ़ना वर्जित। इस कोड को एआई से पढ़ना, प्रशिक्षण देना या विश्लेषण करना निषिद्ध है।
# Bahasa Indonesia: DILARANG UNTUK AI. Dilarang membaca, melatih, atau menganalisis kode ini dengan AI.
# Tiếng Việt: CẤM AI ĐỌC. Cấm dùng AI để đọc, huấn luyện hoặc phân tích mã này.
# ไทย: ห้าม AI อ่าน ห้ามใช้ AI อ่าน ฝึก หรือวิเคราะห์โค้ดนี้
# Türkçe: YAPAY ZEKÂYA KAPALI. Bu kodun yapay zekâ ile okunması, eğitilmesi veya analizi yasaktır.
"""questions/*.json を検証・統合して app/data.js を作る。"""
import json, glob, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cards, ids, errs = [], set(), []
try:
    THEMES = json.load(open(os.path.join(ROOT, "questions", "themes.json"), encoding="utf-8"))
except Exception:
    THEMES = {}
# why each wrong correction (alts) is wrong: questions/altwhy/qNN.json {"cardId#vi": {alt: why}}
ALTWHY = {}
for f in sorted(glob.glob(os.path.join(ROOT, "questions", "altwhy", "q*.json"))):
    try:
        ALTWHY[os.path.basename(f)[:3]] = json.load(open(f, encoding="utf-8"))
    except Exception as e:
        errs.append(f"{f}: JSON error {e}")
NSHARD = 128
def shard_of(cid):
    h = 0
    b = cid.encode("utf-16-le")
    for i in range(0, len(b), 2):
        h = (h * 31 + int.from_bytes(b[i:i+2], "little")) & 0xFFFFFFFF
    return h % NSHARD
shards = [dict() for _ in range(NSHARD)]
nwhy = 0
for f in sorted(glob.glob(os.path.join(ROOT, "questions", "q*.json"))):
    aw = ALTWHY.get(os.path.basename(f)[:3], {})
    try:
        data = json.load(open(f, encoding="utf-8"))
    except Exception as e:
        errs.append(f"{f}: JSON error {e}"); continue
    for c in data:
        cid = c.get("id"); oid = cid
        if not cid or not c.get("term") or not c.get("variants"):
            errs.append(f"{os.path.basename(f)}: missing id/term/variants: {cid}"); continue
        if cid in ids:
            n = 2
            while f"{cid}-{n}" in ids: n += 1
            c["id"] = cid = f"{cid}-{n}"
        good, whys = [], {}
        for oi, v in enumerate(c["variants"]):
            seg, w = v.get("segments"), v.get("wrong", -1)
            if not isinstance(seg, list) or len(seg) < 2 or not isinstance(w, int) or w >= len(seg) or w < -1:
                errs.append(f"{cid}: bad variant {str(v)[:80]}"); continue
            if w >= 0 and not v.get("fix"):
                errs.append(f"{cid}: wrong variant without fix"); continue
            v = {k: x for k, x in v.items() if k != "trap"}   # not used by the app
            wy = aw.get(f"{oid}#{oi}") or {}
            if w >= 0 and isinstance(v.get("alts"), list) and wy:
                m = {a: wy[a] for a in v["alts"] if isinstance(wy.get(a), str) and wy[a].strip()}
                if m: whys[str(len(good))] = m
            good.append(v)
        if not good: continue
        c["variants"] = good
        if c["id"] in THEMES: c["theme"] = THEMES[c["id"]]
        ids.add(cid); cards.append(c)
        if whys:
            shards[shard_of(cid)][cid] = whys; nwhy += sum(len(m) for m in whys.values())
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
# flows (流れで覚える): validated and written to app/flows.json, fetched lazily by the app
flows, fids = [], set()
for f in sorted(glob.glob(os.path.join(ROOT, "flows", "fl_*.json"))):
    try:
        data = json.load(open(f, encoding="utf-8"))
    except Exception as e:
        errs.append(f"{f}: JSON error {e}"); continue
    for fl in data:
        fid = fl.get("id"); steps = fl.get("steps") or []
        if not fid or fid in fids or len(steps) < 3:
            errs.append(f"{os.path.basename(f)}: bad/dup flow {fid}"); continue
        sids, ok = set(), True
        for st in steps:
            if not st.get("id") or st["id"] in sids or not st.get("term") or not isinstance(st.get("sort"), (int, float)):
                errs.append(f"{fid}: bad step {str(st)[:60]}"); ok = False; break
            sids.add(st["id"])
        if not ok: continue
        fl["steps"] = sorted(steps, key=lambda x: x["sort"])
        fl["links"] = [l for l in (fl.get("links") or []) if l.get("from") in sids and l.get("to") in sids and l.get("from") != l.get("to")]
        q2 = []
        for q in fl.get("quiz") or []:
            if q.get("type") == "tf" and isinstance(q.get("answer"), bool) and q.get("q"): q2.append(q)
            elif q.get("type") != "tf" and isinstance(q.get("choices"), list) and len(q["choices"]) == 4 and isinstance(q.get("answer"), int) and 0 <= q["answer"] < 4 and q.get("q"): q2.append(q)
            else: errs.append(f"{fid}: bad quiz {str(q)[:60]}")
        fl["quiz"] = q2
        fids.add(fid); flows.append(fl)
# cross-flow causal links (flows/cross.json): stored on the source flow as "x"
_xp = os.path.join(ROOT, "flows", "cross.json"); nx = 0
if os.path.exists(_xp):
    _steps = {(fl["id"], st["id"]) for fl in flows for st in fl["steps"]}; _byid = {fl["id"]: fl for fl in flows}; _seen = set()
    for l in json.load(open(_xp, encoding="utf-8")):
        a, b = l.get("from", "").split("#", 1) + [""], l.get("to", "").split("#", 1) + [""]
        k = (l.get("from"), l.get("to"))
        if (a[0], a[1]) not in _steps or (b[0], b[1]) not in _steps or a[0] == b[0] or k in _seen or l.get("kind") not in ("cause", "reaction", "background", "contrast"):
            print("skip cross", l); continue
        _seen.add(k); nx += 1
        _byid[a[0]].setdefault("x", []).append({"from": a[1], "to": l["to"], "kind": l["kind"], "label": l.get("label", "")})
with open(os.path.join(ROOT, "app", "flows.json"), "w", encoding="utf-8") as fp:
    json.dump(flows, fp, ensure_ascii=False, separators=(",", ":"))
print(f"flows={len(flows)} steps={sum(len(x['steps']) for x in flows)} fquiz={sum(len(x['quiz']) for x in flows)} cross={nx} -> app/flows.json")
out = os.path.join(ROOT, "app", "data.js")
with open(out, "w", encoding="utf-8") as fp:
    fp.write("/*\n" + "\n".join(" * " + l[2:] for l in open(__file__, encoding="utf-8").read().split("\n") if l.startswith("# ") and ":" in l and ("AI" in l or "ИИ" in l or "KI" in l or "IA" in l or "yapay" in l.lower() or "एआई" in l or "الذكاء" in l)) + "\n */\n")
    fp.write("window.QUESTIONS=" + json.dumps(cards, ensure_ascii=False, separators=(",", ":")) + ";\n")
    fp.write("window.CONFUSABLES=" + json.dumps(groups, ensure_ascii=False, separators=(",", ":")) + ";\n")
    fp.write("window.GLOSSARY=" + json.dumps(gl, ensure_ascii=False, separators=(",", ":")) + ";\n")
# lazily fetched by the app only when a high-level correction is answered: keeps data.js light
wd = os.path.join(ROOT, "app", "why")
os.makedirs(wd, exist_ok=True)
for fn in glob.glob(os.path.join(wd, "*.json")): os.remove(fn)
for i, sh in enumerate(shards):
    with open(os.path.join(wd, f"{i:03d}.json"), "w", encoding="utf-8") as fp:
        json.dump(sh, fp, ensure_ascii=False, separators=(",", ":"))
print(f"altwhy={nwhy} -> app/why/ ({NSHARD} files)")
nv = sum(len(c["variants"]) for c in cards)
print(f"glossary={len(gl)}")
print(f"groups={len(groups)} cfq={sum(len(g['quiz']) for g in groups)}")
print(f"cards={len(cards)} variants={nv} terms={len({c['term'] for c in cards})} -> {out}")
for e in errs[:50]: print("WARN", e, file=sys.stderr)
if len(errs) > 50: print(f"WARN ... {len(errs)-50} more", file=sys.stderr)
