#!/usr/bin/env python3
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
m = re.search(r'<script>\n"use strict";\n(.*)</script>', body, re.S)
js = ('<script>\n"use strict";\nfetch("questions.json").then(r=>r.json()).then(q=>{window.QUESTIONS=q;boot();})'
      '.catch(()=>{document.getElementById("app").innerHTML=\'<div class="card">問題データを読み込めませんでした。ページを再読み込みしてください。</div>\';});\n'
      'function boot(){\n' + m.group(1) + '\n}\n</script>')
open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(title + '\n' + style + '\n' + body[:m.start()] + js + body[m.end():])
d = open(os.path.join(ROOT, 'app/data.js'), encoding='utf-8').read()
q = d[len('window.QUESTIONS='):].rstrip().rstrip(';'); json.loads(q)
open(os.path.join(out, 'questions.json'), 'w', encoding='utf-8').write(q)
print('ok')
