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

# 政経 正誤ドリル

共通テスト（センター試験）「政治・経済」の過去問 2010〜2026年度（本試・追試）を分析し、
「どの語句の、どの意味が狙われているか」をもとに作ったオリジナルの正誤問題アプリです。

## 使い方
- **Web版**: https://aasasosaas-sys.github.io/Seikei/ を開くだけで使えます（スマホ可）。
- `app/index.html` をブラウザで開くだけで動きます（`app/data.js` と同じフォルダに置く）。
- 語句と説明文が出る → ○（正しい）か ×（誤り）を選ぶ。
- × を選んだら、**間違っている部分をタップ**。場所まで当てて完全正解。
- 解説では誤り部分に下線、正しい表現、本質の一言、図解、過去問での出題年度が表示されます。
- 「別パターン」で同じ語句の、誤り箇所を変えた文を続けて解けます。
- 学習記録はブラウザ内に保存。IDとパスワードで登録・ログインすると端末間で同期（Supabase、メールアドレス不要）。
- 「検索」タブ: 語句・まぎらわしい語句をまとめて検索（大文字小文字・全角半角・ひらがなカタカナを区別しない）。結果から説明を読んでそのまま演習。
- 「まぎらわしい」タブ: 混同しやすい語句のグループ一覧と、説明文から語句を選ぶ4択。
- 間隔反復: 間違えた問題は翌日、正解するたびに間隔をのばして「今日の復習」に再出題。

## フォルダ

| パス | 中身 |
|---|---|
| `analysis/YYYY.md` | 年度別の分析レポート（設問ごとの論点・誤りの作り方・年度の傾向） |
| `analysis/YYYY.json` | 分析レコード（語句・狙われた視点・正しい知識・誤りの作り方） |
| `analysis/BRIEF.md` | 分析の指示書 |
| `questions/*.json` | 分野別のオリジナル問題（語句×視点ごとに複数バリエーション＋図解） |
| `questions/BRIEF.md` | 問題作成の指示書 |
| `confusables/*.json` | まぎらわしい語句集（グループ・見分けるポイント・比較表・4択問題） |
| `tools/build.py` | `questions/*.json` を検証・統合して `app/data.js` を作る |

## 問題データの再生成
```bash
python3 tools/build.py
```

## Web版（Claude Artifact）
`python3 tools/build_artifact.py <出力フォルダ>` で公開用の `index.html` と `questions.json` を作れます。
