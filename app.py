# ============================================================
# EriSkin AI - パーソナルスキンケアアドバイザー
# 作成者向けメモ：このファイルをapp.pyという名前で保存して
# ターミナルで「streamlit run app.py」と実行してください
# ============================================================

# 必要なライブラリを読み込む
import streamlit as st   # アプリの土台を作るライブラリ
import json              # JSONファイルを読み書きするライブラリ
import os                # ファイルの存在確認などに使うライブラリ
from datetime import datetime  # 日付・時刻を扱うライブラリ

# ============================================================
# ページの基本設定（一番最初に呼ぶ必要がある）
# ============================================================
st.set_page_config(
    page_title="EriSkin AI",        # ブラウザのタブに表示されるタイトル
    page_icon="✨",                  # タブのアイコン
    layout="wide",                   # 画面を広く使う
    initial_sidebar_state="expanded" # サイドバーを最初から開く
)

# ============================================================
# デザイン設定（CSSで見た目を整える）
# ============================================================
st.markdown("""
<style>
/* Google Fontsの読み込み */
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@300;400;500;700&family=Playfair+Display:wght@400;600&display=swap');

/* 全体の背景とフォント */
.stApp {
    background: linear-gradient(135deg, #fdf6f0 0%, #fde8e8 30%, #f0e6f6 60%, #e8f4fd 100%);
    font-family: 'Noto Sans JP', sans-serif;
}

/* メインコンテンツエリア */
.main .block-container {
    padding-top: 2rem;
    max-width: 900px;
}

/* サイドバーのデザイン */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #2d1b3d 0%, #1a0f2e 100%);
}

[data-testid="stSidebar"] .stMarkdown p,
[data-testid="stSidebar"] .stMarkdown h1,
[data-testid="stSidebar"] .stMarkdown h2,
[data-testid="stSidebar"] .stMarkdown h3 {
    color: #f8e8ff !important;
}

/* タイトル用スタイル */
.app-title {
    font-family: 'Playfair Display', serif;
    font-size: 2.8rem;
    background: linear-gradient(135deg, #c77dff, #ff6b9d, #ffa07a);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    text-align: center;
    margin-bottom: 0.2rem;
    font-weight: 600;
}

.app-subtitle {
    text-align: center;
    color: #9b7fa8;
    font-size: 0.95rem;
    margin-bottom: 1.5rem;
    font-weight: 300;
    letter-spacing: 0.1em;
}

/* カードデザイン */
.skin-card {
    background: rgba(255, 255, 255, 0.85);
    backdrop-filter: blur(10px);
    border-radius: 20px;
    padding: 1.5rem;
    margin: 0.8rem 0;
    border: 1px solid rgba(199, 125, 255, 0.2);
    box-shadow: 0 4px 20px rgba(199, 125, 255, 0.1);
}

/* 診断結果のカード */
.result-card {
    background: linear-gradient(135deg, rgba(255,255,255,0.95), rgba(248,232,255,0.95));
    border-radius: 20px;
    padding: 2rem;
    margin: 1rem 0;
    border: 2px solid rgba(199, 125, 255, 0.3);
    box-shadow: 0 8px 32px rgba(199, 125, 255, 0.15);
}

/* 商品カード */
.product-card {
    background: rgba(255, 255, 255, 0.9);
    border-radius: 16px;
    padding: 1.2rem;
    margin: 0.6rem 0;
    border-left: 4px solid #c77dff;
    box-shadow: 0 3px 15px rgba(0,0,0,0.05);
    transition: transform 0.2s ease;
}

/* ランクバッジ */
.rank-badge {
    display: inline-block;
    background: linear-gradient(135deg, #c77dff, #ff6b9d);
    color: white;
    border-radius: 20px;
    padding: 2px 12px;
    font-size: 0.8rem;
    font-weight: 500;
    margin-right: 0.5rem;
}

/* 成分タグ */
.ingredient-tag {
    display: inline-block;
    background: rgba(199, 125, 255, 0.15);
    color: #7b2d8b;
    border-radius: 12px;
    padding: 2px 10px;
    font-size: 0.8rem;
    margin: 2px;
    border: 1px solid rgba(199, 125, 255, 0.3);
}

/* セクションヘッダー */
.section-header {
    font-size: 1.4rem;
    font-weight: 700;
    color: #4a1060;
    margin: 1.5rem 0 1rem 0;
    padding-bottom: 0.5rem;
    border-bottom: 2px solid rgba(199, 125, 255, 0.3);
}

/* ステップ表示 */
.step-indicator {
    background: linear-gradient(135deg, #c77dff, #ff6b9d);
    color: white;
    border-radius: 50%;
    width: 32px;
    height: 32px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-weight: 700;
    margin-right: 0.5rem;
    font-size: 0.9rem;
}

/* 警告・注意ボックス */
.caution-box {
    background: linear-gradient(135deg, rgba(255, 200, 150, 0.3), rgba(255, 180, 180, 0.3));
    border: 1px solid rgba(255, 150, 100, 0.4);
    border-radius: 12px;
    padding: 1rem;
    margin: 0.5rem 0;
}

/* 成功ボックス */
.success-box {
    background: linear-gradient(135deg, rgba(150, 255, 200, 0.3), rgba(180, 220, 255, 0.3));
    border: 1px solid rgba(100, 200, 150, 0.4);
    border-radius: 12px;
    padding: 1rem;
    margin: 0.5rem 0;
}

/* ボタンスタイル */
.stButton > button {
    background: linear-gradient(135deg, #c77dff, #ff6b9d) !important;
    color: white !important;
    border: none !important;
    border-radius: 25px !important;
    padding: 0.6rem 2rem !important;
    font-family: 'Noto Sans JP', sans-serif !important;
    font-weight: 500 !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 4px 15px rgba(199, 125, 255, 0.3) !important;
}

.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 20px rgba(199, 125, 255, 0.5) !important;
}

/* 入力フォームスタイル */
.stTextInput > div > div > input,
.stSelectbox > div > div,
.stTextArea > div > div > textarea {
    border-radius: 12px !important;
    border: 1.5px solid rgba(199, 125, 255, 0.3) !important;
    font-family: 'Noto Sans JP', sans-serif !important;
}

/* ラジオボタン */
.stRadio > div {
    background: rgba(255,255,255,0.7);
    border-radius: 12px;
    padding: 0.5rem;
}

/* スライダー */
.stSlider > div > div > div {
    background: linear-gradient(135deg, #c77dff, #ff6b9d) !important;
}

/* 区切り線 */
hr {
    border: none;
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(199, 125, 255, 0.4), transparent);
    margin: 1.5rem 0;
}

/* 絵文字アイコン付きリスト */
.emoji-list {
    list-style: none;
    padding-left: 0;
}

.emoji-list li {
    padding: 0.3rem 0;
    display: flex;
    align-items: flex-start;
    gap: 0.5rem;
}
</style>
""", unsafe_allow_html=True)


