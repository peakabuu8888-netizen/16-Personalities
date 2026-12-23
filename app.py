import streamlit as st
import html

st.set_page_config(
    page_title="16タイプ性格診断＆人生・対人戦略ラボ",
    page_icon="🧭",
    layout="centered"
)

# カスタムCSS（横棒グラフ・カードデザイン）
st.markdown("""
<style>
    .result-header {
        background: linear-gradient(135deg, #2b5876 0%, #4e4376 100%);
        color: white;
        padding: 28px 20px;
        border-radius: 16px;
        text-align: center;
        margin-bottom: 24px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    .type-code {
        font-size: 2.6rem;
        font-weight: 800;
        letter-spacing: 2px;
        margin: 0;
    }
    .type-title {
        font-size: 1.3rem;
        font-weight: 600;
        margin-top: 6px;
        opacity: 0.95;
    }
    .bar-wrapper {
        background: #f8f9fa;
        border: 1px solid #e9ecef;
        border-radius: 12px;
        padding: 16px;
        margin-bottom: 14px;
    }
    .bar-title {
        font-weight: 700;
        font-size: 0.95rem;
        color: #333;
        margin-bottom: 6px;
        display: flex;
        justify-content: space-between;
    }
    .bar-labels {
        display: flex;
        justify-content: space-between;
        font-size: 0.85rem;
        font-weight: 600;
        margin-top: 6px;
    }
    .progress-bg {
        width: 100%;
        height: 14px;
        background-color: #e0e0e0;
        border-radius: 7px;
        overflow: hidden;
        display: flex;
    }
</style>
""", unsafe_allow_html=True)

