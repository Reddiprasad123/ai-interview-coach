from dotenv import load_dotenv
import os
import streamlit as st
import random
import plotly.graph_objects as go
import uuid
from datetime import datetime

from questions import QUESTION_BANK
from core.database import (
    save_question_to_db,
    save_session_summary,
    get_all_sessions,
    get_session_questions
)
from core.question_engine import generate_question, evaluate_answer
from core.voice_output import speak_text, stop_speaking
from core.voice_input import listen_answer
from ui.styles import get_css
from ui.components import (
    render_header,
    render_question_card,
    render_score_card,
    render_feedback_cards,
    render_report_cards,
    render_verdict
)

load_dotenv()

# ── Page Config ──
st.set_page_config(
    page_title="PrepIQ — AI Interview Coach",
    page_icon="🧠",
    layout="wide"
)

# ── Apply CSS ──
st.markdown(get_css(), unsafe_allow_html=True)

# ── Star Background ──
# ── Star Background ──
st.markdown("""
<div class="stars-container" id="starsContainer"></div>
<script>
    var container = document.getElementById('starsContainer');
    var starCount = 200;
    for(var i = 0; i < starCount; i++){
        var star = document.createElement('div');
        var rand = Math.random();
        var size, duration, opacity, pxSize, glow;

        if(rand < 0.6){
            size = 'small';
            pxSize = '2px';
            duration = (8 + Math.random() * 4) + 's';
            opacity = 1.0;
            glow = '0 0 6px 3px rgba(255,255,255,0.95)';
        } else if(rand < 0.85){
            size = 'medium';
            pxSize = '4px';
            duration = (6 + Math.random() * 3) + 's';
            opacity = 1.0;
            glow = '0 0 10px 5px rgba(255,255,255,1.0), 0 0 4px 2px #fff';
        } else {
            size = 'large';
            pxSize = '6px';
            duration = (4 + Math.random() * 2) + 's';
            opacity = 1.0;
            glow = '0 0 18px 8px rgba(255,255,255,1.0), 0 0 6px 3px #fff, 0 0 2px 1px #aef';
        }

        star.style.position = 'absolute';
        star.style.borderRadius = '50%';
        star.style.width = pxSize;
        star.style.height = pxSize;
        star.style.backgroundColor = '#ffffff';
        star.style.boxShadow = glow;
        star.style.opacity = opacity;
        star.style.left = (Math.random() * 100) + '%';
        star.style.top = '100%';
        star.style.animation = 'parallaxFall ' + duration + ' linear infinite';
        star.style.animationDelay = '-' + (Math.random() * parseFloat(duration)) + 's';
        container.appendChild(star);
    }
</script>
""", unsafe_allow_html=True)
# ── Job Roles ──
job_roles = {
    "AI & Machine Learning": [
        "Prompt Engineer",
        "Machine Learning Engineer",
        "Data Scientist",
        "NLP Engineer",
        "AI Research Engineer",
        "LLM Engineer"
    ],
    "Software Development": [
        "Python Developer",
        "Java Developer",
        "Frontend Developer",
        "Backend Developer"
    ],
    "Data": [
        "Data Analyst",
        "Data Engineer",
        "Business Intelligence Analyst"
    ],
    "Cloud & DevOps": [
        "Cloud Engineer",
        "DevOps Engineer",
        "Site Reliability Engineer"
    ],
    "Other IT Roles": [
        "QA Tester",
        "Cybersecurity Analyst",
        "System Administrator"
    ]
}

# ── Session State Init ──
defaults = {
    "page": "home",
    "started": False,
    "question_number": 1,
    "current_question": None,
    "scores": [],
    "answered": False,
    "job_role": None,
    "subcategory": None,
    "interview_complete": False,
    "previous_questions": [],
    "last_result": None,
    "session_id": None,
    "experience_level": "Beginner",
    "exp_level": "Beginner",
    "voice_enabled": False,
    "voice_gender": "Female",
}
for key, val in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = val

# ── Header ──
render_header()

# ── Top Navigation — RIGHT side ──
col_spacer, col_home, col_dash = st.columns([3, 1, 1])
with col_home:
    if st.button("⌂ Home", use_container_width=True, key="nav_btn_home"):
        st.session_state.page = "home"
        st.session_state.started = False
        st.session_state.interview_complete = False
        st.rerun()
