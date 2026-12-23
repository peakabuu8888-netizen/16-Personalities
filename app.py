import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="16タイプ性格診断＆戦略ラボ", layout="centered")

def scroll_to(target_id):
    components.html(f"<script>window.parent.document.getElementById('{target_id}')?.scrollIntoView({{behavior:'smooth',block:'center'}});</script>", height=0)
QUESTIONS = [
    ("EI", "初対面の人が多い集まりでも自分から話しかける", 1), ("EI", "休日は1人で静かに充電したい", -1), ("EI", "話しながら考えをまとめる派だ", 1), ("EI", "大人数では聞き役で帰宅後に疲れる", -1), ("EI", "新しい環境への挑戦にワクワクする", 1),
    ("EI", "電話に出る前に少し心の準備がいる", -1), ("EI", "人前で意見を発表するのに抵抗がない", 1), ("EI", "交友関係は広く浅くより狭く深くを好む", -1), ("EI", "沈黙が続くと自分から話題を振る", 1), ("EI", "自分の内面を他人に話すのは慎重だ", -1),
    ("NS", "目の前の事実より未来の可能性に惹かれる", 1), ("NS", "マニュアル通りに確実に進めるのが得意", -1), ("NS", "言葉の裏にある意味や流れを読み取る", 1), ("NS", "抽象論より今すぐ使える実践法を重視する", -1), ("NS", "ゼロから新しい仕組みを構想するのが好き", 1),
    ("NS", "過去の実績に基づく確実な方法を信頼する", -1), ("NS", "細部より全体のコンセプトを先に知りたい", 1), ("NS", "空想より目の前の現実的な課題に意識が向く", -1), ("NS", "比喩や物語から深いインスピレーションを得る", 1), ("NS", "五感で確かめられる事実がないと納得できない", -1),
    ("TF", "決断時は感情より客観的データや論理を優先する", 1), ("TF", "正論で論破するより場の調和や気持ちを優先する", -1), ("TF", "悩み相談では共感より先に解決策を分析する", 1), ("TF", "映画やニュースで感情移入して涙ぐむことが多い", -1), ("TF", "公平なルールが適用され例外を作るべきではない", 1),
]
QUESTIONS += [
    ("TF", "批判されている人を見ると非があっても擁護したくなる", -1), ("TF", "優しいより有能・論理的と褒められる方が嬉しい", 1), ("TF", "周囲の不機嫌やピリピリした空気に影響されやすい", -1), ("TF", "成果のためなら多少ドライな判断も必要だと思う", 1), ("TF", "迷ったときは計算より心がワクワクするかで決める", -1),
    ("JP", "スケジュールは事前に細かく立て予定通りだと安心する", 1), ("JP", "締め切りギリギリに集中力が爆発するタイプだ", -1), ("JP", "選択肢は早めに絞り込み結論を出したい", 1), ("JP", "急な予定変更やハプニングも柔軟に楽しめる", -1), ("JP", "作業前にタスクの優先順位を整理しないと落ち着かない", 1),
    ("JP", "ToDoリストを作っても気分で順番を変えてしまう", -1), ("JP", "約束の時間や期限は厳守すべきで遅れるのに抵抗がある", 1), ("JP", "休憩は全部終わってからではなく合間に自由に入れたい", -1), ("JP", "白黒はっきりした基準やルールがある方が動きやすい", 1), ("JP", "新情報が入れば一度決めた方針でもすぐ転換できる", -1),
    ("AT", "一度下した決断について後からクヨクヨ後悔しない", 1), ("AT", "他人の一言が気になり自分の欠点を何度も思い返す", -1), ("AT", "プレッシャーのかかる場面でも自分のペースを保てる", 1), ("AT", "常に「もっと完璧にしなければ」と焦りを抱えやすい", -1), ("AT", "ストレスを感じても切り替えが早く精神的にタフだ", 1),
    ("AT", "まだ起きていない最悪のケースを想像して不安になる", -1), ("AT", "他人と自分を比べて嫉妬や劣等感を抱くことは少ない", 1), ("AT", "周囲の期待に応えようと頑張りすぎて疲れを溜め込む", -1), ("AT", "自分の能力や判断力に対して根拠のある自信がある", 1), ("AT", "ちょっとしたミスでも「自分はダメだ」と揺さぶられる", -1),
]
def get_report(c4, at):
    e, n, t, j = c4[0]=="E", c4[1]=="N", c4[2]=="T", c4[3]=="J"
    return {
        "trait": f"【{c4}-{at}の基本構造】{'外向(E)' if e else '内向(I)'}×{'直観(N)' if n else '現実(S)'}×{'思考(T)' if t else '感情(F)'}×{'判断(J)' if j else '知覚(P)'}の特性を持ち、{'揺るぎない自己肯定感と行動力' if at=='A' else '繊細なリスク察知力と高い向上心'}を発揮します。",
        "c_str": f"{'未来の可能性や本質を見抜く戦略眼' if n else '現実の課題を確実に処理する実務力'}と、{'論理的で公平な判断力' if t else '人の心に寄り添う深い共感力'}",
        "c_weak": f"{'細部のルーティン作業での消耗' if n else '前例のない抽象的な議論へのストレス'}、および{'感情的な配慮の不足' if t else '人間関係の気疲れ'}",
        "c_fit": f"{'企画・戦略立案・研究開発・クリエイティブ領域' if n else 'プロジェクト管理・現場改善・専門実務領域'}",
        "c_job": f"{'コンサルタント、マーケター、作家、起業家、心理カウンセラー' if n else 'エンジニア、管理職、医療・金融専門職、公務員、職人'}",
        "g_up": f"{'知的な刺激と未来を語り合う時間' if n else '目に見える成果の達成と実践的な学び'}、{'1人で深く内省する静かな時間' if not e else '仲間とアイデアをぶつけ合う活気ある場'}",
        "g_down": f"{'意味を感じられない単純作業や過度な干渉' if n else '根拠のない精神論や急な方針変更'}、{'大人数の浅い社交' if not e else '孤立した単調な環境'}",
        "r_str": f"{'相手の本質を理解し、誠実に信頼関係を築く力' if not e else '場を明るく巻き込み、前向きなエネルギーを広げる力'}",
        "r_weak": f"{'本音を溜め込みすぎて限界で突然距離を置く傾向' if not t else '正論を優先して相手の感情を置き去りにする傾向'}（対策：小さな違和感の段階で言葉にして共有する）",
        "hope": f"{c4}-{at}であるあなたの視点と感性は、他の誰にも代えがたい唯一無二の武器です。弱みさえも強みの裏返しとして受け入れ、あなたらしい歩幅で進めば、必ず道は開けます。"
    }