# 質問データ（5軸 × 10問 = 全50問）
# dir: 1 なら「同意する」で左側(E, N, T, J, A)に加点、-1 なら右側(I, S, F, P, T)に加点
QUESTIONS = [
    # 1. エネルギー (E vs I) - 10問
    {"axis": "EI", "text": "初対面の人が多い集まりでも、自分から話しかけて場を楽しむことが多い。", "dir": 1},
    {"axis": "EI", "text": "休日は誰かと外出するより、1人で静かにエネルギーを充電したい。", "dir": -1},
    {"axis": "EI", "text": "考えを整理するとき、頭の中でじっくり練るより誰かに話しながらまとめる派だ。", "dir": 1},
    {"axis": "EI", "text": "大人数の会話では聞き役に回ることが多く、帰宅後にどっと疲れを感じる。", "dir": -1},
    {"axis": "EI", "text": "新しい環境やコミュニティに飛び込むことにワクワクする。", "dir": 1},
    {"axis": "EI", "text": "電話がかかってくると、出る前に少し心の準備が必要になる。", "dir": -1},
    {"axis": "EI", "text": "注目を浴びたり、人前で意見を発表したりすることにあまり抵抗がない。", "dir": 1},
    {"axis": "EI", "text": "交友関係は「広く浅く」よりも「狭く深く」を好む。", "dir": -1},
    {"axis": "EI", "text": "沈黙が続くと気まずさを感じ、自分から話題を振ることが多い。", "dir": 1},
    {"axis": "EI", "text": "自分の内面やプライベートな考えを他人に打ち明けるのは慎重になる。", "dir": -1},

    # 2. 意識 (N vs S) - 10問
    {"axis": "NS", "text": "目の前の具体的な事実よりも、「もし〜だったら？」という未来の可能性や概念に惹かれる。", "dir": 1},
    {"axis": "NS", "text": "説明書やマニュアルの手順通りに、確実かつ現実的に物事を進めるのが得意だ。", "dir": -1},
    {"axis": "NS", "text": "会話の中で、言葉の裏にある隠れた意味や全体のパターンを無意識に読み取ろうとする。", "dir": 1},
    {"axis": "NS", "text": "抽象的な理論や哲学の話より、今すぐ使える実践的なノウハウの方が価値があると思う。", "dir": -1},
    {"axis": "NS", "text": "日常のルーティンをこなすより、ゼロから新しいアイデアや仕組みを構想するのが好きだ。", "dir": 1},
    {"axis": "NS", "text": "過去の経験や実績に基づいた確実な方法を、新しい試みよりも信頼する。", "dir": -1},
    {"axis": "NS", "text": "物事の細かいディテールよりも、全体のコンセプトや大きな流れを先に把握したい。", "dir": 1},
    {"axis": "NS", "text": "空想にふけることは少なく、今この瞬間の現実的な課題に意識が向いている。", "dir": -1},
    {"axis": "NS", "text": "比喩表現や象徴的なストーリーから深いインスピレーションを受けることが多い。", "dir": 1},
    {"axis": "NS", "text": "五感で確かめられる事実やデータがないと、なかなか納得できない。", "dir": -1},

    # 3. 気質 (T vs F) - 10問
    {"axis": "TF", "text": "重要な決断を下すときは、人の感情よりも客観的なデータや論理的整合性を最優先する。", "dir": 1},
    {"axis": "TF", "text": "議論で正論を言って相手を論破するより、場の調和や相手の気持ちを傷つけないことを選ぶ。", "dir": -1},
    {"axis": "TF", "text": "友人から悩みを相談されたとき、共感するよりも先に解決策や原因を分析してしまう。", "dir": 1},
    {"axis": "TF", "text": "映画やニュースを見て、登場人物の感情に強く移入して涙ぐむことがよくある。", "dir": -1},
    {"axis": "TF", "text": "公平で一貫したルールが適用されるべきであり、個人的な情実で例外を作るべきではない。", "dir": 1},
    {"axis": "TF", "text": "誰かが批判されているのを見ると、たとえその人に非があっても擁護したくなる。", "dir": -1},
    {"axis": "TF", "text": "褒められるときは「優しいね」よりも「有能だね・論理的だね」と言われる方が嬉しい。", "dir": 1},
    {"axis": "TF", "text": "周りの人が不機嫌だったりピリピリしていると、自分の気分まで大きく影響を受ける。", "dir": -1},
    {"axis": "TF", "text": "効率や成果を上げるためなら、多少ドライな判断を下すことも必要だと思う。", "dir": 1},
    {"axis": "TF", "text": "選択に迷ったときは、頭での計算よりも「心が納得するか・ワクワクするか」で決める。", "dir": -1},

    # 4. 戦術 (J vs P) - 10問
    {"axis": "JP", "text": "旅行や仕事のスケジュールは事前に細かく計画を立て、予定通りに完了すると安心する。", "dir": 1},
    {"axis": "JP", "text": "締め切りギリギリになってから集中力が爆発するタイプで、計画通りに進めるのは窮屈だ。", "dir": -1},
    {"axis": "JP", "text": "選択肢は早めに絞り込んで結論を出したい。未決定の状態が続くとストレスを感じる。", "dir": 1},
    {"axis": "JP", "text": "急な予定変更やハプニングが起きても、「なんとかなる」と柔軟にその場の流れを楽しめる。", "dir": -1},
    {"axis": "JP", "text": "作業を始める前に、まずデスク周りやタスクの優先順位を整理しないと落ち着かない。", "dir": 1},
    {"axis": "JP", "text": "ToDoリストを作っても、その日の気分や興味の移り変わりで順番を変えてしまう。", "dir": -1},
    {"axis": "JP", "text": "約束の時間や期限は厳守すべきであり、遅れることに対して強い抵抗がある。", "dir": 1},
    {"axis": "JP", "text": "遊びや休憩は「やるべきことが全部終わってから」ではなく、合間に自由に入れたい。", "dir": -1},
    {"axis": "JP", "text": "物事には白黒はっきりした基準やルールがあった方が動きやすい。", "dir": 1},
    {"axis": "JP", "text": "新しい情報が入ったら、一度決めた方針でもすぐに方向転換できる身軽さがある。", "dir": -1},

    # 5. アイデンティティ (A: 自己主張型 vs T: 慎重型) - 10問
    {"axis": "AT", "text": "一度下した自分の決断について、後から「あれで良かったのか」とクヨクヨ後悔することは少ない。", "dir": 1},
    {"axis": "AT", "text": "他人の何気ない一言や評価が気になり、自分の欠点や失敗を何度も思い返してしまう。", "dir": -1},
    {"axis": "AT", "text": "プレッシャーのかかる場面でも、比較的落ち着いて自分のペースを保つことができる。", "dir": 1},
    {"axis": "AT", "text": "常に「もっと完璧にしなければ」という焦りや自己批判の感覚を抱えやすい。", "dir": -1},
    {"axis": "AT", "text": "ストレスを感じても切り替えが早く、精神的にタフな方だと思う。", "dir": 1},
    {"axis": "AT", "text": "まだ起きていない未来のトラブルや最悪のケースを想像して不安になることが多い。", "dir": -1},
    {"axis": "AT", "text": "他人と自分を比べて嫉妬したり、劣等感を抱いたりすることはあまりない。", "dir": 1},
    {"axis": "AT", "text": "周囲からの期待に応えようと頑張りすぎて、知らず知らずのうちに疲れを溜め込む。", "dir": -1},
    {"axis": "AT", "text": "自分の能力や判断力に対して、根拠のある自信を持っている。", "dir": 1},
    {"axis": "AT", "text": "ちょっとしたミスでも「自分はダメだ」と感情が大きく揺さぶられることがある。", "dir": -1},
]