with col_dash:
    if st.button("▦ Dashboard", use_container_width=True, key="nav_btn_dashboard"):
        st.session_state.page = "dashboard"
        st.rerun()

st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)
# ════════════════════════════════════════
# HOME SCREEN
# ════════════════════════════════════════
if st.session_state.page == "home" and not st.session_state.started:

    st.markdown("### Select Your Role & Topic")
    st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        category = st.selectbox(
            "Category",
            ["-- Select Category --"] + list(job_roles.keys()),
            key="sel_category"
        )
    with col2:
        if category == "-- Select Category --":
            st.selectbox("Job Role", ["-- Select Role --"], key="sel_role")
            role = None
        else:
            role = st.selectbox(
                "Job Role",
                ["-- Select Role --"] + job_roles[category],
                key="sel_role"
            )
            if role == "-- Select Role --":
                role = None

    if role and role in QUESTION_BANK:
        subcategories = list(QUESTION_BANK[role].keys())
        subcategory = st.selectbox(
            "Topic / Subcategory",
            ["-- Select Topic --"] + subcategories,
            key="sel_subcategory"
        )
        if subcategory == "-- Select Topic --":
            subcategory = None
        else:
            total_q = len(QUESTION_BANK[role][subcategory])
            st.markdown(f"""
            <div class="info-box">
                <strong>{total_q} questions</strong> available.
                You will be asked <strong>10 randomly selected questions</strong>
                — different every session.
            </div>
            """, unsafe_allow_html=True)
    elif role:
        subcategory = st.selectbox(
            "Topic",
            ["-- Select Topic --", "General", "Technical", "Behavioral", "Project Based"],
            key="sel_topic"
        )
        if subcategory == "-- Select Topic --":
            subcategory = None
        else:
            st.markdown("""
            <div class="info-box">
                AI will generate 10 unique questions for this role and topic.
            </div>
            """, unsafe_allow_html=True)
    else:
        subcategory = None

    # ── Experience Level ──
    st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)
    st.markdown("### Select Your Experience Level")
    st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)

    col_exp1, col_exp2 = st.columns(2)
    with col_exp1:
        beginner_type = "primary" if st.session_state.experience_level == "Beginner" else "secondary"
        if st.button("Beginner", use_container_width=True, type=beginner_type, key="exp_btn_beginner"):
            st.session_state.experience_level = "Beginner"
            st.rerun()
    with col_exp2:
        advanced_type = "primary" if st.session_state.experience_level == "Advanced" else "secondary"
        if st.button("Advanced", use_container_width=True, type=advanced_type, key="exp_btn_advanced"):
            st.session_state.experience_level = "Advanced"
            st.rerun()

    if st.session_state.experience_level == "Beginner":
        st.markdown("""
        <div class="info-box" style="border-color:rgba(72,187,120,0.3); color:#9ae6b4">
            <strong>Beginner Mode</strong> — Basic questions, beginner-friendly evaluation.
            Simple correct answers get good scores.
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="info-box" style="border-color:rgba(159,122,234,0.3); color:#d6bcfa">
            <strong>Advanced Mode</strong> — In-depth questions, strict evaluation.
            Detailed technical answers required for high scores.
        </div>
        """, unsafe_allow_html=True)

    # ── Voice Settings ──
    st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)
    st.markdown("### Voice Settings")
    st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)

    col_v1, col_v2 = st.columns(2)
    with col_v1:
        voice_enabled = st.toggle(
            "Enable Voice Mode",
            value=st.session_state.voice_enabled,
            key="toggle_voice"
        )
        st.session_state.voice_enabled = voice_enabled
    with col_v2:
        if st.session_state.voice_enabled:
            gender = st.radio(
                "Select Voice",
                ["Female", "Male"],
                index=0 if st.session_state.voice_gender == "Female" else 1,
                horizontal=True,
                key="radio_voice_gender"
            )
            st.session_state.voice_gender = gender

    if st.session_state.voice_enabled:
        st.markdown("""
        <div class="info-box" style="border-color:rgba(72,187,120,0.3); color:#9ae6b4">
            <strong>Voice Mode ON</strong> — AI will read questions aloud.
            You can speak your answer or type it.
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="info-box">
            <strong>Voice Mode OFF</strong> — Enable to hear questions
            and speak your answers.
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<div style='height:1.5rem'></div>", unsafe_allow_html=True)

    # ── Start Button ──
    if st.button("Start Interview →", type="primary", use_container_width=True, key="btn_start_home"):
        if not role or role == "-- Select Role --":
            st.toast("Please select a Job Role!", icon="⚠️")
            st.stop()
        elif not subcategory or subcategory == "-- Select Topic --":
            st.toast("Please select a Topic!", icon="⚠️")
            st.stop()

        seed = random.randint(100000, 999999)
        random.seed(seed)

        st.session_state.job_role = role
        st.session_state.subcategory = subcategory
        st.session_state.session_id = str(uuid.uuid4())[:8]
        st.session_state.exp_level = st.session_state.experience_level
        st.session_state.started = True
        st.session_state.page = "interview"
        st.session_state.question_number = 1
        st.session_state.scores = []
        st.session_state.answered = False
        st.session_state.interview_complete = False
        st.session_state.previous_questions = []
        st.session_state.last_result = None

        # Clear selections for next time
        for k in ["sel_category", "sel_role", "sel_subcategory", "sel_topic"]:
            if k in st.session_state:
                del st.session_state[k]

        with st.spinner("Preparing your interview..."):
            q = generate_question(
                st.session_state.job_role,
                st.session_state.subcategory,
                1,
                [],
                QUESTION_BANK,
                st.session_state.exp_level
            )
            st.session_state.current_question = q
            st.session_state.previous_questions.append(q)
        st.rerun()
# ════════════════════════════════════════
# INTERVIEW SCREEN
# ════════════════════════════════════════
elif st.session_state.page == "interview" and st.session_state.started and not st.session_state.interview_complete:

    # ── Back Button ──
    col_back, col_spacer = st.columns([1, 5])
    with col_back:
        if st.button("← Back", use_container_width=True, key="btn_back_interview"):
            st.session_state.page = "home"
            st.session_state.started = False
            st.session_state.question_number = 1
            st.session_state.scores = []
            st.session_state.answered = False
            st.session_state.interview_complete = False
            st.session_state.previous_questions = []
            st.session_state.last_result = None
            st.session_state.current_question = None
            st.session_state.job_role = None
            st.session_state.subcategory = None
            st.rerun()

    st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)

    # ── Stats Bar ──
    avg = round(sum(st.session_state.scores) / len(st.session_state.scores), 1) if st.session_state.scores else 0
    exp_color = "#9ae6b4" if st.session_state.exp_level == "Beginner" else "#d6bcfa"

    st.markdown(f"""
    <div class="stats-row">
        <div class="stat-box">
            <div class="stat-label">Role</div>
            <div class="stat-value">{st.session_state.job_role}</div>
        </div>
        <div class="stat-box">
            <div class="stat-label">Topic</div>
            <div class="stat-value">{st.session_state.subcategory}</div>
        </div>
        <div class="stat-box">
            <div class="stat-label">Level</div>
            <div class="stat-value" style="color:{exp_color}">
                {st.session_state.exp_level}
            </div>
        </div>
        <div class="stat-box">
            <div class="stat-label">Question</div>
            <div class="stat-value">{st.session_state.question_number} / 10</div>
        </div>
        <div class="stat-box">
            <div class="stat-label">Avg Score</div>
            <div class="stat-value" style="color:#63b3ed">{avg} / 10</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Progress Bar ──
    progress_pct = st.session_state.question_number / 10
    st.progress(progress_pct)
    st.markdown(
        f"<div style='text-align:right; color:#4a5568; font-size:0.8rem; margin-top:-0.5rem'>"
        f"{int(progress_pct * 100)}% complete</div>",
        unsafe_allow_html=True
    )

    st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)

    # ── Question ──
    question_text = st.session_state.current_question or ""
    render_question_card(question_text, st.session_state.question_number)

    # ── Voice Read Question ──
    if st.session_state.get("voice_enabled", False) and question_text:
        col_speak, col_stop = st.columns([1, 1])
        with col_speak:
            if st.button(
                "🔊 Read Question",
                use_container_width=True,
                key=f"btn_speak_{st.session_state.question_number}"
            ):
                with st.spinner("Reading question..."):
                    speak_text(
                        question_text,
                        st.session_state.get("voice_gender", "Female")
                    )
        with col_stop:
            if st.button(
                "⏹ Stop",
                use_container_width=True,
                key=f"btn_stop_{st.session_state.question_number}"
            ):
                stop_speaking()

    # ── Answer or Result ──
    if not st.session_state.answered:
        st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)

        # ── Voice Record ──
        if st.session_state.get("voice_enabled", False):
            st.markdown("""
            <div class="info-box">
                Click <strong>Record Answer</strong> to speak,
                or type below.
            </div>
            """, unsafe_allow_html=True)

            if st.button(
                "🎤 Record Answer",
                use_container_width=True,
                key=f"btn_record_{st.session_state.question_number}"
            ):
                with st.spinner("Listening... Speak now!"):
                    spoken = listen_answer()
                    if spoken:
                        st.session_state[f"voice_text_{st.session_state.question_number}"] = spoken
                        st.success(f"Heard: {spoken}")
                    else:
                        st.error("Could not hear. Please try again or type your answer.")

        # ── Text Area ──
        voice_key = f"voice_text_{st.session_state.question_number}"
        area_key = f"ans_{st.session_state.question_number}"

        if voice_key in st.session_state and area_key not in st.session_state:
            st.session_state[area_key] = st.session_state[voice_key]

        user_answer = st.text_area(
            "Your Answer",
            placeholder="Type your answer here or use Record Answer above...",
            height=160,
            key=area_key
        )

        col_a, col_b = st.columns([3, 1])
        with col_a:
            if st.button(
                "Submit Answer",
                type="primary",
                use_container_width=True,
                key="btn_submit_answer"
            ):
                if not user_answer.strip():
                    st.error("Please write your answer before submitting.")
                else:
                    with st.spinner("Evaluating your answer..."):
                        result = evaluate_answer(
                            st.session_state.job_role,
                            st.session_state.subcategory,
                            st.session_state.current_question,
                            user_answer,
                            st.session_state.get("exp_level", "Beginner")
                        )
                    st.session_state.scores.append(result["score"])
                    st.session_state.answered = True
                    st.session_state.last_result = result
                    save_question_to_db(
                        st.session_state.session_id,
                        st.session_state.job_role,
                        st.session_state.subcategory,
                        st.session_state.current_question,
                        user_answer,
                        result["score"],
                        result["feedback"],
                        result["model_answer"]
                    )
                    st.rerun()
        with col_b:
            if st.button(
                "Skip →",
                use_container_width=True,
                key="btn_skip_question"
            ):
                st.session_state.scores.append(0)
                st.session_state.answered = True
                st.session_state.last_result = {
                    "score": 0,
                    "feedback": "Question skipped.",
                    "model_answer": "You skipped this question."
                }
                st.rerun()

    else:
        result = st.session_state.last_result
        render_score_card(result["score"])
        st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)
        render_feedback_cards(result["feedback"], result["model_answer"])
        st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)

        if st.session_state.question_number < 10:
            if st.button(
                "Next Question →",
                type="primary",
                use_container_width=True,
                key="btn_next_question"
            ):
                st.session_state.question_number += 1
                st.session_state.answered = False
                st.session_state.last_result = None
                with st.spinner("Loading next question..."):
                    q = generate_question(
                        st.session_state.job_role,
                        st.session_state.subcategory,
                        st.session_state.question_number,
                        st.session_state.previous_questions,
                        QUESTION_BANK,
                        st.session_state.get("exp_level", "Beginner")
                    )
                    st.session_state.current_question = q
                    st.session_state.previous_questions.append(q)
                st.rerun()
        else:
            if st.button(
                "View Report",
                type="primary",
                use_container_width=True,
                key="btn_view_report"
            ):
                save_session_summary(
                    st.session_state.session_id,
                    st.session_state.job_role,
                    st.session_state.subcategory,
                    st.session_state.scores
                )
                st.session_state.interview_complete = True
                st.session_state.page = "report"
                st.rerun()