st.title("16タイプ性格診断＆戦略ラボ")
opts = ["強く同意(+4)", "同意(+3)", "やや同意(+2)", "少し同意(+1)", "少し反対(-1)", "やや反対(-2)", "反対(-3)", "強く反対(-4)"]
if "ans" not in st.session_state: st.session_state.ans = {}
if "step" not in st.session_state: st.session_state.step = 0
if "focus" not in st.session_state: st.session_state.focus = 0
s, e = st.session_state.step * 10, st.session_state.step * 10 + 10
st.progress((st.session_state.step + 1) / 5, text=f"ステップ {st.session_state.step + 1} / 5（{s+1}〜{e}問目）")
for i in range(s, e):
    ax, txt, d = QUESTIONS[i]
    is_cur = (i == st.session_state.focus)
    with st.container(border=is_cur):
        st.markdown(f"{'👉 **【現在回答中】** ' if is_cur else ''}**Q{i+1}. {txt}**")
        val = st.radio(f"q_{i}", opts, index=opts.index(st.session_state.ans.get(i, "少し同意(+1)")), horizontal=True, label_visibility="collapsed", key=f"r_{i}")
        if val != st.session_state.ans.get(i):
            st.session_state.ans[i] = val; st.session_state.focus = min(i + 1, 49); st.rerun()
c1, c2 = st.columns(2)
if st.session_state.step > 0 and c1.button("⬅ 前の10問へ"):
    st.session_state.step -= 1; st.session_state.focus = st.session_state.step * 10; st.rerun()
if st.session_state.step < 4 and c2.button("次の10問へ進む ➡", type="primary"):
    st.session_state.step += 1; st.session_state.focus = st.session_state.step * 10; st.rerun()
if st.session_state.step == 4 and c2.button("✨ 診断結果を見る", type="primary"):
    st.session_state.done = True; st.rerun()
if st.session_state.get("done"):
    sc = {"EI": 0, "NS": 0, "TF": 0, "JP": 0, "AT": 0}
    for i, (ax, _, d) in enumerate(QUESTIONS):
        idx = opts.index(st.session_state.ans.get(i, "少し同意(+1)"))
        sc[ax] += (4 - idx if idx < 4 else 3 - idx) * d
    pct = {k: max(5, min(95, int(50 + (v / 40) * 45) or 51)) for k, v in sc.items()}
    c4 = f"{'E' if pct['EI']>=50 else 'I'}{'N' if pct['NS']>=50 else 'S'}{'T' if pct['TF']>=50 else 'F'}{'J' if pct['JP']>=50 else 'P'}"
    at = "A" if pct["AT"] >= 50 else "T"
    rp = get_report(c4, at)
    st.header(f"🎉 診断結果：{c4}-{at}")
    st.subheader("① 性格特性（5軸バランス＆解説）")
    for k, l, r in [("EI","外向(E)","内向(I)"),("NS","直観(N)","現実(S)"),("TF","思考(T)","感情(F)"),("JP","判断(J)","知覚(P)"),("AT","自己主張(-A)","慎重(-T)")]:
        st.write(f"**{l} {pct[k]}% vs {100-pct[k]}% {r}**"); st.progress(pct[k] / 100)
    st.info(rp["trait"])
    st.subheader("② あなたのキャリアパス")
    st.write(f"**1. あなたの強み**：{rp['c_str']}\n\n**2. あなたの弱み**：{rp['c_weak']}\n\n**3. 向いているキャリア**：{rp['c_fit']}\n\n**4. キャリアに合った仕事**：{rp['c_job']}")
    st.subheader("③ 自己成長")
    st.write(f"**1. あなたを元気にさせるもの**：{rp['g_up']}\n\n**2. あなたを疲れさせるもの**：{rp['g_down']}")
    st.subheader("④ あなたの人間関係")
    st.write(f"**1. 対人関係の強み**：{rp['r_str']}\n\n**2. 対人関係の弱み**：{rp['r_weak']}")
    st.subheader("⑤ 総合的な総論と希望ある言葉")
    st.success(rp["hope"])