# ============================================================
# データの読み込み・初期化
# ============================================================

@st.cache_data  # 一度読んだデータをキャッシュして速度を上げる
def load_products():
    """商品データベースを読み込む関数"""
    # products.jsonが同じフォルダにある想定
    json_path = os.path.join(os.path.dirname(__file__), "products.json")
    
    if os.path.exists(json_path):
        with open(json_path, "r", encoding="utf-8") as f:
            return json.load(f)
    else:
        # ファイルがない場合は空リストを返す
        st.warning("⚠️ products.jsonが見つかりません。app.pyと同じフォルダに置いてください。")
        return []

# セッション状態の初期化（ページをまたいでデータを保持するため）
def init_session_state():
    """セッション変数を初期化する"""
    if "diagnosis_result" not in st.session_state:
        st.session_state.diagnosis_result = None  # 肌診断の結果
    
    if "routine" not in st.session_state:
        # ルーティンデータの初期構造
        st.session_state.routine = {
            "morning": {"洗顔": "", "化粧水": "", "美容液": "", "乳液": "", "クリーム": "", "日焼け止め": ""},
            "evening": {"洗顔": "", "クレンジング": "", "化粧水": "", "美容液": "", "乳液": "", "クリーム": ""},
            "ingredients": {}  # 各商品の成分（任意入力）
        }
    
    if "skin_answers" not in st.session_state:
        st.session_state.skin_answers = {}  # 診断の回答を保存
    
    if "custom_products" not in st.session_state:
        st.session_state.custom_products = []  # 自分で追加した商品

# 初期化を実行
init_session_state()

# 商品データを読み込む
products = load_products()


# ============================================================
# ユーティリティ関数（よく使う処理をまとめたもの）
# ============================================================

def get_skin_type_label(skin_type_key):
    """肌タイプのキーを日本語ラベルに変換"""
    labels = {
        "dry": "乾燥肌",
        "oily": "脂性肌（オイリー）",
        "combination": "混合肌",
        "normal": "普通肌",
        "sensitive": "敏感肌"
    }
    return labels.get(skin_type_key, skin_type_key)

def get_products_by_category(category):
    """カテゴリーで商品を絞り込む"""
    all_products = products + st.session_state.custom_products
    return [p for p in all_products if p.get("category") == category]

def find_recommended_products(skin_types, concerns, category, budget_level):
    """
    肌タイプ・悩み・カテゴリー・予算でおすすめ商品を見つける
    
    引数：
        skin_types: 肌タイプのリスト（例：["乾燥", "敏感"]）
        concerns: 肌悩みのリスト（例：["毛穴", "シミ"]）
        category: カテゴリー（例："洗顔"）
        budget_level: 予算レベル（"プチプラ", "ミドル", "デパコス"）
    """
    all_products = products + st.session_state.custom_products
    scored_products = []
    
    for product in all_products:
        # カテゴリーが違う商品はスキップ
        if product.get("category") != category:
            continue
        
        score = 0  # マッチングスコア
        
        # 肌タイプのマッチング（最大3点）
        recommended_for = product.get("recommended_skin_types", [])
        for skin_type in skin_types:
            if skin_type in recommended_for:
                score += 2
        
        # 悩みのマッチング（key_pointsに含まれるかチェック）
        key_points = product.get("key_points", "")
        for concern in concerns:
            if concern in key_points:
                score += 1
        
        # 予算フィルタリング
        price_range = product.get("price_range", "")
        # 価格帯の簡易判定
        try:
            # "1,500〜2,500円" のような形式から最高価格を取得
            max_price = int(price_range.split("〜")[1].replace(",", "").replace("円", "").strip())
        except:
            max_price = 5000  # 解析できない場合は中間値
        
        if budget_level == "プチプラ（〜2,000円）" and max_price > 3000:
            score -= 2  # プチプラ希望なのに高い商品はスコアダウン
        elif budget_level == "デパコス（10,000円〜）" and max_price < 5000:
            score -= 1  # デパコス希望なのに安すぎる商品は少しダウン
        
        scored_products.append((product, score))
    
    # スコアの高い順に並び替え
    scored_products.sort(key=lambda x: x[1], reverse=True)
    
    # 上位3商品を返す
    return [item[0] for item in scored_products[:3]]

def check_ingredient_compatibility(ingredients_list):
    """
    成分の相性をチェックする
    
    引数：
        ingredients_list: チェックする成分のリスト
    
    返り値：
        warnings: 注意すべき組み合わせのリスト
    """
    # 相性が悪い・注意が必要な組み合わせ
    incompatible_pairs = [
        {
            "a": "レチノール",
            "b": "グリコール酸",
            "note": "レチノールとAHA（グリコール酸）は同時使用で肌への刺激が強くなります。朝夜で使い分けましょう。"
        },
        {
            "a": "レチノール",
            "b": "BHA",
            "note": "レチノールとBHAは刺激が重なる場合があります。敏感肌の方は特に注意してください。"
        },
        {
            "a": "ビタミンC誘導体",
            "b": "レチノール",
            "note": "ビタミンCとレチノールは相互に効果を弱める可能性があります。朝はビタミンC、夜はレチノールがおすすめです。"
        },
        {
            "a": "ナイアシンアミド",
            "b": "ビタミンC誘導体",
            "note": "ナイアシンアミドと純粋ビタミンCは反応して黄変することがあります。安定化されたビタミンC誘導体なら問題少なめです。"
        }
    ]
    
    warnings = []
    for pair in incompatible_pairs:
        # リストの中にどちらの成分も含まれているかチェック
        has_a = any(pair["a"] in ing for ing in ingredients_list)
        has_b = any(pair["b"] in ing for ing in ingredients_list)
        
        if has_a and has_b:
            warnings.append({
                "pair": f"{pair['a']} × {pair['b']}",
                "note": pair["note"]
            })
    
    return warnings

def display_product_card(product, rank=None):
    """商品カードをきれいに表示する"""
    rank_emoji = ["🥇", "🥈", "🥉"][rank] if rank is not None and rank < 3 else "✨"
    
    st.markdown(f"""
    <div class="product-card">
        <div style="display:flex; justify-content:space-between; align-items:flex-start; flex-wrap:wrap; gap:0.5rem;">
            <div>
                <strong style="font-size:1.1rem; color:#4a1060;">{rank_emoji} {product['product_name']}</strong>
                <span style="color:#9b7fa8; font-size:0.9rem; margin-left:0.5rem;">/ {product['brand']}</span>
            </div>
            <span style="background:linear-gradient(135deg,#c77dff,#ff6b9d); color:white; padding:2px 12px; border-radius:20px; font-size:0.85rem;">
                {product['price_range']}
            </span>
        </div>
        <p style="color:#666; font-size:0.9rem; margin:0.5rem 0;">{product['key_points']}</p>
        <div style="margin-top:0.5rem;">
            {"".join([f'<span class="ingredient-tag">{ing}</span>' for ing in product['main_ingredients'][:4]])}
        </div>
    </div>
    """, unsafe_allow_html=True)


