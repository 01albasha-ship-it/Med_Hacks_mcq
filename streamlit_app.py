import streamlit as st
import time
import json
import random

# ─────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Med Hacks MCQ",
    page_icon="⚕️",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ─────────────────────────────────────────────
# GLOBAL CSS INJECTION
# ─────────────────────────────────────────────
def inject_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Rajdhani:wght@400;600;700&family=Orbitron:wght@700;900&display=swap');

    :root {
        --neon-green:  #39ff14;
        --neon-green2: #00e676;
        --crimson:     #ff1744;
        --amber:       #ffab00;
        --amber2:      #ffd740;
        --slate:       #0d1117;
        --slate2:      #161b22;
        --slate3:      #21262d;
        --slate4:      #30363d;
        --text-main:   #c9d1d9;
        --text-muted:  #8b949e;
        --cyan:        #00e5ff;
        --purple:      #bb86fc;
    }

    html, body, [data-testid="stAppViewContainer"], [data-testid="stApp"] {
        background-color: var(--slate) !important;
        color: var(--text-main) !important;
        font-family: 'Rajdhani', sans-serif !important;
    }

    [data-testid="stHeader"] { background: transparent !important; }
    [data-testid="stSidebar"] { background: var(--slate2) !important; }

    /* Hide default streamlit chrome */
    #MainMenu, footer, header { visibility: hidden; }

    /* Buttons — global override */
    .stButton > button {
        background: transparent !important;
        border: 1.5px solid var(--neon-green) !important;
        color: var(--neon-green) !important;
        font-family: 'Rajdhani', sans-serif !important;
        font-size: 1rem !important;
        font-weight: 600 !important;
        letter-spacing: 0.08em !important;
        border-radius: 4px !important;
        padding: 0.55rem 1.2rem !important;
        transition: background 0.15s, box-shadow 0.15s !important;
        text-transform: uppercase !important;
        width: 100% !important;
    }
    .stButton > button:hover {
        background: rgba(57,255,20,0.08) !important;
        box-shadow: 0 0 14px rgba(57,255,20,0.35) !important;
        color: #fff !important;
    }
    .stButton > button:active {
        background: rgba(57,255,20,0.18) !important;
    }

    /* Radio options */
    [data-testid="stRadio"] label {
        background: var(--slate3) !important;
        border: 1px solid var(--slate4) !important;
        border-radius: 6px !important;
        padding: 0.7rem 1rem !important;
        margin-bottom: 0.4rem !important;
        cursor: pointer !important;
        display: block !important;
        font-size: 1rem !important;
        transition: border-color 0.15s, background 0.15s !important;
    }
    [data-testid="stRadio"] label:hover {
        border-color: var(--cyan) !important;
        background: rgba(0,229,255,0.07) !important;
    }
    [data-testid="stRadio"] > div { gap: 0 !important; }

    /* File uploader */
    [data-testid="stFileUploader"] {
        border: 1px dashed var(--slate4) !important;
        border-radius: 8px !important;
        background: var(--slate2) !important;
        padding: 1rem !important;
    }

    /* Text input */
    .stTextInput > div > div > input {
        background: var(--slate3) !important;
        border: 1px solid var(--slate4) !important;
        color: var(--text-main) !important;
        border-radius: 4px !important;
        font-family: 'Share Tech Mono', monospace !important;
    }

    /* Progress bar */
    [data-testid="stProgress"] > div > div {
        background: var(--neon-green) !important;
        box-shadow: 0 0 8px var(--neon-green) !important;
    }
    [data-testid="stProgress"] > div {
        background: var(--slate3) !important;
        border-radius: 2px !important;
    }

    /* Divider */
    hr { border-color: var(--slate4) !important; }

    /* Scrollbar */
    ::-webkit-scrollbar { width: 6px; }
    ::-webkit-scrollbar-track { background: var(--slate2); }
    ::-webkit-scrollbar-thumb { background: var(--slate4); border-radius: 3px; }

    /* Animations */
    @keyframes flash-green {
        0%   { background: rgba(57,255,20,0.25); }
        100% { background: transparent; }
    }
    @keyframes flash-red {
        0%   { background: rgba(255,23,68,0.30); }
        100% { background: transparent; }
    }
    @keyframes pulse-amber {
        0%, 100% { opacity: 1; }
        50%       { opacity: 0.45; }
    }
    @keyframes glitch {
        0%   { transform: translate(0); }
        20%  { transform: translate(-2px, 1px); }
        40%  { transform: translate(2px, -1px); }
        60%  { transform: translate(-1px, 2px); }
        80%  { transform: translate(1px, -2px); }
        100% { transform: translate(0); }
    }
    @keyframes scanline {
        0%   { background-position: 0 0; }
        100% { background-position: 0 100%; }
    }

    /* Custom card */
    .hud-card {
        background: var(--slate2);
        border: 1px solid var(--slate4);
        border-radius: 8px;
        padding: 1.4rem 1.6rem;
        margin-bottom: 1rem;
        position: relative;
        overflow: hidden;
    }
    .hud-card::before {
        content: '';
        position: absolute;
        inset: 0;
        background: repeating-linear-gradient(
            0deg,
            transparent,
            transparent 3px,
            rgba(255,255,255,0.012) 3px,
            rgba(255,255,255,0.012) 4px
        );
        pointer-events: none;
    }

    .game-title {
        font-family: 'Orbitron', monospace;
        font-size: clamp(1.6rem, 5vw, 2.8rem);
        font-weight: 900;
        color: var(--neon-green);
        text-shadow: 0 0 20px rgba(57,255,20,0.6), 0 0 40px rgba(57,255,20,0.2);
        letter-spacing: 0.05em;
        line-height: 1.1;
        text-align: center;
    }
    .game-subtitle {
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.85rem;
        color: var(--text-muted);
        letter-spacing: 0.15em;
        text-align: center;
        text-transform: uppercase;
    }
    .stat-label {
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.7rem;
        color: var(--text-muted);
        text-transform: uppercase;
        letter-spacing: 0.12em;
    }
    .stat-value {
        font-family: 'Orbitron', monospace;
        font-size: 1.5rem;
        font-weight: 700;
        line-height: 1;
    }
    .neon-green { color: var(--neon-green); text-shadow: 0 0 10px rgba(57,255,20,0.5); }
    .crimson    { color: var(--crimson);    text-shadow: 0 0 10px rgba(255,23,68,0.5);  }
    .amber      { color: var(--amber);      text-shadow: 0 0 10px rgba(255,171,0,0.5);  }
    .cyan       { color: var(--cyan);       text-shadow: 0 0 10px rgba(0,229,255,0.5);  }
    .purple     { color: var(--purple);     text-shadow: 0 0 10px rgba(187,134,252,0.5);}

    .hit-banner {
        background: rgba(57,255,20,0.1);
        border: 1px solid var(--neon-green);
        border-radius: 6px;
        padding: 0.8rem 1.2rem;
        text-align: center;
        font-family: 'Orbitron', monospace;
        font-size: 1.1rem;
        color: var(--neon-green);
        text-shadow: 0 0 12px rgba(57,255,20,0.7);
        animation: flash-green 1.2s ease-out;
        margin-bottom: 0.8rem;
    }
    .damage-banner {
        background: rgba(255,23,68,0.12);
        border: 1px solid var(--crimson);
        border-radius: 6px;
        padding: 0.8rem 1.2rem;
        text-align: center;
        font-family: 'Orbitron', monospace;
        font-size: 1.1rem;
        color: var(--crimson);
        text-shadow: 0 0 12px rgba(255,23,68,0.7);
        animation: flash-red 1.5s ease-out;
        margin-bottom: 0.8rem;
    }
    .explanation-box {
        background: rgba(255,171,0,0.07);
        border-left: 3px solid var(--amber);
        border-radius: 0 6px 6px 0;
        padding: 1rem 1.2rem;
        margin: 0.8rem 0;
    }
    .explanation-box .ex-title {
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.75rem;
        text-transform: uppercase;
        letter-spacing: 0.15em;
        color: var(--amber);
        margin-bottom: 0.5rem;
    }
    .explanation-box .ex-body {
        font-size: 0.97rem;
        color: var(--text-main);
        line-height: 1.6;
    }
    .hp-bar-outer {
        background: var(--slate3);
        border-radius: 3px;
        height: 8px;
        width: 100%;
        overflow: hidden;
        border: 1px solid var(--slate4);
    }
    .hp-bar-inner {
        height: 100%;
        border-radius: 3px;
        transition: width 0.4s ease;
    }
    .streak-badge {
        display: inline-block;
        background: rgba(255,171,0,0.15);
        border: 1px solid var(--amber);
        border-radius: 20px;
        padding: 0.15rem 0.7rem;
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.8rem;
        color: var(--amber2);
        animation: pulse-amber 1.5s infinite;
    }
    .question-num {
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.75rem;
        color: var(--text-muted);
        text-transform: uppercase;
        letter-spacing: 0.15em;
    }
    .question-text {
        font-size: 1.05rem;
        font-weight: 600;
        line-height: 1.65;
        color: var(--text-main);
        margin: 0.6rem 0 1.1rem;
    }
    .summary-row {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 0.55rem 0;
        border-bottom: 1px solid var(--slate4);
        font-size: 0.95rem;
    }
    .tag-correct {
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.7rem;
        background: rgba(57,255,20,0.12);
        color: var(--neon-green);
        border-radius: 4px;
        padding: 0.15rem 0.5rem;
    }
    .tag-wrong {
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.7rem;
        background: rgba(255,23,68,0.12);
        color: var(--crimson);
        border-radius: 4px;
        padding: 0.15rem 0.5rem;
    }
    .corner-accent {
        position: absolute;
        width: 12px;
        height: 12px;
        border-color: var(--neon-green);
        border-style: solid;
        opacity: 0.5;
    }
    .corner-tl { top: 6px; left: 6px;  border-width: 2px 0 0 2px; }
    .corner-br { bottom: 6px; right: 6px; border-width: 0 2px 2px 0; }
    </style>
    """, unsafe_allow_html=True)


# ─────────────────────────────────────────────
# HARDCODED QUESTION BANK
# ─────────────────────────────────────────────
QUESTION_BANK = [
    {
        "id": 1,
        "question": (
            "A 58-year-old man with hypertension, DM type 2, and CKD stage 3 is started on lisinopril. "
            "Two weeks later, his serum creatinine rises from 1.4 to 1.9 mg/dL and potassium increases from 4.2 to 5.6 mEq/L. "
            "The most appropriate next step is:"
        ),
        "options": [
            "A. Discontinue lisinopril immediately — this indicates renal artery stenosis",
            "B. Continue lisinopril; a ≤30% creatinine rise is acceptable and renoprotective",
            "C. Switch to amlodipine to avoid all ACE inhibitor effects",
            "D. Add furosemide to counteract the hyperkalemia without changing the ACEi",
        ],
        "answer": "B",
        "explanation": (
            "A creatinine rise of up to 30–35% after starting an ACE inhibitor in CKD is expected and considered "
            "renoprotective — it reflects reduced efferent arteriolar tone and a drop in glomerular hyperfiltration. "
            "Only rises >30–35% OR severe hyperkalemia (K⁺ >5.5–6.0) mandate discontinuation. The trap here is "
            "reflexively stopping the drug when the creatinine ticks up, which denies the patient its long-term "
            "nephroprotective benefit. Always calculate the % change, not the absolute value."
        ),
    },
    {
        "id": 2,
        "question": (
            "A 34-year-old woman presents with proximal muscle weakness, violaceous papules over the knuckles, "
            "heliotrope rash, and a shawl sign. Aldolase is markedly elevated. "
            "Which cancer screening is MOST indicated at this time?"
        ),
        "options": [
            "A. Colonoscopy only — GI cancers are the most common association",
            "B. CT chest/abdomen/pelvis + age-appropriate cancer screening (e.g., Pap, mammogram)",
            "C. No screening needed — dermatomyositis is never paraneoplastic under age 40",
            "D. MRI of thighs to confirm muscle involvement before any cancer workup",
        ],
        "answer": "B",
        "explanation": (
            "Dermatomyositis is a paraneoplastic phenomenon in ~15–25% of adults. The most common associated cancers "
            "are ovarian, lung, GI, pancreatic, and breast. A comprehensive workup including CT CAP plus "
            "age/sex-appropriate screening (Pap smear, mammogram) is standard. The classic exam trap is thinking "
            "paraneoplastic syndromes only occur in the elderly — dermatomyositis is a major exception and cancer "
            "screening is indicated regardless of age."
        ),
    },
    {
        "id": 3,
        "question": (
            "A 22-year-old college student is brought in unresponsive after a party. HR 110, BP 88/54, pupils 4 mm "
            "and reactive, temperature 39.8°C, RR 22. Friends report he took 'something'. "
            "Labs: Na 118 mEq/L, glucose 92, no ketones. "
            "Which ingestion BEST explains this picture?"
        ),
        "options": [
            "A. Opioids — miosis and respiratory depression are hallmarks",
            "B. MDMA (Ecstasy) — SIADH-type hyponatremia from AVP release + hyperthermia",
            "C. Ethanol — hypoglycemia and miosis are expected",
            "D. Cocaine — causes vasoconstriction and hypertension, not hypotension",
        ],
        "answer": "B",
        "explanation": (
            "MDMA causes massive release of serotonin, norepinephrine, and dopamine. It also triggers inappropriate "
            "ADH (AVP) secretion, leading to severe dilutional hyponatremia — the #1 cause of MDMA-related death "
            "in young women (who are more susceptible due to hormonal effects on aquaporins). Hyperthermia, "
            "tachycardia, and hypotension from volume depletion complete the picture. The trap is assuming pupils "
            "must be pinpoint to rule out opioids — MDMA pupils are mid-range or dilated. Hypertonic saline is the "
            "treatment for symptomatic hyponatremia here, not fluid restriction."
        ),
    },
    {
        "id": 4,
        "question": (
            "A 67-year-old man with COPD (FEV₁ 42% predicted) on tiotropium and salmeterol/fluticasone is admitted "
            "for an acute exacerbation. ABG on 2L NC: pH 7.28, PaCO₂ 68, PaO₂ 54, HCO₃ 30. "
            "The MOST appropriate immediate intervention is:"
        ),
        "options": [
            "A. Increase O₂ to 100% NRB mask to rapidly correct hypoxemia",
            "B. Initiate non-invasive positive pressure ventilation (NIPPV/BiPAP)",
            "C. Intubate immediately — pH <7.30 mandates mechanical ventilation",
            "D. Give IV aminophylline to bronchodilate and improve respiratory drive",
        ],
        "answer": "B",
        "explanation": (
            "Acute hypercapnic respiratory failure in COPD (pH 7.28, PaCO₂ 68) with preserved consciousness is the "
            "classic indication for NIPPV (BiPAP). Randomized trials show NIPPV reduces intubation rates, ICU stay, "
            "and mortality. The traps: (1) High-flow O₂ worsens hypercapnia via Haldane effect and loss of hypoxic "
            "drive — target SpO₂ 88–92%; (2) Immediate intubation is premature if the patient can protect their "
            "airway and cooperate with NIV; (3) Aminophylline is no longer recommended in guidelines due to narrow "
            "therapeutic window and no proven benefit over standard bronchodilators."
        ),
    },
    {
        "id": 5,
        "question": (
            "A 45-year-old woman with no prior cardiac history is found to have a BP of 178/112 on 3 separate occasions. "
            "She has a BMI of 24, non-smoker, takes no medications. Labs: K 3.0 mEq/L, Na 145, creatinine 0.8. "
            "Urine aldosterone-to-renin ratio (ARR) is markedly elevated. "
            "The NEXT best diagnostic step is:"
        ),
        "options": [
            "A. Start spironolactone empirically — hypokalemia confirms primary hyperaldosteronism",
            "B. Adrenal CT scan to identify adenoma vs. bilateral hyperplasia",
            "C. Confirmatory testing (oral salt loading or fludrocortisone suppression test)",
            "D. 24-hour urine metanephrines to rule out pheochromocytoma first",
        ],
        "answer": "C",
        "explanation": (
            "An elevated ARR is a screening test, not diagnostic. Guidelines (Endocrine Society 2016) mandate "
            "confirmatory testing before imaging or treatment — either oral salt loading, IV saline infusion, "
            "fludrocortisone suppression, or captopril challenge. The trap is jumping straight to CT or "
            "spironolactone: CT has poor sensitivity for microadenomas, and empiric treatment without confirmation "
            "risks missing the diagnosis. Also, only 30–40% of primary hyperaldosteronism patients are hypokalemic, "
            "so normokalemia does NOT exclude it. Pheo workup is appropriate if there are episodic symptoms, but "
            "the ARR points strongly to hyperaldosteronism first."
        ),
    },
]

# ─────────────────────────────────────────────
# SESSION STATE INITIALIZER
# ─────────────────────────────────────────────
def init_state():
    defaults = {
        "game_state":       "MAIN_MENU",   # MAIN_MENU | PLAYING | EXPLANATION | GAME_OVER_SUMMARY
        "question_pool":    [],
        "q_index":          0,
        "hp":               100,
        "score":            0,
        "streak":           0,
        "max_streak":       0,
        "wrong_ids":        [],            # IDs of wrong answers for re-deploy
        "answer_log":       [],            # [{q, chosen, correct, was_right}]
        "last_correct":     None,          # True/False/None
        "last_chosen":      None,
        "current_q":        None,
        "redeploy_mode":    False,
        "uploaded_pdf":     None,
        "api_key":          "",
        "show_upload_ui":   False,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

# ─────────────────────────────────────────────
# UTILITY HELPERS
# ─────────────────────────────────────────────
def hp_color(hp: int) -> str:
    if hp >= 75: return "#39ff14"
    if hp >= 50: return "#ffab00"
    if hp >= 25: return "#ff6d00"
    return "#ff1744"

def hearts_display(hp: int) -> str:
    full  = hp // 25
    empty = 4 - full
    return "❤️" * full + "🖤" * empty

def start_game(pool: list, redeploy: bool = False):
    shuffled = pool.copy()
    random.shuffle(shuffled)
    st.session_state.question_pool  = shuffled
    st.session_state.q_index        = 0
    st.session_state.hp             = 100
    st.session_state.score          = 0
    st.session_state.streak         = 0
    st.session_state.max_streak     = 0
    st.session_state.wrong_ids      = []
    st.session_state.answer_log     = []
    st.session_state.last_correct   = None
    st.session_state.last_chosen    = None
    st.session_state.redeploy_mode  = redeploy
    st.session_state.current_q      = shuffled[0] if shuffled else None
    st.session_state.game_state     = "PLAYING"

def load_current_question():
    idx = st.session_state.q_index
    pool = st.session_state.question_pool
    if idx < len(pool):
        st.session_state.current_q = pool[idx]
    else:
        st.session_state.current_q = None

def score_multiplier(streak: int) -> float:
    if streak >= 6: return 3.0
    if streak >= 4: return 2.0
    if streak >= 2: return 1.5
    return 1.0

# ─────────────────────────────────────────────
# UI COMPONENTS
# ─────────────────────────────────────────────
def render_hud():
    hp = st.session_state.hp
    streak = st.session_state.streak
    score  = st.session_state.score
    q_idx  = st.session_state.q_index
    total  = len(st.session_state.question_pool)
    bar_color = hp_color(hp)
    mult = score_multiplier(streak)

    st.markdown(f"""
    <div class="hud-card" style="padding:1rem 1.4rem;">
      <div class="corner-accent corner-tl"></div>
      <div class="corner-accent corner-br"></div>
      <div style="display:flex; justify-content:space-between; align-items:flex-start; flex-wrap:wrap; gap:0.5rem;">

        <div>
          <div class="stat-label">HP</div>
          <div style="font-size:1.3rem; margin-bottom:4px;">{hearts_display(hp)}</div>
          <div class="hp-bar-outer" style="width:110px;">
            <div class="hp-bar-inner" style="width:{hp}%; background:{bar_color}; box-shadow:0 0 6px {bar_color};"></div>
          </div>
        </div>

        <div style="text-align:center;">
          <div class="stat-label">Score</div>
          <div class="stat-value neon-green">{score:,}</div>
          {"<div class='streak-badge'>x" + str(round(mult,1)) + " multiplier</div>" if mult > 1 else ""}
        </div>

        <div style="text-align:right;">
          <div class="stat-label">Progress</div>
          <div class="stat-value cyan">{min(q_idx+1,total)}<span style="font-size:0.9rem;color:var(--text-muted);">/{total}</span></div>
          {"<div class='streak-badge'>" + str(streak) + "x Streak 🔥</div>" if streak >= 2 else ""}
        </div>

      </div>
    </div>
    """, unsafe_allow_html=True)
    st.progress(q_idx / total if total else 0)


def render_question(q: dict):
    st.markdown(f"""
    <div class="question-num">MISSION {st.session_state.q_index + 1} / {len(st.session_state.question_pool)}</div>
    <div class="question-text">{q["question"]}</div>
    """, unsafe_allow_html=True)


def render_feedback():
    lc = st.session_state.last_correct
    if lc is True:
        streak = st.session_state.streak
        mult   = score_multiplier(streak)
        streak_txt = f" &nbsp; {streak}x Streak 🔥  ×{round(mult,1)}" if streak >= 2 else ""
        st.markdown(f"""
        <div class="hit-banner">⚡ CRITICAL HIT! 💥 +{int(100 * mult)} pts{streak_txt}</div>
        """, unsafe_allow_html=True)
    elif lc is False:
        hp = st.session_state.hp
        st.markdown(f"""
        <div class="damage-banner">💔 DAMAGE TAKEN — {hp} HP remaining</div>
        """, unsafe_allow_html=True)


def render_explanation(q: dict):
    chosen = st.session_state.last_chosen
    correct_letter = q["answer"]
    correct_text = next(o for o in q["options"] if o.startswith(correct_letter + "."))
    chosen_text  = chosen if chosen else "—"

    st.markdown(f"""
    <div style="margin:0.3rem 0 0.2rem;">
      <span style="color:var(--crimson); font-weight:700;">✗ You chose:</span>
      <span style="color:var(--text-muted); font-size:0.92rem;"> {chosen_text}</span>
    </div>
    <div style="margin-bottom:0.6rem;">
      <span style="color:var(--neon-green); font-weight:700;">✓ Correct:</span>
      <span style="color:var(--text-main); font-size:0.92rem;"> {correct_text}</span>
    </div>
    <div class="explanation-box">
      <div class="ex-title">⚠ High-Yield Exam Trap — Field Debrief</div>
      <div class="ex-body">{q["explanation"]}</div>
    </div>
    """, unsafe_allow_html=True)


# ─────────────────────────────────────────────
# SCREEN RENDERERS
# ─────────────────────────────────────────────
def screen_main_menu():
    st.markdown("""
    <div style="text-align:center; padding: 1.5rem 0 0.5rem;">
      <div class="game-title">MED HACKS MCQ</div>
      <div class="game-subtitle" style="margin-top:0.4rem;">tactical clinical warfare · board edition</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="hud-card" style="margin-top:1.2rem;">
      <div class="corner-accent corner-tl"></div>
      <div class="corner-accent corner-br"></div>
      <div style="display:grid; grid-template-columns:1fr 1fr; gap:1.1rem; text-align:center;">
        <div>
          <div class="stat-label">questions loaded</div>
          <div class="stat-value neon-green">5</div>
        </div>
        <div>
          <div class="stat-label">starting HP</div>
          <div class="stat-value amber">100%</div>
        </div>
        <div>
          <div class="stat-label">max combo</div>
          <div class="stat-value cyan">×3.0</div>
        </div>
        <div>
          <div class="stat-label">difficulty</div>
          <div class="stat-value crimson">BOARD</div>
        </div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("⚔️  DEPLOY — BEGIN MISSION", key="btn_start"):
            start_game(QUESTION_BANK, redeploy=False)
            st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)

    with st.expander("📡  AI INTEGRATION — Upload PDF / API Key"):
        render_upload_panel()

    st.markdown("""
    <div style="margin-top:1.5rem; text-align:center; font-family:'Share Tech Mono',monospace; font-size:0.72rem; color:var(--text-muted); letter-spacing:0.1em;">
      INTERNAL MEDICINE · PHARMACOLOGY · BOARD TRAPS<br>
      BUILD 1.0.0 — CLASSIFIED
    </div>
    """, unsafe_allow_html=True)


