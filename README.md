# ✨ EriSkin AI - セットアップ手順書

完全初心者向けの、アプリの動かし方ガイドです。

---

## 📁 ファイル構成

以下の2つのファイルを**同じフォルダ**に置いてください：

```
EriSkinAI/           ← 好きな名前のフォルダ
├── app.py           ← アプリ本体
└── products.json    ← 商品データベース
```

---

## 🖥️ インストール手順（初回のみ）

### ステップ1：Pythonをインストール

1. https://www.python.org/downloads/ を開く
2. 「Download Python 3.x.x」ボタンをクリック
3. ダウンロードしたファイルをダブルクリックして実行
4. **「Add Python to PATH」にチェックを入れて**からインストール

### ステップ2：Streamlitをインストール

ターミナル（Mac）またはコマンドプロンプト（Windows）を開いて、以下を入力：

```
pip install streamlit
```

Enterキーを押して少し待つ。「Successfully installed」と出ればOK！

---

## 🚀 アプリの起動方法

### ステップ1：ターミナルを開く
- **Mac**：「Spotlight」（⌘+スペース）→「ターミナル」と検索
- **Windows**：「スタートメニュー」→「cmd」または「コマンドプロンプト」

### ステップ2：フォルダに移動

```bash
cd /Users/あなたの名前/EriSkinAI
```

（Windowsの場合）
```
cd C:\Users\あなたの名前\EriSkinAI
```

### ステップ3：アプリを起動！

```
streamlit run app.py
```

Enterキーを押すと、自動的にブラウザが開きます 🎉

---

## ❓ よくある問題と解決策

### 「streamlit: command not found」と出た場合
```
python -m streamlit run app.py
```
↑ これを試してください

### ブラウザが開かない場合
ターミナルに表示された `http://localhost:8501` をブラウザにコピーして開く

### products.jsonが見つからないエラー
app.py と products.json が同じフォルダにあるか確認してください

---

## 🎯 使い方の流れ

1. **🔍 肌診断** → 20問に答える（5〜10分）
2. **📋 ルーティン登録** → 今使っているスキンケアを入力
3. **💡 おすすめを見る** → あなたに合った商品をチェック
4. **🔄 部分入れ替えモード** → 「洗顔だけ変えたい！」というときに使用

---

## 🌸 今後追加できる機能

「app.pyに〇〇機能を追加して」とClaude AIに頼むと拡張できます：

- [ ] AIによる自動コメント生成（Anthropic API連携）
- [ ] 画像付き商品カード
- [ ] スキンケア記録カレンダー
- [ ] Before/After写真記録
- [ ] SNS共有用画像生成

---

*EriSkin AI MVP v1.0 - 頑張って素敵な肌を育てましょう！✨*
