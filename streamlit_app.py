import streamlit as st

QUIZZES = [
    {
        "question": "日本で一番長い川はどれ？",
        "options": ["利根川", "石狩川", "信濃川", "最上川"],
        "answer": "信濃川",
        "explanation": "信濃川（千曲川）は全長367kmで日本最長です。流域面積は利根川が日本最大です。",
    },
    {
        "question": "タコの心臓はいくつある？",
        "options": ["1つ", "2つ", "3つ", "4つ"],
        "answer": "3つ",
        "explanation": "エラに血を送る2つの心臓と、全身に送る1つの心臓で計3つあります。",
    },
    {
        "question": "「1円玉」の材料は何？",
        "options": ["銀", "アルミニウム", "ニッケル", "スズ"],
        "answer": "アルミニウム",
        "explanation": "1円玉はアルミニウム100%でできており、重さはちょうど1gです。",
    },
    {
        "question": "太陽系の惑星で、自転が「逆向き（東から西へ）」なのはどれ？",
        "options": ["火星", "木星", "金星", "海王星"],
        "answer": "金星",
        "explanation": "金星（と天王星）は他の多くの惑星と逆向きに自転しています。",
    },
    {
        "question": "バナナは植物学的にどれに分類される？",
        "options": ["木の実", "草本（ハーブ）の果実", "根菜", "キノコ類"],
        "answer": "草本（ハーブ）の果実",
        "explanation": "バナナの木のように見える茎は「偽茎（ぎけい）」で、植物学的には大型の草です。",
    },
]

st.set_page_config(page_title="雑学4択クイズ", page_icon="🧠")
st.title("🧠 雑学4択クイズ")

# セッション状態の初期化
if "index" not in st.session_state:
    st.session_state.index = 0
    st.session_state.score = 0
    st.session_state.submitted = False
    st.session_state.last_correct = False

total = len(QUIZZES)
idx = st.session_state.index

# 全問終了画面
if idx >= total:
    st.success(f"🎉 クイズ終了！スコア: {st.session_state.score} / {total} 問正解")
    rate = st.session_state.score / total
    if rate == 1.0:
        st.balloons()
        st.write("全問正解！雑学マスターです。")
    elif rate >= 0.6:
        st.write("なかなかの物知りですね！")
    else:
        st.write("もう一度挑戦してハイスコアを狙いましょう。")

    if st.button("もう一度遊ぶ"):
        st.session_state.index = 0
        st.session_state.score = 0
        st.session_state.submitted = False
        st.session_state.last_correct = False
        st.rerun()
    st.stop()

# 進捗と現在のスコア
st.progress((idx + (1 if st.session_state.submitted else 0)) / total)
st.caption(f"第 {idx + 1} / {total} 問 ｜ 現在のスコア: {st.session_state.score} 点")

quiz = QUIZZES[idx]
st.subheader(quiz["question"])

choice = st.radio(
    "選択肢を選んでください",
    quiz["options"],
    key=f"q_{idx}",
    disabled=st.session_state.submitted,
)

# 回答ボタン
if not st.session_state.submitted:
    if st.button("回答する", type="primary"):
        st.session_state.submitted = True
        if choice == quiz["answer"]:
            st.session_state.score += 1
            st.session_state.last_correct = True
        else:
            st.session_state.last_correct = False
        st.rerun()
else:
    if st.session_state.last_correct:
        st.success(f"⭕ 正解！（{quiz['answer']}）")
    else:
        st.error(f"❌ 不正解… 正解は「{quiz['answer']}」です。")
    st.info(f"💡 解説: {quiz['explanation']}")

    label = "結果を見る" if idx + 1 == total else "次の問題へ"
    if st.button(label, type="primary"):
        st.session_state.index += 1
        st.session_state.submitted = False
        st.rerun()