# ════════════════════════════════════════
# FINAL REPORT SCREEN
# ════════════════════════════════════════
elif st.session_state.page == "report" and st.session_state.interview_complete:

    scores = st.session_state.scores
    st.markdown("## Interview Report")
    st.markdown(f"""
    <div style='color:#4a5568; font-size:0.85rem; margin-bottom:1rem'>
        Session: #{st.session_state.session_id} &nbsp;|&nbsp;
        Role: {st.session_state.job_role} &nbsp;|&nbsp;
        Topic: {st.session_state.subcategory} &nbsp;|&nbsp;
        Level: {st.session_state.exp_level} &nbsp;|&nbsp;
        Date: {datetime.now().strftime('%d %b %Y')}
    </div>
    """, unsafe_allow_html=True)

    avg_score = render_report_cards(scores)
    st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)
    render_verdict(avg_score)
    st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)

    # ── Score Chart ──
    st.markdown("### Score per Question")
    colors = [
        "#68d391" if s >= 8 else "#f6e05e" if s >= 5 else "#fc8181"
        for s in scores
    ]

    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=[f"Q{i+1}" for i in range(len(scores))],
        y=scores,
        marker=dict(
            color=colors,
            line=dict(color="rgba(255,255,255,0.1)", width=1),
            opacity=0.9
        ),
        text=[f"{s}/10" for s in scores],
        textposition="outside",
        textfont=dict(color="#e2e8f0", size=12),
        hovertemplate="<b>%{x}</b><br>Score: %{y}/10<extra></extra>"
    ))
    fig.add_hline(
        y=avg_score,
        line_dash="dot",
        line_color="rgba(99,179,237,0.7)",
        line_width=2,
        annotation_text=f"  Avg: {avg_score}",
        annotation_position="right",
        annotation_font=dict(color="#63b3ed", size=12)
    )
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(255,255,255,0.02)",
        yaxis=dict(
            range=[0, 12],
            gridcolor="rgba(255,255,255,0.05)",
            color="#718096",
            tickvals=[0, 2, 4, 6, 8, 10]
        ),
        xaxis=dict(gridcolor="rgba(0,0,0,0)", color="#718096"),
        height=320,
        margin=dict(l=10, r=90, t=20, b=10),
        font=dict(family="Inter", color="#718096"),
        showlegend=False,
        hoverlabel=dict(
            bgcolor="#0a1220",
            bordercolor="#63b3ed",
            font=dict(color="#e2e8f0", family="Inter")
        ),
        bargap=0.35
    )
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)

    col_a, col_b, col_c = st.columns(3)
    with col_a:
        if st.button("← Back", use_container_width=True, key="btn_back_to_roles"):
            for k in list(st.session_state.keys()):
                del st.session_state[k]
            st.rerun()
    with col_b:
        if st.button("New Interview", type="primary", use_container_width=True, key="btn_new_interview"):
            for k in list(st.session_state.keys()):
                del st.session_state[k]
            st.rerun()
    with col_c:
        if st.button("Dashboard", use_container_width=True, key="btn_goto_dashboard"):
            st.session_state.page = "dashboard"
            st.rerun()