# タイプ別詳細データ（INFJは超詳細版、他タイプも理論的フレームワーク完備）
TYPE_PROFILES = {
    "INFJ": {
        "name": "提唱者型（静かなる理想主義の戦略家）",
        "color": "#33a474",
        "summary": "深い洞察力と強い信念を併せ持つ、全人口でも希少なタイプ。表面的な事象の裏にある本質や人の心の動きを直感的に見抜き、理想の実現に向けて静かに、しかし粘り強く行動します。",
        "theory": """
**【認知機能メカニズム（ユング心理学ベース）】**
* **主機能：内向的直観（Ni）** — 断片的な情報から未来の展開や本質的なパターンを無意識に統合します。「なぜか分からないが、こうなる確信がある」という鋭い洞察の源泉です。
* **補助機能：外向的感情（Fe）** — 他者の感情や場の空気を敏感に察知し、調和と共感を生み出します。
* **第三機能：内向的思考（Ti）** — 自分の直感や価値観に矛盾がないか、独自の論理基準で厳密に検証します。
* **劣等機能：外向的感覚（Se）** — 目の前の物理的な刺激や突発的なマルチタスクにはエネルギーを消耗しやすい傾向があります。
        """,
        "life_strategy": """
1. **「1人の聖域」をスケジュールに強制組み込みする**
   外向的感情（Fe）が常に他人の感情を吸収してしまうため、意識的に情報と人間関係を遮断する「孤独な時間」を確保しないとバーンアウト（燃え尽き）を起こします。
2. **「意義・パーパス」が明確な領域で戦う**
   単なる利益追求や単純作業ではモチベーションが枯渇します。「誰かの人生を良くする」「社会の本質的な課題を解決する」といった大義がある環境で圧倒的な集中力を発揮します。
3. **完璧主義を手放し「60点で世に出す」習慣を持つ**
   理想が高すぎるあまり行動開始が遅れがちです。まずは小さく試作し、現実のフィードバック（Se）を取り入れることで戦略の精度が飛躍的に高まります。
        """,
        "interpersonal_strategy": """
1. **「ドアスラム（突然の絶縁）」を防ぐ境界線（バウンダリー）の設定**
   我慢に我慢を重ねて限界を超えると、ある日突然シャッターを下ろして関係を断つ傾向があります。不満が20%の段階で「私はこう感じる」と小出しに言語化する練習が有効です。
2. **「察してほしい」を封印し、論理（Ti）で翻訳して伝える**
   あなたの直感的な気づきは他者には見えていません。感覚的な表現ではなく、「〇〇という理由で、△△を提案したい」と因果関係を言語化すると周囲の協力が得やすくなります。
3. **深く語り合える少数の「魂の理解者」を大切にする**
   浅く広い社交は消耗するだけです。価値観や人生観を深く議論できる1〜3人の親友・パートナーとの時間を最優先してください。
        """
    }
}

