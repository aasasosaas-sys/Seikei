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

# ハイレベルモード「誤った訂正の理由」作成 担当AI向け指示

ハイレベルモードでは、誤文の下線部を当てたあと「下線部を正しく直すとどれ？」の4択が出る
（正しい訂正 `fix` 1つ＋誤った訂正 `alts` 3つ）。受験生が `alts` のどれかを選んで間違えたとき、
**その選択肢の何が違うのか**を短く示す文を作る。

## 出力先（問題ファイルは一切変更しない）
担当の `questions/qNN_*.json` を読み、`questions/altwhy/qNN.json` を新しく作る。形式：
```json
{
  "<カードid>#<バリエーション番号(0始まり)>": {
    "<alts の文字列そのまま>": "<その選択肢が違う理由>",
    "...": "...",
    "...": "..."
  }
}
```
- `alts` を持つ誤文（`wrong` ≥ 0）すべてについて、3つの alt それぞれに理由を1つずつ。キーの alt 文字列は**一字一句そのまま**。

## 理由文のルール
- 1文〜2文、40〜90字程度。です・ます調にしない（「〜は…。実際は〜。」の常体）。
- **その選択肢固有のズレ**を言う：何と取り違えているか（主体・機関・制度・数値・年・向き・範囲・原則と例外など）、そしてその内容が本当は何に当てはまるのか。
  - 良い例：「死票が『なくなる』のは言い過ぎ。当選者以外への票はすべて死票になるので、小選挙区制ではむしろ多い。」
  - 良い例：「国政調査権は各議院が独自に持つ権限で、内閣や国会の承認は要らない。内閣の権限と混同している。」
- 正解（fix）の説明や `explain` の丸写しで済ませない。3つの理由がほぼ同じ文になるのも不可。
- 選択肢の言い換えだけ（「〜ではないから誤り」）は不可。必ず根拠（正しい事実）を添える。
- 確信の持てない事実は書かない。時事で変わる数値は避けるか「〜時点」とぼかさず、原理で説明する。

## 手順
- 作業用スクリプトはスクラッチ領域の自分専用フォルダに置く。理由文は自分で考えて書く（機械的な定型文の量産は不可）。
- 途中保存してよい（一時ファイル → os.replace。常に正しいJSON）。
- 最後に検証：担当ファイルの全誤文×3 alt がそろっているか、キーの alt が alts と完全一致か、空や重複がないか。
- 担当ファイル以外は触らない。git 操作はしない。最後に件数を報告。
