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

# 問題作成AI向け共通指示（フェーズ2）

材料: `/home/user/Seikei/analysis/20XX.json`（全年度。各レコードは「過去問で狙われた語句・視点・誤りの作り方」）。
担当分野（field）のレコードだけを全年度から集め、**語句（term）ごとにまとめて**オリジナル問題を作る。
過去問の文章をそのまま使わない。必ず自分で書いた文章にする（事実は正確に）。

## 方針（ユーザーの要望）
1. 形式は「語句＋説明文 → 正しいか誤りか」。誤りなら**誤り部分に下線**を引いて、どこがどう違うかを示す。
2. 同じ語句でも過去問で狙われた視点が違うものは、**視点（viewpoint）ごとに別のカード**にする。
3. 1つの視点についても、**誤り箇所を変えた複数のバリエーション**（正文1つ以上＋誤文2〜4つ）を作り、語句の理解を多面的に深める。
4. 解説は**図解**つき（下の diagram 形式）。丸暗記ではなく「なぜそうなるのか」という本質（essence）を書く。
5. 頻出（複数年度で出た・importance 3）の語句ほど視点・バリエーションを厚くする。1回しか出ていない語句も最低1カード。

## 出力
`/home/user/Seikei/questions/<担当ファイル名>.json` に次の形の配列を書く（正しいJSON、UTF-8）。

```json
{
  "id": "tochi-kokuseichosa-1",              // 分野略号-語句-連番（英数字とハイフン）
  "field": "統治機構",
  "term": "国政調査権",
  "viewpoint": "誰が持つ権限か・どこまで調べられるか",
  "essence": "国会が行政を監視するための道具。だから『各議院』が独立に持つが、裁判の中身には踏み込めない（司法権の独立）。",
  "sources": ["2012本試 第2問問4", "2019追試 第1問問6"],
  "frequency": 2,                             // 出題された年度数
  "variants": [
    {
      "segments": ["国政調査権は", "衆議院と参議院がそれぞれ", "行使でき、", "証人の出頭や記録の提出を求めることができる。"],
      "wrong": -1,                            // 正文なら -1
      "explain": "憲法62条。各議院が単独で行使できる。"
    },
    {
      "segments": ["国政調査権は", "両院協議会が", "行使し、", "証人の出頭や記録の提出を求めることができる。"],
      "wrong": 1,                             // segments の何番目が誤りか（0始まり）
      "fix": "衆議院と参議院がそれぞれ",       // 正しくはこう
      "trap": "主体のすり替え",
      "explain": "両院協議会は両院の議決が異なるときの調整機関で、調査権とは無関係。"
    }
  ],
  "diagram": { ... }                         // 下のどれか1つ（または配列で2つまで）
}
```

### segments のルール
- 文を3〜6個の意味のかたまりに区切る。誤文は**誤りがちょうど1つの segment に収まる**ようにする（アプリでは利用者が「間違っている部分」をタップして当てる）。
- 誤りの segment 以外は事実として正しいこと。誤りは1か所だけ。
- 同じ variants 内で、誤る場所（主体／数値／時期／効果の向き…）を変えて多面的に。正文も入れる（○も選べるように）。
- 過去問の trap_type を参考に「受験生が実際に引っかかる」誤りを作る。

### diagram 形式（アプリが描画する）
- `{"type":"flow","title":"…","steps":["日銀が国債を買う","市中に資金↑","金利↓","投資・消費↑"]}` … 因果・手続きの流れ
- `{"type":"compare","title":"…","headers":["","衆議院","参議院"],"rows":[["任期","4年（解散あり）","6年（3年ごと半数改選）"],["…","…","…"]]}` … 比較表
- `{"type":"timeline","title":"…","events":[{"year":"1947","label":"独占禁止法"},{"year":"1997","label":"持株会社 解禁"}]}`
- `{"type":"hub","title":"…","center":"国政調査権","items":[{"label":"証人喚問","note":"出頭・証言を求める"},{"label":"司法権の独立","note":"判決内容には干渉不可"}]}` … 中心語と関連語
- `{"type":"network","title":"三権分立","nodes":[{"id":"k","label":"国会","x":50,"y":15},{"id":"n","label":"内閣","x":15,"y":80},{"id":"s","label":"裁判所","x":85,"y":80}],"links":[{"from":"k","to":"n","label":"内閣不信任"},{"from":"n","to":"k","label":"解散"}]}` … x,y は0〜100の座標
- `{"type":"sd","title":"…","shift":"demand_right"}` … 需要供給曲線。shift は none / demand_right / demand_left / supply_right / supply_left
- `{"type":"axis","title":"…","left":"小さな政府","right":"大きな政府","items":[{"label":"夜警国家","pos":10},{"label":"福祉国家","pos":85}]}` … 両極の間に位置づける（pos 0〜100）
図は**その語句の本質（境界・因果・比較）が一目で分かるもの**を選ぶ。

## 品質
- 事実の正確さが最優先。法改正などで現在と違う知識は「現在」の事実で書き、explain に「以前は〜」と添える。
- 1語句につき1〜4カード、1カードにつき variants 3〜6個が目安。
- 書き終えたら `python3 -c "import json;d=json.load(open('<file>'));print(len(d))"` で JSON を検証し、
  各誤文で `wrong` が segments の範囲内か、正文に `fix` が無いかを確認する。
- git 操作はしない。他の担当ファイルは触らない。最後にカード数・バリエーション数を2〜3行で報告。