def get_type_detail(code4, at_code):
    if code4 in TYPE_PROFILES:
        base = TYPE_PROFILES[code4]
    else:
        e_i = ("外向型 (E)", "外部の世界や他者との交流からエネルギーを得て、行動しながら思考を洗練させます。") if code4[0] == "E" else ("内向型 (I)", "内面の思考や1人の時間からエネルギーを充電し、深く熟考してから行動に移します。")
        n_s = ("直観型 (N)", "事実の裏にある可能性・パターン・未来のビジョンを重視し、抽象的な概念を操ります。") if code4[1] == "N" else ("現実型 (S)", "五感で捉えられる具体的な事実・実績・実用性を重視し、着実に成果を積み上げます。")
        t_f = ("思考型 (T)", "客観的な論理・公平性・因果関係を基準に意思決定を行い、問題解決を最優先します。") if code4[2] == "T" else ("感情型 (F)", "人間関係の調和・共感・個人の価値観を基準に意思決定を行い、周囲の幸福を重視します。")
        j_p = ("判断型 (J)", "計画性・秩序・明確な結論を好み、目標に向かってスケジュール通りに物事を完遂します。") if code4[3] == "J" else ("知覚型 (P)", "柔軟性・自由・選択肢の余白を好み、状況の変化に合わせて臨機応変に対応します。")

        role_color = "#88619a" if code4[1]=="N" and code4[2]=="T" else (
                     "#33a474" if code4[1]=="N" and code4[2]=="F" else (
                     "#4298b4" if code4[1]=="S" and code4[3]=="J" else "#e4ae3a"))

        base = {
            "name": f"{code4}型（{'分析家' if role_color=='#88619a' else '外交官' if role_color=='#33a474' else '番人' if role_color=='#4298b4' else '探検家'}グループ）",
            "color": role_color,
            "summary": f"{e_i[0]}・{n_s[0]}・{t_f[0]}・{j_p[0]}の4つの特性が組み合わさったタイプです。独自の情報処理スタイルと意思決定基準を持ち、特定の環境下で非常に高いパフォーマンスを発揮します。",
            "theory": f"""
**【4軸の認知構造メカニズム】**
* **エネルギー方向：{e_i[0]}** — {e_i[1]}
* **情報収集スタイル：{n_s[0]}** — {n_s[1]}
* **意思決定の軸：{t_f[0]}** — {t_f[1]}
* **行動・生活様式：{j_p[0]}** — {j_p[1]}
            """,
            "life_strategy": f"""
1. **強みである「{n_s[0]} × {t_f[0]}」が評価される土俵を選ぶ**
   自分の苦手なスタイルを無理に矯正するより、{'未来構想やアイデア創出' if code4[1]=='N' else '現場の確実なオペレーションと改善'}、かつ{'論理的な仕組み化・分析' if code4[2]=='T' else '人の感情に寄り添うサポートや調整'}が求められる役割にリソースを集中させてください。
2. **エネルギー収支の最適化（{e_i[0]}の法則）**
   {'人と関わる予定を意図的に入れることでアイデアと活力が湧きます。孤立しすぎない環境設計が鍵です。' if code4[0]=='E' else '予定を詰め込みすぎず、必ず1人で思考を整理する空白時間を確保することで本来の実力が戻ります。'}
3. **行動習慣のハック（{j_p[0]}の活用）**
   {'マイルストーンと期限を明確に区切ることで安心感と推進力が生まれます。' if code4[3]=='J' else 'ガチガチに計画を固めず、選択肢を残したまま走りながら微調整する方が高い成果を出せます。'}
            """,
            "interpersonal_strategy": f"""
1. **自分と「反対の意思決定軸（{'F: 感情・共感' if code4[2]=='T' else 'T: 論理・事実'}）」への翻訳スキルを持つ**
   コミュニケーションの摩擦の多くは「論理（T）と感情（F）のすれ違い」から生じます。相手がどちらを重視するタイプか観察し、{'結論の前にまず相手の気持ちや労いを一言添える' if code4[2]=='T' else '感情だけでなく具体的な事実やメリットもセットで伝える'}ことで信頼が劇的に深まります。
2. **距離感のルールを事前に共有する**
   {'連絡頻度や相談のスタイルを最初にオープンに伝えておくと、すれ違いを防げます。' if code4[0]=='E' else '返信が遅れることがある点や1人の時間が必要なことを事前に伝えておくと、誤解されずに済みます。'}
3. **相性の良い補完関係を築く**
   自分と同じ{'直観（N）' if code4[1]=='N' else '現実（S）'}の視点を持つ相手とは話が通じやすく、反対の視点を持つ相手とは弱点を補い合う最強のパートナーになれます。
            """
        }

    if at_code == "A":
        at_section = """
**【-A（自己主張型）のメンタル・行動特性】**
* ストレス耐性が高く、過去の失敗を引きずりにくい安定した自己肯定感を持っています。
* **注意点と戦略**：周囲の危機感や細かなリスクに鈍感になり、「まあ大丈夫だろう」と楽観視しすぎる傾向があります。重要なプロジェクトでは、慎重型（-T）の人の意見をあえて聞き入れることで死角をなくせます。
        """
    else:
        at_section = """
**【-T（慎重型）のメンタル・行動特性】**
* 向上心が非常に高く、細部への気づきやリスク管理能力に優れています。現状に満足せず常に自分をアップデートできる強みがあります。
* **注意点と戦略**：他人の評価や過去のミスを反芻（はんすう）して自己批判に陥りやすい傾向があります。「事実」と「自分の感情的解釈」を紙に書き出して切り離す習慣を持つと、抜群の安定感を手に入れられます。
        """
    return base, at_section