# ════════════════════════════════════════
# DASHBOARD SCREEN
# ════════════════════════════════════════
elif st.session_state.page == "dashboard":

    st.markdown("## My Progress Dashboard")
    st.markdown(
        "<div style='color:#4a5568; font-size:0.9rem; margin-bottom:1.5rem'>"
        "All your interview sessions in one place</div>",
        unsafe_allow_html=True
    )

    sessions = get_all_sessions()

    if not sessions:
        st.markdown("""
        <div class="info-box" style="text-align:center; padding:2.5rem">
            <strong>No interview sessions yet.</strong><br><br>
            Go to Home and start your first interview!
        </div>
        """, unsafe_allow_html=True)

    else:
        # ── Overall Stats ──
        total_sessions = len(sessions)
        all_scores = [s["avg_score"] for s in sessions]
        overall_avg = round(sum(all_scores) / len(all_scores), 1)
        best_score = max(all_scores)
        roles_practiced = len(set(s["job_role"] for s in sessions))

        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.markdown(f"""
            <div class="report-card">
                <div class="report-number">{total_sessions}</div>
                <div class="report-label">Total Sessions</div>
            </div>
            """, unsafe_allow_html=True)
        with col2:
            st.markdown(f"""
            <div class="report-card">
                <div class="report-number">{overall_avg}</div>
                <div class="report-label">Overall Avg Score</div>
            </div>
            """, unsafe_allow_html=True)
        with col3:
            st.markdown(f"""
            <div class="report-card">
                <div class="report-number" style="color:#68d391">{best_score}</div>
                <div class="report-label">Best Score</div>
            </div>
            """, unsafe_allow_html=True)
        with col4:
            st.markdown(f"""
            <div class="report-card">
                <div class="report-number" style="color:#b794f4">{roles_practiced}</div>
                <div class="report-label">Roles Practiced</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<div style='height:1.5rem'></div>", unsafe_allow_html=True)

        # ── Progress Over Time ──
        st.markdown("### Score Progress Over Time")
        labels = [f"S{i+1}" for i in range(len(sessions))]
        s_scores = [s["avg_score"] for s in sessions]
        s_roles = [s["job_role"] for s in sessions]
        s_topics = [s["subcategory"] for s in sessions]

        dot_colors = [
            "#68d391" if s >= 8 else "#63b3ed" if s >= 6
            else "#f6e05e" if s >= 4 else "#fc8181"
            for s in s_scores
        ]

        fig_line = go.Figure()
        fig_line.add_trace(go.Scatter(
            x=labels, y=s_scores,
            fill="tozeroy",
            fillcolor="rgba(99,179,237,0.06)",
            line=dict(color="rgba(0,0,0,0)"),
            showlegend=False,
            hoverinfo="skip"
        ))
        fig_line.add_trace(go.Scatter(
            x=labels, y=s_scores,
            mode="lines+markers+text",
            text=s_scores,
            textposition="top center",
            textfont=dict(color="#63b3ed", size=11),
            line=dict(color="#63b3ed", width=2.5, shape="spline"),
            marker=dict(
                size=12,
                color=dot_colors,
                line=dict(color="#050b18", width=3)
            ),
            customdata=list(zip(s_roles, s_topics)),
            hovertemplate=(
                "<b>%{x}</b><br>Score: <b>%{y}/10</b><br>"
                "Role: %{customdata[0]}<br>"
                "Topic: %{customdata[1]}<extra></extra>"
            ),
            showlegend=False
        ))
        fig_line.add_hline(
            y=8,
            line_dash="dot",
            line_color="rgba(72,187,120,0.25)",
            line_width=1.5,
            annotation_text="  Target: 8",
            annotation_position="right",
            annotation_font=dict(color="rgba(72,187,120,0.5)", size=11)
        )
        fig_line.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(255,255,255,0.02)",
            yaxis=dict(
                range=[0, 11.5],
                gridcolor="rgba(255,255,255,0.05)",
                color="#718096",
                tickvals=[0, 2, 4, 6, 8, 10]
            ),
            xaxis=dict(gridcolor="rgba(0,0,0,0)", color="#718096"),
            height=300,
            margin=dict(l=10, r=100, t=20, b=10),
            font=dict(family="Inter", color="#718096"),
            showlegend=False,
            hoverlabel=dict(
                bgcolor="#0a1220",
                bordercolor="#63b3ed",
                font=dict(color="#e2e8f0", family="Inter")
            )
        )
        st.plotly_chart(fig_line, use_container_width=True)

        # ── Score by Role ──
        st.markdown("### Performance by Role")
        role_data = {}
        for s in sessions:
            r = s["job_role"]
            if r not in role_data:
                role_data[r] = []
            role_data[r].append(s["avg_score"])

        r_names = list(role_data.keys())
        r_avgs = [round(sum(v) / len(v), 1) for v in role_data.values()]
        r_counts = [len(v) for v in role_data.values()]
        r_colors = [
            "#68d391" if s >= 8 else "#63b3ed" if s >= 6
            else "#f6e05e" if s >= 4 else "#fc8181"
            for s in r_avgs
        ]

        fig_role = go.Figure()
        fig_role.add_trace(go.Bar(
            x=r_avgs, y=r_names,
            orientation="h",
            marker=dict(
                color=r_colors,
                line=dict(color="rgba(255,255,255,0.08)", width=1),
                opacity=0.88
            ),
            text=[f"{a}/10  ({c} sess.)" for a, c in zip(r_avgs, r_counts)],
            textposition="outside",
            textfont=dict(color="#a0aec0", size=11),
            hovertemplate="<b>%{y}</b><br>Avg: <b>%{x}/10</b><extra></extra>"
        ))
        fig_role.add_vline(
            x=8,
            line_dash="dot",
            line_color="rgba(72,187,120,0.3)",
            line_width=1.5,
            annotation_text="Target",
            annotation_position="top",
            annotation_font=dict(color="rgba(72,187,120,0.55)", size=10)
        )
        fig_role.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(255,255,255,0.02)",
            xaxis=dict(
                range=[0, 12.5],
                gridcolor="rgba(255,255,255,0.05)",
                color="#718096",
                tickvals=[0, 2, 4, 6, 8, 10]
            ),
            yaxis=dict(gridcolor="rgba(0,0,0,0)", color="#718096"),
            height=max(280, len(r_names) * 52),
            margin=dict(l=10, r=160, t=20, b=10),
            font=dict(family="Inter", color="#718096"),
            showlegend=False,
            hoverlabel=dict(
                bgcolor="#0a1220",
                bordercolor="#63b3ed",
                font=dict(color="#e2e8f0", family="Inter")
            ),
            bargap=0.3
        )
        st.plotly_chart(fig_role, use_container_width=True)

        # ── Session History ──
        st.markdown("### Recent Sessions")
        st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)

        for i, session in enumerate(sessions[-10:]):
            score_color = (
                "#68d391" if session["avg_score"] >= 8
                else "#f6e05e" if session["avg_score"] >= 5
                else "#fc8181"
            )
            date_str = (
                session["created_at"].strftime("%d %b %Y %I:%M %p")
                if session.get("created_at") else "—"
            )
            label = (
                f"{session['job_role']}  |  "
                f"{session['subcategory']}  |  "
                f"Score: {session['avg_score']}/10  |  "
                f"{date_str}"
            )

            with st.expander(label):
                c1, c2, c3 = st.columns(3)
                c1.markdown(f"**Role:** {session['job_role']}")
                c2.markdown(f"**Topic:** {session['subcategory']}")
                c3.markdown(
                    f"**Avg Score:** <span style='color:{score_color}'>"
                    f"{session['avg_score']} / 10</span>",
                    unsafe_allow_html=True
                )

                questions = get_session_questions(session["session_id"])
                if questions:
                    st.markdown("---")
                    for j, q in enumerate(questions):
                        qc = (
                            "#68d391" if q["score"] >= 8
                            else "#f6e05e" if q["score"] >= 5
                            else "#fc8181"
                        )
                        st.markdown(f"""
                        <div style='background:rgba(255,255,255,0.03);
                                    border:1px solid rgba(255,255,255,0.08);
                                    border-left:3px solid {qc};
                                    border-radius:10px;
                                    padding:1rem 1.2rem;
                                    margin-bottom:0.8rem'>
                            <div style='font-size:0.7rem;color:#4a5568;
                                        margin-bottom:0.4rem;
                                        text-transform:uppercase;
                                        letter-spacing:0.1em'>
                                Question {j+1}
                            </div>
                            <div style='color:#e2e8f0;margin-bottom:0.8rem;
                                        font-weight:600;font-size:1rem'>
                                {q["question"]}
                            </div>
                            <div style='color:#a0aec0;font-size:0.88rem;
                                        margin-bottom:0.6rem;
                                        background:rgba(255,255,255,0.03);
                                        padding:0.6rem 0.8rem;
                                        border-radius:6px'>
                                <strong style="color:#7fa8e8">Your Answer:</strong><br>
                                {q["user_answer"]}
                            </div>
                            <div style='color:{qc};font-size:0.88rem;
                                        margin-bottom:0.6rem;font-weight:600'>
                                Score: {q["score"]} / 10
                            </div>
                            <div style='color:#d6bcfa;font-size:0.85rem;
                                        margin-bottom:0.6rem;
                                        background:rgba(159,122,234,0.07);
                                        padding:0.6rem 0.8rem;
                                        border-radius:6px'>
                                <strong>Feedback:</strong><br>
                                {q["feedback"]}
                            </div>
                            <div style='color:#9ae6b4;font-size:0.85rem;
                                        background:rgba(72,187,120,0.07);
                                        padding:0.6rem 0.8rem;
                                        border-radius:6px'>
                                <strong>Model Answer:</strong><br>
                                {q["model_answer"]}
                            </div>
                        </div>
                        """, unsafe_allow_html=True)
                else:
                    st.markdown(
                        "<div style='color:#4a5568;font-size:0.88rem'>"
                        "No details found for this session.</div>",
                        unsafe_allow_html=True
                    )

    st.markdown("<div style='height:1.5rem'></div>", unsafe_allow_html=True)
    col_home_dash, col_spacer = st.columns([1, 4])
    with col_home_dash:
        if st.button("← Home", type="primary", use_container_width=True, key="btn_home_dashboard"):
            st.session_state.page = "home"
            st.rerun()