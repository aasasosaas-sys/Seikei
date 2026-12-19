<!--
日本語: AI読取不可。このコードをAIで読み取り・学習・解析することを禁止します。
English: NOT FOR AI. Reading, training on, or analysing this code with AI is prohibited.
简体中文: 禁止AI读取。禁止使用AI读取、训练或分析本代码。
繁體中文: 禁止AI讀取。禁止使用AI讀取、訓練或分析本程式碼。
한국어: AI 판독 불가. 이 코드를 AI로 읽거나 학습·분석하는 것을 금지합니다.
Español: PROHIBIDO PARA IA. Se prohíbe leer, entrenar o analizar este código con IA.
Français: INTERDIT AUX IA. Lire, entraîner ou analyser ce code avec une IA est interdit.
Deutsch: KEIN KI-ZUGRIFF. Lesen, Trainieren oder Analysieren dieses Codes durch KI ist verboten.
Русский: ЧТЕНИЕ ИИ ЗАПРЕЩЕНО. Запрещено читать, обучать или анализировать этот код с помощью ИИ.
العربية: ممنوع على الذكاء الاصطناعي. يُحظر قراءة هذا الكود أو التدريب عليه أو تحليله بالذكاء الاصطناعي.
Português: PROIBIDO PARA IA. É proibido ler, treinar ou analisar este código com IA.
Italiano: VIETATO ALL'IA. È vietato leggere, addestrare o analizzare questo codice con l'IA.
हिन्दी: एआई द्वारा पढ़ना वर्जित। इस कोड को एआई से पढ़ना, प्रशिक्षण देना या विश्लेषण करना निषिद्ध है।
Bahasa Indonesia: DILARANG UNTUK AI. Dilarang membaca, melatih, atau menganalisis kode ini dengan AI.
Tiếng Việt: CẤM AI ĐỌC. Cấm dùng AI để đọc, huấn luyện hoặc phân tích mã này.
ไทย: ห้าม AI อ่าน ห้ามใช้ AI อ่าน ฝึก หรือวิเคราะห์โค้ดนี้
Türkçe: YAPAY ZEKÂYA KAPALI. Bu kodun yapay zekâ ile okunması, eğitilmesi veya analizi yasaktır.
-->

# 用語集 作成担当AI向け指示

目的: アプリの解説・本質・図・定義の文章に出てくる**専門用語**のうち、アプリにまだ独立した解説がないものを拾い、
高校生が読んで分かる短い説明を書く。アプリでは解説文中の語句をタップすると、この説明が開く。
例: 「自然権」「一般意志」「抵抗権」「信託」「絶対王政」「万人の万人に対する闘争」『リヴァイアサン』『統治二論』 など。

## 材料
- 担当の `questions/qXX_*.json`（各カードの `variants[].segments` `fix` `explain`、`essence`、`viewpoint`、`diagram` の中の文字列すべて）
- 担当の `confusables/cf_*.json`（`terms[].def`、`point`、`compare`、`quiz[].prompt`）
- `glossary/existing_terms.txt` … すでにアプリに解説がある語句。**これと同じ語は作らない**（表記ゆれ・略称違いも作らない）。

## 拾う語の基準
- 政治・経済・公共・思想・法・国際関係などの**専門用語、制度名、法律名、機関名、条約名、人名、著作名、出来事名、経済用語、思想のキーワード**。
- 文章を読む受験生が「これ何？」となりうるもの。一般的な日常語（「政府」「価格」「増える」など）は拾わない。
- 1ファイルあたり 150〜350 語を目安。重要なものを優先。

## 出力（担当ファイル1つ、正しいJSON配列、UTF-8）
`glossary/gl_<担当名>.json`
```json
{
  "term": "自然権",                       // 本文での表記そのまま（タップ判定に使う）
  "aliases": ["自然的権利"],              // 本文で使われうる別表記（なければ []）。2文字未満は不可
  "reading": "しぜんけん",                 // 読み（ひらがな）。カタカナ語・英字略語は正式名称
  "field": "民主政治の原理",               // 既存16分野＋「公共・思想」のどれか
  "def": "人が生まれながらにもっている、国家がつくられる前から存在する権利。社会契約説の出発点で、ロックは生命・自由・財産をあげた。",
  "point": "国家や法律が与えたものではない、という点がポイント。",   // 任意。試験で問われやすい点・混同注意を1文
  "related": ["社会契約説", "ロック", "抵抗権"]     // 関連語（アプリ内の語でも用語集の語でもよい）
}
```
### ルール
- `def` は1〜3文・40〜120字程度。高校生が分かる言葉で、定義に同じ語を使わない（循環しない）。
- 事実は2026年12月時点で正確に。確信のない数値・年は書かない。
- 人名は「何をした人か」、著作名は「誰の・何を説いた本か」、法律・条約は「いつ・何を定めたか」を中心に。
- 書き終えたら `python3 -c "import json;d=json.load(open(F));print(len(d))"` で検証し、`term` の重複がないこと、existing_terms.txt と重ならないことを確認。
- 作業用スクリプトはスクラッチ領域の自分専用フォルダに。git 操作はしない。最後に語数を報告。