def render_bar(title, left_label, right_label, left_pct, color):
    right_pct = 100 - left_pct
    dominant_side = f"{left_label} ({left_pct}%)" if left_pct >= 50 else f"{right_label} ({right_pct}%)"
    html_code = f"""
    <div class="bar-wrapper">
        <div class="bar-title">
            <span>{html.escape(title)}</span>
            <span style="color:{color};">{html.escape(dominant_side)}</span>
        </div>
        <div class="progress-bg">
            <div style="width:{left_pct}%; background-color:{color}; height:100%;"></div>
            <div style="width:{right_pct}%; background-color:#cfd8dc; height:100%;"></div>
        </div>
        <div class="bar-labels">
            <span style="color:{color if left_pct>=50 else '#666'};">{left_pct}% {html.escape(left_label)}</span>
            <span style="color:{color if right_pct>50 else '#666'};">{html.escape(right_label)} {right_pct}%</span>
        </div>
    </div>
    """
    st.markdown(html_code, unsafe_allow_html=True)

# メインUI
st.title("🧭 16タイプ性格診断＆人生・対人戦略ラボ")
st.caption("全50問・8段階精密評価｜性格分析・人生戦略・対人戦略をすべて【鍵なし・完全無料】で解説します。")

mode = st.radio(
    "モードを選択してください",
    ["📝 全50問の精密診断を受ける（8段階評価）", "🔍 4文字タイプを直接選んで戦略を見る"],
    horizontal=True
)

st.divider()

if mode == "📝 全50問の精密診断を受ける（8段階評価）":
    # 8段階評価（中立なし）
    choices = {
        "強く同意する (+4)": 4,
        "同意する (+3)": 3,
        "やや同意する (+2)": 2,
        "どちらかといえば同意 (+1)": 1,
        "どちらかといえば反対 (-1)": -1,
        "やや反対する (-2)": -2,
        "反対する (-3)": -3,
        "強く反対する (-4)": -4,
    }

    if "test_answers" not in st.session_state:
        st.session_state["test_answers"] = {i: "どちらかといえば同意 (+1)" for i in range(len(QUESTIONS))}
    if "page_idx" not in st.session_state:
        st.session_state["page_idx"] = 0

    page = st.session_state["page_idx"]
    per_page = 10
    total_pages = len(QUESTIONS) // per_page
    start_q = page * per_page
    end_q = start_q + per_page

    st.progress((page + 1) / total_pages, text=f"ステップ {page + 1} / {total_pages}（全50問中 {start_q + 1}〜{end_q}問目）")
    st.write("中立（どちらともいえない）はありません。直感で近い方を選んでください。")

    for idx in range(start_q, end_q):
        q = QUESTIONS[idx]
        st.markdown(f"**Q{idx+1}. {q['text']}**")
        st.session_state["test_answers"][idx] = st.select_slider(
            label=f"q_{idx}",
            options=list(choices.keys()),
            value=st.session_state["test_answers"][idx],
            label_visibility="collapsed"
        )
        st.write("")

    col_prev, col_next = st.columns(2)
    with col_prev:
        if page > 0:
            if st.button("⬅️ 前の10問へ戻る", use_container_width=True):
                st.session_state["page_idx"] -= 1
                st.rerun()

    with col_next:
        if page < total_pages - 1:
            if st.button("次の10問へ進む ➡️", use_container_width=True):
                st.session_state["page_idx"] += 1
                st.rerun()
        else:
            if st.button("✨ 全50問の診断結果と戦略を見る", type="primary", use_container_width=True):
                # 各軸10問 × 最大4点 = -40 〜 +40
                scores = {"EI": 0, "NS": 0, "TF": 0, "JP": 0, "AT": 0}
                for idx, q in enumerate(QUESTIONS):
                    ans_label = st.session_state["test_answers"][idx]
                    scores[q["axis"]] += choices[ans_label] * q["dir"]

                pcts = {}
                for axis, s in scores.items():
                    # -40〜+40 を 5%〜95% に変換
                    raw_pct = int(round(50 + (s / 40.0) * 45))
                    if raw_pct == 50:
                        raw_pct = 51
                    pcts[axis] = max(5, min(95, raw_pct))

                c1 = "E" if pcts["EI"] >= 50 else "I"
                c2 = "N" if pcts["NS"] >= 50 else "S"
                c3 = "T" if pcts["TF"] >= 50 else "F"
                c4 = "J" if pcts["JP"] >= 50 else "P"
                c5 = "A" if pcts["AT"] >= 50 else "T"

                st.session_state["result_code4"] = f"{c1}{c2}{c3}{c4}"
                st.session_state["result_at"] = c5
                st.session_state["result_pcts"] = pcts
                st.rerun()