def screen_playing():
    q = st.session_state.current_q
    if q is None:
        # All questions done — won!
        st.session_state.game_state = "GAME_OVER_SUMMARY"
        st.rerun()
        return

    render_hud()
    st.markdown("<div style='height:0.6rem'></div>", unsafe_allow_html=True)
    render_feedback()
    render_question(q)

    # If last answer was wrong, show explanation first with a "Continue" button
    if st.session_state.last_correct is False and st.session_state.game_state == "EXPLANATION":
        render_explanation(q)
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("▶  CONTINUE MISSION", key="btn_continue"):
                if st.session_state.hp <= 0:
                    st.session_state.game_state = "GAME_OVER_SUMMARY"
                else:
                    # Advance to next question
                    st.session_state.q_index += 1
                    st.session_state.last_correct = None
                    st.session_state.last_chosen  = None
                    load_current_question()
                    if st.session_state.current_q is None:
                        st.session_state.game_state = "GAME_OVER_SUMMARY"
                    else:
                        st.session_state.game_state = "PLAYING"
                st.rerun()
        return

    # Answer selection
    option_labels = [opt.split(". ", 1)[1] if ". " in opt else opt for opt in q["options"]]
    option_full   = q["options"]

    chosen_full = st.radio(
        "Select your answer:",
        option_full,
        key=f"radio_q_{q['id']}",
        label_visibility="collapsed",
        format_func=lambda x: x,
    )

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🎯  LOCK IN ANSWER", key=f"submit_q_{q['id']}"):
            chosen_letter = chosen_full[0]  # "A", "B", etc.
            is_correct    = (chosen_letter == q["answer"])
            mult          = score_multiplier(st.session_state.streak)

            st.session_state.last_chosen  = chosen_full
            st.session_state.last_correct = is_correct

            # Log answer
            st.session_state.answer_log.append({
                "question": q["question"][:80] + "…",
                "chosen":   chosen_full,
                "correct":  next(o for o in q["options"] if o.startswith(q["answer"] + ".")),
                "was_right": is_correct,
            })

            if is_correct:
                pts = int(100 * mult)
                st.session_state.score  += pts
                st.session_state.streak += 1
                st.session_state.max_streak = max(st.session_state.max_streak, st.session_state.streak)
                # Advance immediately
                st.session_state.q_index += 1
                load_current_question()
                if st.session_state.current_q is None:
                    st.session_state.game_state = "GAME_OVER_SUMMARY"
                else:
                    st.session_state.game_state = "PLAYING"
            else:
                st.session_state.streak  = 0
                st.session_state.hp     -= 25
                if q["id"] not in st.session_state.wrong_ids:
                    st.session_state.wrong_ids.append(q["id"])
                st.session_state.game_state = "EXPLANATION"

            st.rerun()


