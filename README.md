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
- 学習記録はブラウザ内（localStorage）に保存。苦手のみ・未学習のみ・頻出のみで出題できます。

## フォルダ

| パス | 中身 |
|---|---|
| `analysis/YYYY.md` | 年度別の分析レポート（設問ごとの論点・誤りの作り方・年度の傾向） |
| `analysis/YYYY.json` | 分析レコード（語句・狙われた視点・正しい知識・誤りの作り方） |
| `analysis/BRIEF.md` | 分析の指示書 |
| `questions/*.json` | 分野別のオリジナル問題（語句×視点ごとに複数バリエーション＋図解） |
| `questions/BRIEF.md` | 問題作成の指示書 |
| `tools/build.py` | `questions/*.json` を検証・統合して `app/data.js` を作る |

## 問題データの再生成
```bash
python3 tools/build.py
```

## Web版（Claude Artifact）
`python3 tools/build_artifact.py <出力フォルダ>` で公開用の `index.html` と `questions.json` を作れます。
