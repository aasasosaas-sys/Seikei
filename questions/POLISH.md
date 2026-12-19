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

# 仕上げ担当AI向け指示（フェーズ3）

担当の `questions/qXX_*.json` 1ファイルを点検・改善する。構造（id・field・term・viewpoint・segments・wrong の位置）は原則変えない。

## やること
1. **解説 explain の充実**: すべてのバリエーションに、1〜2文（目安40〜90字）で「なぜ正しいのか／なぜ誤りなのか」を書く。
   - 誤文: 下線部の何がどう違うのか＋正しい知識の根拠（条文・年・仕組み・因果）。「〜ではない。」だけで終わらせない。
   - 正文: その記述が成り立つ理由・覚え方の軸。「正しい記述。」のような定型句は禁止。
   - 空欄・自動生成風の文（「誤りは『…』の部分。正しくは『…』（〇〇）。」など）はすべて書き直す。
2. **事実確認**: 2026年11月時点の制度・数値として正しいか点検し、誤りは直す。誤文は「誤りが1つの segment にだけある」「その segment を fix に置き換えると完全に正しい文になる」こと、正文は全体が正しいことを1文ずつ確かめる。確信が持てない時事的な数値は、数値を出さない書き方に変える。
3. **丸写しチェック**: `analysis/20*.json` と `analysis/kokyo.json` の original_wrong（過去問選択肢の要旨）と、ほぼ文ごと同じ文があれば言い換える。事実を正しく書けば必然的に同じ言い回しになる部分は、そのままでよい（ユーザー了承済み）。
4. **essence**（本質）: 1〜2文で「なぜそうなるのか」が伝わるかを確認し、弱ければ書き直す。

## 守ること
- JSON は一時ファイルに書いてから os.replace で置き換える。最後に `python3 -c "import json;json.load(open(F))"` で検証し、`python3 /home/user/Seikei/tools/build.py` がエラーなく通ることを確認する。
- 作業用スクリプトはスクラッチ領域の**自分専用フォルダ**（例 `scratchpad/polish_qXX/`）に置く。他のフォルダのファイルは触らない。
- 担当ファイル以外は触らない。git 操作はしない。
- 最後に、直した事実誤りの一覧（あれば）と、書き直した解説の件数を短く報告する。