def screen_game_over():
    hp    = st.session_state.hp
    score = st.session_state.score
    log   = st.session_state.answer_log
    ms    = st.session_state.max_streak
    total = len(st.session_state.question_pool)
    correct_count = sum(1 for a in log if a["was_right"])
    wrong_count   = total - correct_count
    won = hp > 0 and st.session_state.q_index >= total

    # Header
    if won:
        st.markdown("""
        <div style="text-align:center; padding:1rem 0;">
          <div style="font-family:'Orbitron',monospace; font-size:1.8rem; font-weight:900; color:#39ff14;
                      text-shadow:0 0 20px rgba(57,255,20,0.6);">MISSION COMPLETE</div>
          <div style="font-family:'Share Tech Mono',monospace; font-size:0.8rem; color:#8b949e; letter-spacing:0.15em;">
            ALL TARGETS NEUTRALISED
          </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div style="text-align:center; padding:1rem 0;">
          <div style="font-family:'Orbitron',monospace; font-size:1.8rem; font-weight:900; color:#ff1744;
                      text-shadow:0 0 20px rgba(255,23,68,0.6);">CASUALTIES SUSTAINED</div>
          <div style="font-family:'Share Tech Mono',monospace; font-size:0.8rem; color:#8b949e; letter-spacing:0.15em;">
            RETURN TO BASE FOR DEBRIEFING
          </div>
        </div>
        """, unsafe_allow_html=True)

    # Stats block
    st.markdown(f"""
    <div class="hud-card">
      <div class="corner-accent corner-tl"></div>
      <div class="corner-accent corner-br"></div>
      <div style="display:grid; grid-template-columns:1fr 1fr 1fr; gap:1rem; text-align:center;">
        <div>
          <div class="stat-label">Final Score</div>
          <div class="stat-value neon-green">{score:,}</div>
        </div>
        <div>
          <div class="stat-label">Accuracy</div>
          <div class="stat-value cyan">{int(correct_count/total*100) if total else 0}%</div>
        </div>
        <div>
          <div class="stat-label">Max Streak</div>
          <div class="stat-value amber">{ms}🔥</div>
        </div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    # Answer log
    st.markdown("""
    <div style="font-family:'Share Tech Mono',monospace; font-size:0.75rem; text-transform:uppercase;
                letter-spacing:0.12em; color:var(--text-muted); margin:1rem 0 0.5rem;">
    ── Combat Log ──
    </div>
    """, unsafe_allow_html=True)

    for i, entry in enumerate(log, 1):
        tag = '<span class="tag-correct">CORRECT</span>' if entry["was_right"] else '<span class="tag-wrong">WRONG</span>'
        st.markdown(f"""
        <div class="summary-row">
          <span style="font-size:0.88rem;">{i}. {entry["question"]}</span>
          {tag}
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Action buttons
    wrong_qs = [q for q in st.session_state.question_pool if q["id"] in st.session_state.wrong_ids]

    col1, col2 = st.columns(2)
    with col1:
        if st.button("🏠  Main Menu", key="btn_menu"):
            for k in list(st.session_state.keys()):
                del st.session_state[k]
            st.rerun()
    with col2:
        if st.button("🔄  Full Restart", key="btn_restart"):
            start_game(QUESTION_BANK, redeploy=False)
            st.rerun()

    if wrong_qs:
        st.markdown(f"""
        <div style="background:rgba(255,23,68,0.07); border:1px solid rgba(255,23,68,0.3);
                    border-radius:8px; padding:1rem 1.2rem; margin:0.8rem 0; text-align:center;">
          <div style="font-family:'Orbitron',monospace; font-size:0.9rem; color:#ff1744; margin-bottom:0.3rem;">
            ⚠ {len(wrong_qs)} WEAKNESS{'' if len(wrong_qs)==1 else 'ES'} DETECTED
          </div>
          <div style="font-family:'Share Tech Mono',monospace; font-size:0.75rem; color:var(--text-muted);">
            Your error patterns are locked and loaded. Re-deploy to eliminate them.
          </div>
        </div>
        """, unsafe_allow_html=True)

        col_a, col_b, col_c = st.columns([1, 3, 1])
        with col_b:
            if st.button("🚀  Re-deploy: Conquer Mistakes", key="btn_redeploy"):
                start_game(wrong_qs, redeploy=True)
                st.rerun()
    else:
        st.markdown("""
        <div style="background:rgba(57,255,20,0.07); border:1px solid rgba(57,255,20,0.3);
                    border-radius:8px; padding:1rem 1.2rem; margin:0.8rem 0; text-align:center;">
          <div style="font-family:'Orbitron',monospace; font-size:0.9rem; color:#39ff14;">
            🏆 FLAWLESS VICTORY — Zero Weaknesses Detected
          </div>
        </div>
        """, unsafe_allow_html=True)


def render_upload_panel():
    st.markdown("""
    <div style="font-family:'Share Tech Mono',monospace; font-size:0.78rem; color:var(--text-muted);
                letter-spacing:0.1em; text-transform:uppercase; margin-bottom:0.7rem;">
      Upload a PDF lecture and an API key to generate custom questions
    </div>
    """, unsafe_allow_html=True)

    uploaded = st.file_uploader(
        "Drop PDF lecture file",
        type=["pdf"],
        key="pdf_uploader",
        label_visibility="collapsed",
        help="Upload a PDF lecture to generate custom MCQs from its content.",
    )
    api_key = st.text_input(
        "Gemini / Claude API Key",
        type="password",
        placeholder="Enter your API key here…",
        key="api_key_input",
        label_visibility="collapsed",
    )

    if uploaded and api_key:
        st.markdown("""
        <div style="background:rgba(57,255,20,0.07); border:1px solid rgba(57,255,20,0.25);
                    border-radius:6px; padding:0.7rem 1rem; margin-top:0.5rem;
                    font-family:'Share Tech Mono',monospace; font-size:0.78rem; color:#39ff14;">
          ✓ PDF + API key received. AI question generation will activate on the next build update.
        </div>
        """, unsafe_allow_html=True)
    elif uploaded:
        st.markdown("""
        <div style="background:rgba(255,171,0,0.08); border:1px solid rgba(255,171,0,0.3);
                    border-radius:6px; padding:0.7rem 1rem; margin-top:0.5rem;
                    font-family:'Share Tech Mono',monospace; font-size:0.78rem; color:#ffab00;">
          ⚡ PDF loaded. Add your API key to enable AI question generation.
        </div>
        """, unsafe_allow_html=True)
    elif api_key:
        st.markdown("""
        <div style="background:rgba(255,171,0,0.08); border:1px solid rgba(255,171,0,0.3);
                    border-radius:6px; padding:0.7rem 1rem; margin-top:0.5rem;
                    font-family:'Share Tech Mono',monospace; font-size:0.78rem; color:#ffab00;">
          ⚡ API key stored. Upload a PDF to enable AI question generation.
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div style="font-family:'Share Tech Mono',monospace; font-size:0.68rem; color:#8b949e;
                letter-spacing:0.08em; text-transform:uppercase; margin-top:0.6rem;">
      Supported: Google Gemini 1.5 · Anthropic Claude · OpenAI GPT-4o<br>
      JSON schema: { id, question, options[], answer, explanation }
    </div>
    """, unsafe_allow_html=True)


# ─────────────────────────────────────────────
# MAIN ROUTER
# ─────────────────────────────────────────────
def main():
    init_state()
    inject_css()

    state = st.session_state.game_state

    if state == "MAIN_MENU":
        screen_main_menu()
    elif state in ("PLAYING", "EXPLANATION"):
        screen_playing()
    elif state == "GAME_OVER_SUMMARY":
        screen_game_over()
    else:
        st.error(f"Unknown game state: {state}")


if __name__ == "__main__":
    main()
