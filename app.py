import streamlit as st

st.set_page_config(page_title="16タイプ戦略ラボ", layout="centered")
QUESTIONS = [
    ("EI", "初対面の場でも自分から話しかける", 1),
    ("EI", "休日は1人で静かに充電したい", -1),
    ("EI", "人と話しながら考えを整理する派だ", 1),
    ("NS", "未来の可能性や概念に強く惹かれる", 1),
    ("NS", "マニュアル通りに確実に進めるのが得意", -1),
]
def build_report(code4, at):
    is_e, is_n, is_t, is_j = code4[0]=="E", code4[1]=="N", code4[2]=="T", code4[3]=="J"
    return {
        "trait": f"{code4}-{at}型は{'外向・直観' if is_e and is_n else '内向・直観' if is_n else '現実・実践'}を軸に物事を捉える特性を持ちます。",
        "career": ("本質を見抜く洞察力", "完璧主義による疲労", "企画・戦略・研究職", "コンサルタント、クリエイター、専門職"),
        "growth": ("1人で深く思考する時間・意義ある挑戦" if not is_e else "仲間との対話・新しい刺激", "意味のない単純作業・感情的な対立"),
        "relation": ("相手の立場に立つ深い共感力と誠実さ", "我慢を溜め込み突然距離を置く傾向"),
        "hope": f"{code4}-{at}のあなたが持つ独自の視点は、周りの人に必ず希望と気づきを与えます。自分のペースを信じて進んでください。"
    }
st.title("16タイプ性格診断＆戦略ラボ")
opts = ["強く同意(+4)", "同意(+3)", "やや同意(+2)", "少し同意(+1)", "少し反対(-1)", "やや反対(-2)", "反対(-3)", "強く反対(-4)"]
scores = {"EI": 0, "NS": 0, "TF": 0, "JP": 0, "AT": 0}
for i, (ax, txt, d) in enumerate(QUESTIONS):
    ans = st.select_slider(f"Q{i+1}. {txt}", opts, value="少し同意(+1)", key=f"q{i}")
    scores[ax] += (4 - opts.index(ans) if opts.index(ans) < 4 else 3 - opts.index(ans)) * d
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="16タイプ性格診断＆戦略ラボ", layout="centered")

def scroll_to(target_id):
    components.html(f"<script>window.parent.document.getElementById('{target_id}')?.scrollIntoView({{behavior:'smooth',block:'center'}});</script>", height=0)