# ============================================================
# サイドバー（ナビゲーションメニュー）
# ============================================================

with st.sidebar:
    st.markdown("""
    <div style="text-align:center; padding:1.5rem 0 1rem 0;">
        <div style="font-family:'Playfair Display',serif; font-size:1.6rem; color:#f8e8ff; font-weight:600;">
            ✨ EriSkin AI
        </div>
        <div style="color:#d4a8ff; font-size:0.8rem; letter-spacing:0.1em; margin-top:0.3rem;">
            あなただけのスキンケア
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # ページ選択メニュー
    page = st.radio(
        "📍 メニュー",
        [
            "🏠 ホーム",
            "🔍 肌診断",
            "📋 ルーティン登録",
            "💡 おすすめを見る",
            "🔄 部分入れ替えモード",
            "⚗️ 成分相性チェッカー",
            "➕ 商品を追加する"
        ],
        label_visibility="collapsed"
    )
    
    st.markdown("---")
    
    # 現在の診断状況を表示
    if st.session_state.diagnosis_result:
        result = st.session_state.diagnosis_result
        st.markdown(f"""
        <div style="background:rgba(255,255,255,0.1); border-radius:12px; padding:0.8rem; margin-top:0.5rem;">
            <div style="color:#f8e8ff; font-size:0.85rem; font-weight:600;">✅ 診断済み</div>
            <div style="color:#d4a8ff; font-size:0.85rem; margin-top:0.3rem;">
                🌸 {result.get('skin_type_ja', '不明')}
            </div>
            <div style="color:#d4a8ff; font-size:0.8rem;">
                😟 {', '.join(result.get('concerns', ['なし'])[:2])}
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div style="background:rgba(255,255,255,0.08); border-radius:12px; padding:0.8rem; margin-top:0.5rem;">
            <div style="color:#d4a8ff; font-size:0.8rem;">💡 まずは肌診断をしてみましょう！</div>
        </div>
        """, unsafe_allow_html=True)


# ============================================================
# 各ページの表示（pageの値によって切り替える）
# ============================================================

# ----------------------------------------
# ホームページ
# ----------------------------------------
if page == "🏠 ホーム":
    
    st.markdown('<div class="app-title">✨ EriSkin AI</div>', unsafe_allow_html=True)
    st.markdown('<div class="app-subtitle">あなたの肌を知って、本当に合うケアを見つけよう</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    # ウェルカムメッセージ
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="skin-card" style="text-align:center;">
            <div style="font-size:2.5rem; margin-bottom:0.5rem;">🔍</div>
            <div style="font-weight:700; color:#4a1060; margin-bottom:0.5rem;">肌診断</div>
            <div style="color:#666; font-size:0.88rem;">20問の質問で、あなたの肌タイプ・悩みを診断します</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="skin-card" style="text-align:center;">
            <div style="font-size:2.5rem; margin-bottom:0.5rem;">💄</div>
            <div style="font-weight:700; color:#4a1060; margin-bottom:0.5rem;">ルーティン登録</div>
            <div style="color:#666; font-size:0.88rem;">今使っているスキンケアを朝・夜ごとに記録</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="skin-card" style="text-align:center;">
            <div style="font-size:2.5rem; margin-bottom:0.5rem;">💡</div>
            <div style="font-weight:700; color:#4a1060; margin-bottom:0.5rem;">賢いおすすめ</div>
            <div style="color:#666; font-size:0.88rem;">今のルーティンを活かした最適な商品を提案</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # 使い方ガイド
    st.markdown('<div class="section-header">🌸 EriSkin AIの使い方</div>', unsafe_allow_html=True)
    
    steps = [
        ("1", "🔍 肌診断", "まず左のメニューから「肌診断」を選んで、20問に答えてください"),
        ("2", "📋 ルーティン登録", "今使っているスキンケア商品を朝・夜ごとに登録します"),
        ("3", "💡 おすすめを見る", "診断結果とルーティンをもとに、最適な商品を提案します"),
        ("4", "🔄 部分入れ替え", "「洗顔だけ変えたい」など、特定のアイテムだけ変えたい時に使います"),
    ]
    
    for step_num, step_title, step_desc in steps:
        st.markdown(f"""
        <div class="skin-card" style="display:flex; align-items:flex-start; gap:1rem; margin:0.5rem 0;">
            <div style="background:linear-gradient(135deg,#c77dff,#ff6b9d); color:white; border-radius:50%; 
                        width:36px; height:36px; display:flex; align-items:center; justify-content:center; 
                        font-weight:700; flex-shrink:0; font-size:1rem;">
                {step_num}
            </div>
            <div>
                <div style="font-weight:700; color:#4a1060; margin-bottom:0.2rem;">{step_title}</div>
                <div style="color:#666; font-size:0.9rem;">{step_desc}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # 商品データベースの概要
    st.markdown('<div class="section-header">📦 商品データベース</div>', unsafe_allow_html=True)
    
    # カテゴリー別の商品数を集計
    all_products = products + st.session_state.custom_products
    categories = {}
    for p in all_products:
        cat = p.get("category", "その他")
        categories[cat] = categories.get(cat, 0) + 1
    
    cat_cols = st.columns(len(categories))
    for i, (cat, count) in enumerate(categories.items()):
        with cat_cols[i]:
            st.markdown(f"""
            <div style="text-align:center; background:rgba(255,255,255,0.7); border-radius:12px; padding:0.8rem;">
                <div style="font-size:1.5rem; font-weight:700; color:#c77dff;">{count}</div>
                <div style="font-size:0.85rem; color:#666;">{cat}</div>
            </div>
            """, unsafe_allow_html=True)


# ----------------------------------------
# 肌診断ページ
# ----------------------------------------
elif page == "🔍 肌診断":
    
    st.markdown('<div class="app-title">🔍 肌診断</div>', unsafe_allow_html=True)
    st.markdown('<div class="app-subtitle">あなたの肌のことを教えてください</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    # 診断フォーム
    with st.form("skin_diagnosis_form"):
        
        # ---- セクション1：基本情報 ----
        st.markdown('<div class="section-header">👤 基本情報</div>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            age_group = st.selectbox(
                "Q1. 年齢層を教えてください",
                ["10代", "20〜24歳", "25〜29歳", "30〜34歳", "35〜39歳", "40代", "50代以上"]
            )
        
        with col2:
            skin_type_basic = st.selectbox(
                "Q2. 自分が思う肌タイプは？",
                ["よくわからない", "乾燥肌", "脂性肌（オイリー）", "混合肌（Tゾーン脂っぽい）", "普通肌", "敏感肌"]
            )
        
        # ---- セクション2：肌の状態 ----
        st.markdown('<div class="section-header">💧 肌の状態</div>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            morning_skin = st.radio(
                "Q3. 朝起きたとき、肌はどんな感じ？",
                ["つっぱる・粉っぽい", "ちょうどいい", "少しテカっている", "とてもテカっている", "部分によって違う"]
            )
            
            after_wash = st.radio(
                "Q4. 洗顔後、何もしないと？",
                ["すぐにつっぱる（5分以内）", "少しつっぱる（15分後くらい）", "あまり気にならない", "すぐにテカる"]
            )
            
            pores_concern = st.radio(
                "Q5. 毛穴の悩みは？",
                ["なし", "開き毛穴が気になる", "黒ずみ毛穴が気になる", "小鼻周りが特に気になる", "全体的に気になる"]
            )
        
        with col2:
            sensitivity = st.radio(
                "Q6. 肌の敏感さは？",
                ["とても敏感（赤みやかゆみが出やすい）", "やや敏感", "普通", "比較的丈夫"]
            )
            
            acne_concern = st.radio(
                "Q7. ニキビ・肌荒れの悩みは？",
                ["ほとんどない", "たまに出る", "生理前など周期的に出る", "慢性的に気になる"]
            )
            
            texture = st.radio(
                "Q8. 肌のキメ（質感）は？",
                ["細かくなめらか", "普通", "少しざらつき・くすみが気になる", "ごわつき・くすみがひどい"]
            )
        
        # ---- セクション3：エイジングケア ----
        st.markdown('<div class="section-header">⏳ エイジングケア</div>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            wrinkle_concern = st.radio(
                "Q9. シワ・たるみの悩みは？",
                ["気にしていない（若い or まだ早い）", "目元・口元の小じわが気になり始めた", "ほうれい線・たるみが気になる", "全体的にエイジングが気になる"]
            )
            
            firmness = st.radio(
                "Q10. 肌のハリ・弾力は？",
                ["十分あると思う", "少し失われてきた気がする", "明らかに下がってきた", "まだあまり気にしていない"]
            )
        
        with col2:
            spot_concern = st.radio(
                "Q11. シミ・くすみの悩みは？",
                ["なし・気にしていない", "全体的なくすみが気になる", "特定の部分のシミが気になる", "シミもくすみも両方気になる"]
            )
            
            brightness = st.radio(
                "Q12. 透明感・トーンは？",
                ["明るくて満足", "もう少し明るくしたい", "かなりくすんでいると感じる"]
            )
        
        # ---- セクション4：生活習慣 ----
        st.markdown('<div class="section-header">🌿 生活習慣</div>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            sun_exposure = st.radio(
                "Q13. 日差しを浴びることが多いですか？",
                ["ほぼ室内", "通勤・外出程度", "屋外が多い", "かなり紫外線を浴びる"]
            )
            
            sleep_quality = st.radio(
                "Q14. 睡眠の質は？",
                ["十分取れている", "やや不足", "かなり不足・不規則"]
            )
        
        with col2:
            stress_level = st.radio(
                "Q15. ストレス・生活の乱れは？",
                ["少ない", "やや多い", "かなり多い"]
            )
            
            water_intake = st.radio(
                "Q16. 水分補給は？",
                ["十分している", "あまりしていない", "意識したことがない"]
            )
        
        # ---- セクション5：スキンケアの好み ----
        st.markdown('<div class="section-header">✨ スキンケアの好み・条件</div>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            texture_pref = st.multiselect(
                "Q17. 好きなテクスチャーは？（複数選択可）",
                ["さっぱり（水っぽい）", "しっとり（乳液タイプ）", "こってり（クリームタイプ）", "特にこだわりなし"],
                default=["特にこだわりなし"]
            )
            
            budget = st.selectbox(
                "Q18. スキンケアの予算は？",
                ["プチプラ（〜2,000円）", "ミドル（2,000〜6,000円）", "デパコス（10,000円〜）", "アイテムによって変える"]
            )
        
        with col2:
            allergies = st.multiselect(
                "Q19. 避けたい成分・アレルギーは？（複数選択可）",
                ["アルコール", "香料・精油", "パラベン", "鉱物油", "特になし"],
                default=["特になし"]
            )
            
            priority = st.multiselect(
                "Q20. 一番改善したい悩みを選んでください（最大3つ）",
                ["乾燥", "毛穴", "ニキビ", "シミ・くすみ", "シワ・たるみ", "赤み・敏感", "ごわつき・テクスチャー", "透明感"],
                max_selections=3
            )
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # 診断実行ボタン
        submitted = st.form_submit_button(
            "🌸 診断する",
            use_container_width=True
        )
    
    # ---- 診断結果の計算 ----
    if submitted:
        
        # 肌タイプの判定ロジック
        # 回答内容をもとに総合的に判断する
        dry_score = 0
        oily_score = 0
        sensitive_score = 0
        
        # 朝の肌状態で判定
        if morning_skin == "つっぱる・粉っぽい":
            dry_score += 3
        elif morning_skin == "とてもテカっている":
            oily_score += 3
        elif morning_skin == "少しテカっている":
            oily_score += 1
        elif morning_skin == "部分によって違う":
            dry_score += 1
            oily_score += 1
        
        # 洗顔後の反応
        if after_wash == "すぐにつっぱる（5分以内）":
            dry_score += 3
        elif after_wash == "少しつっぱる（15分後くらい）":
            dry_score += 2
        elif after_wash == "すぐにテカる":
            oily_score += 2
        
        # 敏感度
        if sensitivity == "とても敏感（赤みやかゆみが出やすい）":
            sensitive_score += 3
        elif sensitivity == "やや敏感":
            sensitive_score += 2
        
        # 肌タイプ判定
        if sensitive_score >= 3:
            if dry_score > oily_score:
                skin_type = "sensitive_dry"
                skin_type_ja = "敏感乾燥肌"
                skin_types_for_recommend = ["敏感", "乾燥"]
            else:
                skin_type = "sensitive"
                skin_type_ja = "敏感肌"
                skin_types_for_recommend = ["敏感", "普通"]
        elif dry_score >= 3 and oily_score >= 2:
            skin_type = "combination"
            skin_type_ja = "混合肌"
            skin_types_for_recommend = ["混合", "乾燥"]
        elif dry_score >= 3:
            skin_type = "dry"
            skin_type_ja = "乾燥肌"
            skin_types_for_recommend = ["乾燥", "普通"]
        elif oily_score >= 3:
            skin_type = "oily"
            skin_type_ja = "脂性肌"
            skin_types_for_recommend = ["脂性", "混合"]
        else:
            skin_type = "normal"
            skin_type_ja = "普通肌"
            skin_types_for_recommend = ["普通", "乾燥"]
        
        # 悩みのリストを作成
        concerns = list(priority) if priority else []
        
        # ポイントとアドバイスを生成
        advice_points = []
        
        if dry_score >= 3:
            advice_points.append("🔵 保湿力の高いアイテムを中心に組み立てるのがベスト")
        if oily_score >= 3:
            advice_points.append("🟡 皮脂コントロールと毛穴ケアを意識した成分選びを")
        if sensitive_score >= 3:
            advice_points.append("🔴 低刺激・無香料・無着色のアイテムを優先して")
        if "シミ・くすみ" in concerns or "透明感" in concerns:
            advice_points.append("✨ ビタミンC誘導体・ナイアシンアミド・トラネキサム酸が効果的")
        if "シワ・たるみ" in concerns:
            advice_points.append("⏳ レチノール・ペプチド・ビタミンC誘導体でエイジングケアを")
        if "毛穴" in concerns or "ニキビ" in concerns:
            advice_points.append("🌿 ナイアシンアミド・AHA/BHA・亜鉛成分でケアしましょう")
        
        if not advice_points:
            advice_points.append("✅ 今の肌状態はバランスが取れています。現在のケアを続けながら、予防的なアプローチを")
        
        # 推奨成分を生成
        recommended_ingredients = []
        if skin_type in ["dry", "sensitive_dry", "sensitive"]:
            recommended_ingredients.extend(["セラミド", "ヒアルロン酸", "グリセリン", "スクワラン"])
        if skin_type in ["oily", "combination"]:
            recommended_ingredients.extend(["ナイアシンアミド", "グリコール酸（AHA）", "ヒアルロン酸"])
        if "シミ・くすみ" in concerns:
            recommended_ingredients.extend(["ビタミンC誘導体", "ナイアシンアミド", "トラネキサム酸"])
        if "シワ・たるみ" in concerns:
            recommended_ingredients.extend(["レチノール", "ペプチド", "コラーゲン"])
        
        # 重複を除去
        recommended_ingredients = list(dict.fromkeys(recommended_ingredients))
        
        # 診断結果をセッションに保存
        st.session_state.diagnosis_result = {
            "skin_type": skin_type,
            "skin_type_ja": skin_type_ja,
            "skin_types_for_recommend": skin_types_for_recommend,
            "concerns": concerns,
            "budget": budget,
            "advice_points": advice_points,
            "recommended_ingredients": recommended_ingredients[:6],  # 最大6つ
            "allergies": allergies,
            "age_group": age_group,
            "dry_score": dry_score,
            "oily_score": oily_score,
            "sensitive_score": sensitive_score,
            "diagnosed_at": datetime.now().strftime("%Y年%m月%d日")
        }
        
        st.success("✅ 診断完了！結果を見てみましょう")
        st.rerun()  # ページを再読み込みして結果を表示
    
    # ---- 診断結果の表示 ----
    if st.session_state.diagnosis_result:
        result = st.session_state.diagnosis_result
        
        st.markdown('<div class="section-header">🌸 あなたの肌診断結果</div>', unsafe_allow_html=True)
        
        st.markdown(f"""
        <div class="result-card">
            <div style="text-align:center; margin-bottom:1.5rem;">
                <div style="font-size:3rem; margin-bottom:0.5rem;">🌸</div>
                <div style="font-size:1.8rem; font-weight:700; color:#4a1060; font-family:'Playfair Display',serif;">
                    {result['skin_type_ja']}
                </div>
                <div style="color:#9b7fa8; font-size:0.85rem; margin-top:0.3rem;">
                    診断日：{result.get('diagnosed_at', '今日')}
                </div>
            </div>
            <hr>
            <div style="margin:1rem 0;">
                <strong style="color:#4a1060;">🎯 メインの肌悩み</strong><br>
                <div style="margin-top:0.5rem;">
                    {"".join([f'<span class="ingredient-tag">{c}</span>' for c in result["concerns"]]) if result["concerns"] else '<span class="ingredient-tag">特に悩みなし</span>'}
                </div>
            </div>
            <div style="margin:1rem 0;">
                <strong style="color:#4a1060;">✨ おすすめ成分</strong><br>
                <div style="margin-top:0.5rem;">
                    {"".join([f'<span class="ingredient-tag">{i}</span>' for i in result["recommended_ingredients"]])}
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # アドバイスポイント
        st.markdown("**💬 スキンケアアドバイス**")
        for point in result["advice_points"]:
            st.markdown(f"- {point}")
        
        # 次のステップへ誘導
        st.markdown("---")
        st.info("📋 次は「ルーティン登録」から今使っているスキンケアを登録してみましょう！")


# ----------------------------------------
# ルーティン登録ページ
# ----------------------------------------
elif page == "📋 ルーティン登録":
    
    st.markdown('<div class="app-title">📋 ルーティン登録</div>', unsafe_allow_html=True)
    st.markdown('<div class="app-subtitle">今使っているスキンケアを記録しましょう</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    # タブで朝・夜を切り替え
    tab_morning, tab_evening = st.tabs(["☀️ 朝のルーティン", "🌙 夜のルーティン"])
    
    # ---- 朝のルーティン ----
    with tab_morning:
        
        st.markdown('<div class="section-header">☀️ 朝のスキンケアルーティン</div>', unsafe_allow_html=True)
        st.markdown("*使っていないアイテムは空欄でOKです*")
        
        morning_items = ["洗顔", "化粧水", "美容液", "乳液", "クリーム", "日焼け止め"]
        morning_icons = ["🧼", "💧", "✨", "🥛", "🍯", "☀️"]
        
        for item, icon in zip(morning_items, morning_icons):
            with st.expander(f"{icon} {item}", expanded=False):
                col1, col2 = st.columns(2)
                
                with col1:
                    product_name = st.text_input(
                        "商品名",
                        value=st.session_state.routine["morning"].get(item, ""),
                        key=f"morning_{item}_name",
                        placeholder=f"例：キュレル 泡洗顔料"
                    )
                    # 入力値をセッションに保存
                    st.session_state.routine["morning"][item] = product_name
                
                with col2:
                    ingredients_key = f"morning_{item}"
                    ingredients_val = st.text_input(
                        "主な成分（カンマ区切り）",
                        value=st.session_state.routine["ingredients"].get(ingredients_key, ""),
                        key=f"morning_{item}_ingredients",
                        placeholder=f"例：セラミド, ヒアルロン酸"
                    )
                    st.session_state.routine["ingredients"][ingredients_key] = ingredients_val
    
    # ---- 夜のルーティン ----
    with tab_evening:
        
        st.markdown('<div class="section-header">🌙 夜のスキンケアルーティン</div>', unsafe_allow_html=True)
        st.markdown("*使っていないアイテムは空欄でOKです*")
        
        evening_items = ["クレンジング", "洗顔", "化粧水", "美容液", "乳液", "クリーム"]
        evening_icons = ["🫧", "🧼", "💧", "✨", "🥛", "🍯"]
        
        for item, icon in zip(evening_items, evening_icons):
            with st.expander(f"{icon} {item}", expanded=False):
                col1, col2 = st.columns(2)
                
                with col1:
                    product_name = st.text_input(
                        "商品名",
                        value=st.session_state.routine["evening"].get(item, ""),
                        key=f"evening_{item}_name",
                        placeholder=f"例：ファンケル マイルドクレンジングオイル"
                    )
                    st.session_state.routine["evening"][item] = product_name
                
                with col2:
                    ingredients_key = f"evening_{item}"
                    ingredients_val = st.text_input(
                        "主な成分（カンマ区切り）",
                        value=st.session_state.routine["ingredients"].get(ingredients_key, ""),
                        key=f"evening_{item}_ingredients",
                        placeholder=f"例：スクワラン, ホホバ油"
                    )
                    st.session_state.routine["ingredients"][ingredients_key] = ingredients_val
    
    st.markdown("---")
    
    # ルーティンの一覧表示
    st.markdown('<div class="section-header">📊 現在のルーティン確認</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**☀️ 朝のルーティン**")
        has_morning = False
        for item in ["洗顔", "化粧水", "美容液", "乳液", "クリーム", "日焼け止め"]:
            val = st.session_state.routine["morning"].get(item, "")
            if val:
                st.markdown(f"- {item}：{val}")
                has_morning = True
        if not has_morning:
            st.markdown("*まだ登録されていません*")
    
    with col2:
        st.markdown("**🌙 夜のルーティン**")
        has_evening = False
        for item in ["クレンジング", "洗顔", "化粧水", "美容液", "乳液", "クリーム"]:
            val = st.session_state.routine["evening"].get(item, "")
            if val:
                st.markdown(f"- {item}：{val}")
                has_evening = True
        if not has_evening:
            st.markdown("*まだ登録されていません*")
    
    st.markdown("---")
    st.info("💡 ルーティンを登録したら「おすすめを見る」で最適な提案を確認しましょう！")


# ----------------------------------------
# おすすめを見るページ
# ----------------------------------------
elif page == "💡 おすすめを見る":
    
    st.markdown('<div class="app-title">💡 おすすめを見る</div>', unsafe_allow_html=True)
    st.markdown('<div class="app-subtitle">あなたの肌とルーティンに合った商品を提案します</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    # 診断結果が未実施の場合の警告
    if not st.session_state.diagnosis_result:
        st.warning("⚠️ まだ肌診断が完了していません。「🔍 肌診断」から診断を行ってください。")
        st.stop()
    
    result = st.session_state.diagnosis_result
    
    # 現在の肌状態サマリー
    st.markdown(f"""
    <div class="skin-card">
        <strong style="color:#4a1060;">🌸 あなたの肌プロフィール</strong><br><br>
        肌タイプ：<strong>{result['skin_type_ja']}</strong>　/　
        予算：<strong>{result['budget']}</strong><br>
        主な悩み：{"、".join(result['concerns']) if result['concerns'] else 'なし'}
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # カテゴリー別おすすめ
    categories = ["洗顔", "化粧水", "美容液", "乳液", "クリーム", "日焼け止め"]
    
    st.markdown('<div class="section-header">🛍️ カテゴリー別おすすめ商品</div>', unsafe_allow_html=True)
    
    selected_category = st.selectbox(
        "カテゴリーを選んでください",
        categories
    )
    
    # おすすめ商品を検索
    recommended = find_recommended_products(
        skin_types=result["skin_types_for_recommend"],
        concerns=result["concerns"],
        category=selected_category,
        budget_level=result["budget"]
    )
    
    if recommended:
        st.markdown(f"**{selected_category}のおすすめ3選**")
        
        for i, product in enumerate(recommended):
            display_product_card(product, rank=i)
            
            # その商品の相性が良い成分を表示
            good_with = product.get("good_with_ingredients", [])
            if good_with:
                st.markdown(f"*🤝 相性の良い成分：{', '.join(good_with[:3])}*")
        
    else:
        st.info(f"「{selected_category}」のカテゴリーで、条件に合う商品が見つかりませんでした。")
    
    st.markdown("---")
    
    # ルーティンとの組み合わせアドバイス
    st.markdown('<div class="section-header">🔄 今のルーティンを活かした提案</div>', unsafe_allow_html=True)
    
    # 登録済みのルーティンを確認して、足りないもの・変えた方がいいものを提案
    routine = st.session_state.routine
    
    # 登録されているアイテムを収集
    all_registered = {}
    for time_key in ["morning", "evening"]:
        for item, val in routine[time_key].items():
            if val:
                all_registered[f"{time_key}_{item}"] = val
    
    if all_registered:
        # 登録されていないアイテムを特定
        important_items = {
            "morning_洗顔": "朝の洗顔",
            "morning_化粧水": "朝の化粧水",
            "morning_美容液": "朝の美容液",
            "morning_日焼け止め": "日焼け止め",
            "evening_クレンジング": "夜のクレンジング",
            "evening_化粧水": "夜の化粧水",
            "evening_美容液": "夜の美容液",
            "evening_クリーム": "夜のクリーム"
        }
        
        missing_items = [label for key, label in important_items.items() if key not in all_registered]
        
        if missing_items:
            st.markdown("**💡 追加を検討してみてください**")
            for item in missing_items[:3]:  # 最大3つ表示
                st.markdown(f"""
                <div class="caution-box">
                    ➕ <strong>{item}</strong> がまだ登録されていません。
                    あなたの肌タイプ（{result['skin_type_ja']}）には特におすすめです。
                </div>
                """, unsafe_allow_html=True)
        
        st.markdown("**✅ 登録済みのアイテム**")
        for key, val in list(all_registered.items())[:6]:
            st.markdown(f"- {val}")
    
    else:
        st.info("📋 ルーティンがまだ登録されていません。「📋 ルーティン登録」からスキンケア商品を登録してください。")


# ----------------------------------------
# 部分入れ替えモード
# ----------------------------------------
elif page == "🔄 部分入れ替えモード":
    
    st.markdown('<div class="app-title">🔄 部分入れ替えモード</div>', unsafe_allow_html=True)
    st.markdown('<div class="app-subtitle">「洗顔だけ変えたい」「美容液を新しくしたい」あなたのために</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    if not st.session_state.diagnosis_result:
        st.warning("⚠️ まず「🔍 肌診断」を行ってから戻ってきてください。")
        st.stop()
    
    result = st.session_state.diagnosis_result
    
    # 変えたいアイテムを選択
    st.markdown('<div class="section-header">🎯 変えたいアイテムを選んでください</div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        target_item = st.selectbox(
            "変えたいアイテム",
            ["洗顔", "化粧水", "美容液", "乳液", "クリーム", "日焼け止め", "クレンジング"]
        )
    
    with col2:
        target_budget = st.selectbox(
            "予算",
            ["プチプラ（〜2,000円）", "ミドル（2,000〜6,000円）", "デパコス（10,000円〜）", "アイテムによって変える"],
            index=["プチプラ（〜2,000円）", "ミドル（2,000〜6,000円）", "デパコス（10,000円〜）", "アイテムによって変える"].index(
                result.get("budget", "ミドル（2,000〜6,000円）")
            )
        )
    
    with col3:
        special_concern = st.selectbox(
            "このアイテムで特に解決したい悩み",
            ["診断結果の悩みに合わせる"] + ["乾燥", "毛穴", "ニキビ", "シミ・くすみ", "シワ・たるみ", "赤み・敏感", "透明感"]
        )
    
    # 今使っている商品の確認
    current_product = ""
    for time_key in ["morning", "evening"]:
        val = st.session_state.routine[time_key].get(target_item, "")
        if val:
            current_product = val
            break
    
    if current_product:
        st.markdown(f"""
        <div class="skin-card">
            <strong>📌 現在使っている{target_item}</strong><br>
            {current_product}
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # 今のルーティンの他の成分を収集
    current_ingredients = []
    for key, val in st.session_state.routine["ingredients"].items():
        if val:
            ings = [i.strip() for i in val.split(",")]
            current_ingredients.extend(ings)
    
    # 絞り込み条件を設定
    concerns_to_use = result["concerns"]
    if special_concern != "診断結果の悩みに合わせる":
        concerns_to_use = [special_concern]
    
    # おすすめを検索
    recommended = find_recommended_products(
        skin_types=result["skin_types_for_recommend"],
        concerns=concerns_to_use,
        category=target_item,
        budget_level=target_budget
    )
    
    if recommended:
        st.markdown(f'<div class="section-header">💌 あなたにぴったりの{target_item} 3選</div>', unsafe_allow_html=True)
        
        for i, product in enumerate(recommended):
            rank_labels = ["最もおすすめ 🌟", "次点 ⭐", "コスパ重視なら 💰"]
            
            st.markdown(f"""
            <div class="product-card">
                <div style="display:flex; justify-content:space-between; align-items:flex-start; flex-wrap:wrap; gap:0.5rem;">
                    <div>
                        <span class="rank-badge">{rank_labels[i]}</span>
                        <strong style="font-size:1.05rem; color:#4a1060;">{product['product_name']}</strong>
                    </div>
                    <span style="background:linear-gradient(135deg,#c77dff,#ff6b9d); color:white; 
                                padding:2px 12px; border-radius:20px; font-size:0.85rem;">
                        {product['price_range']}
                    </span>
                </div>
                <div style="color:#666; font-size:0.9rem; margin:0.6rem 0;">{product['key_points']}</div>
                <div>{"".join([f'<span class="ingredient-tag">{ing}</span>' for ing in product['main_ingredients'][:4]])}</div>
            </div>
            """, unsafe_allow_html=True)
            
            # 今のルーティンとの相性チェック
            if current_ingredients:
                product_ings = product.get("main_ingredients", [])
                combined_ings = current_ingredients + product_ings
                warnings = check_ingredient_compatibility(combined_ings)
                
                if warnings:
                    for warning in warnings:
                        st.markdown(f"""
                        <div class="caution-box">
                            ⚠️ <strong>成分の組み合わせに注意</strong>：{warning['pair']}<br>
                            {warning['note']}
                        </div>
                        """, unsafe_allow_html=True)
                else:
                    st.markdown("""
                    <div class="success-box">
                        ✅ 今使っているルーティンとの成分的な相性は問題なさそうです。
                    </div>
                    """, unsafe_allow_html=True)
    
    else:
        st.info(f"「{target_item}」カテゴリーで条件に合う商品が見つかりませんでした。")


# ----------------------------------------
# 成分相性チェッカー
# ----------------------------------------
elif page == "⚗️ 成分相性チェッカー":
    
    st.markdown('<div class="app-title">⚗️ 成分相性チェッカー</div>', unsafe_allow_html=True)
    st.markdown('<div class="app-subtitle">気になる成分の組み合わせが安全かチェックしよう</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown('<div class="section-header">🧪 チェックしたい成分を入力</div>', unsafe_allow_html=True)
    
    # 成分入力
    st.markdown("成分名をカンマ（,）で区切って入力してください")
    
    ingredients_input = st.text_area(
        "成分リスト",
        placeholder="例：レチノール, グリコール酸, ヒアルロン酸, ナイアシンアミド",
        height=100
    )
    
    # よく使う成分のクイック選択
    st.markdown("**または、よく使う成分から選んでください**")
    
    common_ingredients = [
        "レチノール", "グリコール酸（AHA）", "BHA（サリチル酸）", "ナイアシンアミド",
        "ビタミンC誘導体", "セラミド", "ヒアルロン酸", "スクワラン",
        "トラネキサム酸", "アルブチン", "パンテノール（B5）", "ペプチド"
    ]
    
    selected_ingredients = st.multiselect(
        "成分を選んでください（複数選択可）",
        common_ingredients
    )
    
    if st.button("🔍 相性チェック", use_container_width=True):
        
        # テキスト入力とマルチセレクトの両方を統合
        all_ingredients = list(selected_ingredients)
        if ingredients_input:
            for ing in ingredients_input.split(","):
                ing = ing.strip()
                if ing:
                    all_ingredients.append(ing)
        
        if len(all_ingredients) < 2:
            st.warning("⚠️ 少なくとも2つ以上の成分を入力してください")
        else:
            # 相性チェックを実行
            warnings = check_ingredient_compatibility(all_ingredients)
            
            st.markdown("---")
            st.markdown(f"**チェックした成分：** {' / '.join(all_ingredients)}")
            st.markdown("---")
            
            if warnings:
                st.markdown("**⚠️ 注意が必要な組み合わせが見つかりました**")
                for warning in warnings:
                    st.markdown(f"""
                    <div class="caution-box">
                        <strong>⚠️ {warning['pair']}</strong><br>
                        {warning['note']}
                    </div>
                    """, unsafe_allow_html=True)
                
                st.markdown("""
                <div class="skin-card" style="margin-top:1rem;">
                    <strong>💡 対処法のヒント</strong>
                    <ul style="margin-top:0.5rem; color:#666;">
                        <li>相性が良くない成分は、朝・夜で使い分けましょう</li>
                        <li>同じ時間帯に使う場合は、どちらかの量を減らすか片方をやめることも検討を</li>
                        <li>敏感肌の方は特に慎重に。少量のパッチテストから始めましょう</li>
                    </ul>
                </div>
                """, unsafe_allow_html=True)
            
            else:
                st.markdown(f"""
                <div class="success-box">
                    <strong>✅ 問題のある組み合わせは見つかりませんでした！</strong><br>
                    チェックした成分（{', '.join(all_ingredients)}）は一緒に使っても問題なさそうです。
                    ただし、肌の状態は人によって異なるので、新しい成分を試すときはパッチテストを忘れずに。
                </div>
                """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # 成分の基本知識
    st.markdown('<div class="section-header">📚 よく使われる成分の基本知識</div>', unsafe_allow_html=True)
    
    ingredient_knowledge = [
        ("セラミド", "💙", "肌のバリア機能を担う天然成分。水分を保持し、外部刺激から守る。敏感肌・乾燥肌に必須。"),
        ("ヒアルロン酸", "💧", "水分を引き寄せる保湿成分。自分の1000倍の水分を保持できる。どの肌タイプにも○。"),
        ("ナイアシンアミド", "✨", "ビタミンB3の一種。毛穴、皮脂コントロール、シミ、バリア機能強化に多機能に働く万能成分。"),
        ("レチノール", "⏳", "ビタミンA誘導体。シワ・ハリ・毛穴に効果的なエイジングケア成分。紫外線に弱いので夜使用必須。"),
        ("ビタミンC誘導体", "🍊", "シミ予防・透明感・コラーゲン生成促進。不安定なため誘導体（安定型）を選ぶのがポイント。"),
        ("グリコール酸（AHA）", "🌿", "古い角質を取り除く酸。毛穴・ザラつき・くすみに効果的。日焼け後は刺激が強くなるので要注意。"),
    ]
    
    for name, icon, desc in ingredient_knowledge:
        st.markdown(f"""
        <div class="skin-card" style="margin:0.4rem 0;">
            <strong>{icon} {name}</strong>
            <p style="color:#666; font-size:0.9rem; margin:0.3rem 0 0 0;">{desc}</p>
        </div>
        """, unsafe_allow_html=True)


# ----------------------------------------
# 商品を追加するページ
# ----------------------------------------
elif page == "➕ 商品を追加する":
    
    st.markdown('<div class="app-title">➕ 商品を追加する</div>', unsafe_allow_html=True)
    st.markdown('<div class="app-subtitle">データベースにない商品を自分で追加できます</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown('<div class="section-header">📝 商品情報を入力してください</div>', unsafe_allow_html=True)
    
    with st.form("add_product_form"):
        
        col1, col2 = st.columns(2)
        
        with col1:
            new_product_name = st.text_input(
                "商品名 *",
                placeholder="例：〇〇 △△洗顔フォーム"
            )
            
            new_brand = st.text_input(
                "ブランド名 *",
                placeholder="例：〇〇コスメ"
            )
            
            new_category = st.selectbox(
                "カテゴリー *",
                ["洗顔", "化粧水", "美容液", "乳液", "クリーム", "日焼け止め", "クレンジング", "その他"]
            )
            
            new_price_range = st.text_input(
                "価格帯",
                placeholder="例：1,500〜2,000円"
            )
        
        with col2:
            new_main_ingredients = st.text_area(
                "主な成分（カンマ区切り）",
                placeholder="例：セラミドNP, ヒアルロン酸Na, グリセリン",
                height=100
            )
            
            new_recommended_types = st.multiselect(
                "おすすめ肌タイプ",
                ["乾燥", "脂性", "混合", "普通", "敏感", "エイジングケア", "シミ・くすみ", "ニキビ", "毛穴"]
            )
            
            new_key_points = st.text_area(
                "商品の特徴（100文字以内）",
                placeholder="例：セラミド配合でしっとり洗える。低刺激処方で敏感肌にも◎",
                max_chars=100,
                height=100
            )
        
        submit_product = st.form_submit_button(
            "✅ 商品を追加する",
            use_container_width=True
        )
    
    if submit_product:
        # バリデーション（必須項目のチェック）
        if not new_product_name or not new_brand:
            st.error("⚠️ 商品名とブランド名は必須です")
        else:
            # 成分リストを整形
            ingredients_list = [i.strip() for i in new_main_ingredients.split(",") if i.strip()]
            
            # 新しい商品オブジェクトを作成
            new_product = {
                "id": 1000 + len(st.session_state.custom_products),  # 追加商品はIDを1000番台に
                "product_name": new_product_name,
                "brand": new_brand,
                "category": new_category,
                "main_ingredients": ingredients_list,
                "price_range": new_price_range or "価格未記入",
                "recommended_skin_types": new_recommended_types,
                "key_points": new_key_points or "（説明なし）",
                "good_with_ingredients": []
            }
            
            # セッションに追加
            st.session_state.custom_products.append(new_product)
            
            st.success(f"✅ 「{new_product_name}」を追加しました！")
            st.balloons()  # お祝いアニメーション
    
    # 追加済み商品の一覧
    if st.session_state.custom_products:
        st.markdown("---")
        st.markdown('<div class="section-header">📦 自分で追加した商品</div>', unsafe_allow_html=True)
        
        for product in st.session_state.custom_products:
            display_product_card(product)
        
        # 削除ボタン
        if st.button("🗑️ 追加した商品をすべて削除", type="secondary"):
            st.session_state.custom_products = []
            st.rerun()
    
    st.markdown("---")
    st.markdown("""
    <div class="skin-card">
        <strong>💡 商品追加のヒント</strong>
        <ul style="color:#666; font-size:0.9rem; margin-top:0.5rem;">
            <li>商品の成分表示（裏面）を見ながら入力するとより正確です</li>
            <li>成分は「全成分」の最初の方に書かれているものが主成分です</li>
            <li>追加した商品はおすすめ機能や相性チェックでも使われます</li>
            <li>このセッション中のみ保存されます（ページを閉じるとリセット）</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)


# ============================================================
# フッター
# ============================================================
st.markdown("---")
st.markdown("""
<div style="text-align:center; color:#c0a0cc; font-size:0.8rem; padding:1rem 0;">
    ✨ EriSkin AI | パーソナルスキンケアアドバイザー<br>
    <span style="font-size:0.75rem;">※ このアプリの情報は参考用です。肌トラブルが続く場合は皮膚科医にご相談ください。</span>
</div>
""", unsafe_allow_html=True)
