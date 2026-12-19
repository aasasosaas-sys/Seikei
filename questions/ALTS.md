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

# ハイレベルモード用「誤った訂正」作成 担当AI向け指示

アプリのハイレベルモードでは、誤文の誤り部分（下線部）を正しく当てたあと、
「下線部を正しく直すとどれ？」の4択が出る。選択肢は **正しい訂正（`fix`）1つ＋誤った訂正3つ**。
この「誤った訂正3つ」を、担当ファイルの**すべての誤文**（`wrong` が 0 以上のバリエーション）に `alts` として書き足す。

## 書き足す形
```json
{"segments": ["国政調査権は", "両院協議会が", "行使し、", "証人の出頭や記録の提出を求めることができる。"],
 "wrong": 1, "fix": "衆議院と参議院がそれぞれ", "trap": "主体のすり替え", "explain": "…",
 "alts": ["内閣が国会の承認を得て", "衆議院だけが", "最高裁判所の許可を得た議院が"]}
```

## alts のルール（品質が命）
- ちょうど3つ。どれも `segments[wrong]` の位置にそのまま入れて**文として自然につながる**形（語尾・助詞・句読点を `fix` と同じ形に）。
- 3つとも、入れると**事実として誤った文**になること。正しい訂正の言い換え・部分的に正しいものは不可。
- 元の誤り（`segments[wrong]` そのもの）や `fix` と同じ・ほぼ同じ文は不可。3つどうしも重複させない。
- **もっともらしいこと**：その語句で受験生が実際に取り違える方向で作る（主体の入れ替え、似た制度・機関・条約・人物、数値・年・割合のずらし、効果の向きの逆、原則と例外の逆、範囲の言い過ぎ など）。`trap` や `explain`、カードの `viewpoint` を参考に。
- 長さは `fix` と同程度にそろえる（1つだけ極端に長い・短いと答えがばれる）。
- 確信のない事実で「誤り」を作らない（たまたま正しくなる危険があるもの・時事で変わりうるものは避ける）。

## 手順
- 担当ファイルを読み、誤文ごとに alts を作る（正文には何も足さない）。他のキー・順序・値は一切変えない。
- 一時ファイルに書いてから os.replace で置き換える。途中保存してもよい（ファイルは常に正しいJSONに保つ）。
- 最後に検証：全誤文に alts が3つあるか、各 alt が fix・元の誤りと異なるか、`python3 /home/user/Seikei/tools/build.py` が通るか。
- 作業用スクリプトはスクラッチ領域の自分専用フォルダに。担当ファイル以外は触らない。git 操作はしない。最後に件数を報告。
