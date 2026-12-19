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

# まぎらわしい語句集 作成担当AI向け指示

目的: 受験生が「ごっちゃになる」語句をグループにまとめ、違いが一目で分かる比較と、
「説明文 → グループ内の語句から正しいものを選ぶ」4択問題を作る。

## 材料
- `/home/user/Seikei/analysis/20*.json`・`kokyo.json`（過去問分析）。特に trap_type が「類似語の混同」「主体のすり替え」「国・制度の取り違え」「目的・理念の取り違え」「時期・順序の誤り」のレコードは、実際に過去問で混同を突かれた組み合わせ（term と wrong_part / related）。
- `/home/user/Seikei/questions/q*.json`（既存カード。語句名の表記をそろえる参考に）。
- 加えて、過去問に直接出ていなくても「人間がまず混同する」とあなたが判断した組み合わせも入れてよい（sources は [] にする）。

## グループの選び方
- 1グループ 2〜6語。「名前が似ている」「中身が似ている」「主体・数値・年が入れ替わりやすい」のどれか。
  例: APEC / TPP11 / RCEP / ASEAN、国政調査権 / 証人喚問 / 弾劾裁判、売りオペ / 買いオペ、リコール / 条例制定請求 / 事務監査請求、ホッブズ / ロック / ルソー、フロー / ストック、GDP / GNI / NI、直接金融 / 間接金融、応益負担 / 応能負担、最恵国待遇 / 内国民待遇、自治事務 / 法定受託事務、内閣不信任 / 問責決議、恵庭事件 / 長沼ナイキ / 砂川事件 など。
- 担当範囲で 40〜80 グループを目安。過去問で何度も混同を突かれたものを優先。

## 出力（担当ファイル1つ、正しいJSON配列、UTF-8）
```json
{
  "id": "cf-kokusai-apec",                 // cf-担当略号-英数字（重複不可）
  "area": "国際",                          // 政治 / 経済 / 国際 / 公共 のどれか
  "field": "国際経済",                     // 既存16分野＋「公共・思想」のどれか
  "title": "アジア太平洋の経済連携",         // グループ名（短く）
  "point": "APECは緩やかな協力の場（拘束力なし）、TPP11とRCEPは関税撤廃を約束する協定。米国はAPECにいるがTPP11にもRCEPにもいない。",  // 見分けるポイント 1〜2文
  "terms": [
    {"term": "APEC", "reading": "アジア太平洋経済協力", "def": "1989年発足。21の国・地域による緩やかな経済協力の枠組みで、決定に法的拘束力はない。"},
    {"term": "TPP11", "reading": "環太平洋パートナーシップに関する包括的及び先進的な協定", "def": "米国離脱後の11か国で2018年発効。高水準の関税撤廃とルール整備。2024年に英国が加入。"}
  ],
  "compare": {"headers": ["", "APEC", "TPP11", "RCEP"], "rows": [["性格", "協力の場", "協定", "協定"], ["米国", "参加", "不参加", "不参加"], ["中国", "参加", "不参加", "参加"]]},
  "quiz": [
    {"prompt": "21の国・地域が参加し、法的拘束力のない緩やかな協議で貿易・投資の自由化を進める枠組み。", "answer": "APEC"},
    {"prompt": "米国の離脱後、日本など11か国で発効した、高い水準の関税撤廃を定める協定。", "answer": "TPP11"}
  ],
  "sources": ["2019本試 第4問問2", "2023追試 第3問問5"]
}
```
### ルール
- `terms[].def` は1〜2文、その語の核心と「他とどこが違うか」が入るように。
- `compare` はグループ全員を列にし、違いが出る観点を2〜5行。
- `quiz`: グループの**各語につき1問以上**、合計2〜6問。prompt は答えの語句名を含めない説明文。選択肢はアプリがグループの terms から自動で作るので書かない。prompt はグループ内の他の語には当てはまらないように（紛らわしいが一意に決まる）。
- 過去問の文章は丸写ししない（事実上同じ言い回しになるのは可）。事実は2026年11月時点で正確に。確信のない数値は書かない。
- 他の担当と重複しそうな境界のグループ（例: 地方自治と憲法）は、担当範囲の field に属するものだけ作る。
- 書き終えたら `python3 -c "import json;d=json.load(open(F));print(len(d))"` で検証し、各 quiz の answer が terms のどれかと完全一致することを確認。作業用スクリプトはスクラッチ領域の自分専用フォルダに。git 操作はしない。最後にグループ数・問題数を報告。
