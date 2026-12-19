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
"""app/index.html と app/data.js から、Claude の Artifact 公開用ページ（index.html＋questions.json）を作る。
使い方: python3 tools/build_artifact.py <出力フォルダ>"""
import re, sys, json, os
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
h = open(os.path.join(ROOT, 'app/index.html'), encoding='utf-8').read()
head = re.search(r'<head>(.*?)</head>', h, re.S).group(1)
body = re.search(r'<body>(.*)</body>', h, re.S).group(1)
title = re.search(r'<title>.*?</title>', head).group(0)
style = re.search(r'<style>.*?</style>', head, re.S).group(0).replace(
    'header{position:sticky;top:0;', 'header{position:sticky;top:env(safe-area-inset-top,0px);')
body = body.replace('<script src="data.js"></script>\n', '')
body = re.sub(r'<script src="https://cdn.jsdelivr.net/npm/@supabase[^"]*"></script>\n', '', body)
head_links = "".join(re.findall(r'<link rel="stylesheet"[^>]*>', head))
m = re.search(r'<script>\n"use strict";\n(.*)</script>', body, re.S)
js = ('<script>\n"use strict";\nwindow.SEIKEI_NO_SYNC=true;\nfetch("questions.json").then(r=>r.json()).then(q=>{window.QUESTIONS=q.questions;window.CONFUSABLES=q.confusables;window.GLOSSARY=q.glossary;boot();})'
      '.catch(()=>{document.getElementById("app").innerHTML=\'<div class="card">問題データを読み込めませんでした。ページを再読み込みしてください。</div>\';});\n'
      'function boot(){\n' + m.group(1) + '\n}\n</script>')
open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(title + '\n' + head_links + '\n' + style + '\n' + body[:m.start()] + js + body[m.end():])
d = [l for l in open(os.path.join(ROOT, 'app/data.js'), encoding='utf-8').read().splitlines() if l.startswith('window.')]
qs = json.loads(d[0][len('window.QUESTIONS='):].rstrip(';'))
cf = json.loads(d[1][len('window.CONFUSABLES='):].rstrip(';')) if len(d) > 1 else []
gl = json.loads(d[2][len('window.GLOSSARY='):].rstrip(';')) if len(d) > 2 else []
json.dump({"questions": qs, "confusables": cf, "glossary": gl}, open(os.path.join(out, 'questions.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(",", ":"))
import shutil
wd = os.path.join(out, 'why'); shutil.rmtree(wd, ignore_errors=True)
shutil.copytree(os.path.join(ROOT, 'app/why'), wd)
shutil.copy(os.path.join(ROOT, 'app/flows.json'), os.path.join(out, 'flows.json'))
print('ok')