else:
    col1, col2 = st.columns(2)
    all_16 = [
        "INFJ", "INFP", "ENFJ", "ENFP",
        "INTJ", "INTP", "ENTJ", "ENTP",
        "ISTJ", "ISFJ", "ESTJ", "ESFJ",
        "ISTP", "ISFP", "ESTP", "ESFP"
    ]
    with col1:
        sel_4 = st.selectbox("性格タイプ（4文字）", all_16, index=0)
    with col2:
        sel_at = st.selectbox("アイデンティティ（-A / -T）", ["A（自己主張型）", "T（慎重型）"], index=0)

    if st.button("📖 このタイプの戦略レポートを表示する", use_container_width=True):
        at_char = sel_at[0]
        st.session_state["result_code4"] = sel_4
        st.session_state["result_at"] = at_char
        st.session_state["result_pcts"] = {
            "EI": 72 if sel_4[0] == "E" else 28,
            "NS": 76 if sel_4[1] == "N" else 24,
            "TF": 70 if sel_4[2] == "T" else 30,
            "JP": 74 if sel_4[3] == "J" else 26,
            "AT": 75 if at_char == "A" else 25,
        }

# 結果表示セクション
if "result_code4" in st.session_state:
    st.divider()
    code4 = st.session_state["result_code4"]
    at_code = st.session_state["result_at"]
    pcts = st.session_state["result_pcts"]
    detail, at_section = get_type_detail(code4, at_code)

    st.markdown(f"""
    <div class="result-header" style="background: linear-gradient(135deg, {detail['color']} 0%, #2c3e50 100%);">
        <div>あなたの性格タイプ</div>
        <div class="type-code">{code4}-{at_code}</div>
        <div class="type-title">{html.escape(detail['name'])}</div>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("📊 5つの性格指標バランス")
    render_bar("1. エネルギーの方向", "外向型 (E)", "内向型 (I)", pcts["EI"], "#4298b4")
    render_bar("2. ものの見方・意識", "直観型 (N)", "現実型 (S)", pcts["NS"], "#e4ae3a")
    render_bar("3. 判断の基準・気質", "思考型 (T)", "感情型 (F)", pcts["TF"], "#33a474")
    render_bar("4. 外界への接し方・戦術", "判断型 (J)", "知覚型 (P)", pcts["JP"], "#88619a")
    render_bar("5. アイデンティティ（神経特性）", "自己主張型 (-A)", "慎重型 (-T)", pcts["AT"], "#f25e62")

    st.subheader("🔓 鍵なし詳細分析＆戦略レポート")
    tab1, tab2, tab3, tab4 = st.tabs([
        "🧠 性格分析・理論構造",
        "🚀 人生戦略・キャリア",
        "🤝 対人戦略・人間関係",
        "🛡️ -A / -T メンタル戦略"
    ])

    with tab1:
        st.markdown(f"**【総合プロファイル】**\n\n{detail['summary']}")
        st.markdown("---")
        st.markdown(detail["theory"])

    with tab2:
        st.markdown(f"### {code4}-{at_code} が人生を最大化するための3つの戦略")
        st.markdown(detail["life_strategy"])

    with tab3:
        st.markdown(f"### {code4}-{at_code} の対人戦略・コミュニケーション術")
        st.markdown(detail["interpersonal_strategy"])

    with tab4:
        st.markdown(at_section)
