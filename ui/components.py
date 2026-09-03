import streamlit as st

def render_header():
    st.markdown("""
    <div class="hero-header">
        <div style="display:flex; align-items:center; justify-content:center; gap:1.2rem; margin-bottom:0.5rem">
            <svg width="58" height="58" viewBox="0 0 58 58" fill="none" xmlns="http://www.w3.org/2000/svg">
                <defs>
                    <linearGradient id="ring_grad" x1="0" y1="0" x2="58" y2="58">
                        <stop offset="0%" stop-color="#63b3ed"/>
                        <stop offset="100%" stop-color="#9f7aea"/>
                    </linearGradient>
                    <linearGradient id="bg_grad" x1="0" y1="0" x2="58" y2="58">
                        <stop offset="0%" stop-color="#0a1a45"/>
                        <stop offset="100%" stop-color="#061030"/>
                    </linearGradient>
                    <linearGradient id="center_grad" x1="0" y1="0" x2="58" y2="58">
                        <stop offset="0%" stop-color="#3182ce"/>
                        <stop offset="100%" stop-color="#6b46c1"/>
                    </linearGradient>
                </defs>
                <!-- Outer glow ring -->
                <circle cx="29" cy="29" r="27" stroke="url(#ring_grad)" stroke-width="1.5" fill="none" opacity="0.8"/>
                <!-- Inner background -->
                <circle cx="29" cy="29" r="24" fill="url(#bg_grad)" opacity="0.95"/>
                <!-- Horizontal circuit lines -->
                <line x1="29" y1="8"  x2="29" y2="16" stroke="#63b3ed" stroke-width="1.5" stroke-linecap="round"/>
                <line x1="29" y1="42" x2="29" y2="50" stroke="#63b3ed" stroke-width="1.5" stroke-linecap="round"/>
                <line x1="8"  y1="29" x2="16" y2="29" stroke="#63b3ed" stroke-width="1.5" stroke-linecap="round"/>
                <line x1="42" y1="29" x2="50" y2="29" stroke="#63b3ed" stroke-width="1.5" stroke-linecap="round"/>
                <!-- Diagonal circuit lines -->
                <line x1="14" y1="14" x2="20" y2="20" stroke="#9f7aea" stroke-width="1.2" stroke-linecap="round"/>
                <line x1="44" y1="14" x2="38" y2="20" stroke="#9f7aea" stroke-width="1.2" stroke-linecap="round"/>
                <line x1="14" y1="44" x2="20" y2="38" stroke="#9f7aea" stroke-width="1.2" stroke-linecap="round"/>
                <line x1="44" y1="44" x2="38" y2="38" stroke="#9f7aea" stroke-width="1.2" stroke-linecap="round"/>
                <!-- Inner circuit connectors -->
                <line x1="22" y1="29" x2="29" y2="22" stroke="#63b3ed" stroke-width="1" stroke-linecap="round" opacity="0.6"/>
                <line x1="36" y1="29" x2="29" y2="22" stroke="#63b3ed" stroke-width="1" stroke-linecap="round" opacity="0.6"/>
                <line x1="22" y1="29" x2="29" y2="36" stroke="#9f7aea" stroke-width="1" stroke-linecap="round" opacity="0.6"/>
                <line x1="36" y1="29" x2="29" y2="36" stroke="#9f7aea" stroke-width="1" stroke-linecap="round" opacity="0.6"/>
                <!-- Center AI circle -->
                <circle cx="29" cy="29" r="9" fill="url(#center_grad)" opacity="0.95"/>
                <text x="29" y="33" text-anchor="middle" fill="white" font-size="9" font-weight="700" font-family="Inter,sans-serif">AI</text>
                <!-- Main dot nodes -->
                <circle cx="29" cy="8"  r="2.5" fill="#63b3ed"/>
                <circle cx="29" cy="50" r="2.5" fill="#63b3ed"/>
                <circle cx="8"  cy="29" r="2.5" fill="#63b3ed"/>
                <circle cx="50" cy="29" r="2.5" fill="#63b3ed"/>
                <!-- Diagonal dot nodes -->
                <circle cx="14" cy="14" r="2" fill="#9f7aea"/>
                <circle cx="44" cy="14" r="2" fill="#9f7aea"/>
                <circle cx="14" cy="44" r="2" fill="#9f7aea"/>
                <circle cx="44" cy="44" r="2" fill="#9f7aea"/>
                <!-- Inner nodes -->
                <circle cx="22" cy="29" r="1.5" fill="#63b3ed" opacity="0.8"/>
                <circle cx="36" cy="29" r="1.5" fill="#63b3ed" opacity="0.8"/>
                <circle cx="29" cy="22" r="1.5" fill="#9f7aea" opacity="0.8"/>
                <circle cx="29" cy="36" r="1.5" fill="#9f7aea" opacity="0.8"/>
            </svg>
            <<div class="hero-title">PrepIQ</div>
        </div>
        <div class="hero-subtitle">AI Interview Coach &nbsp;•&nbsp; Practice • Learn • Get Hired</div>
    </div>
    """, unsafe_allow_html=True)

def render_question_card(question, question_number):
    st.markdown(f"""
    <div style='display:flex; align-items:center; gap:0.75rem; margin-bottom:0.75rem'>
        <span style='font-size:1.1rem; font-weight:700; color:#e2e8f0'>Question {question_number}</span>
        <span class='badge badge-technical'>#{question_number}</span>
    </div>
    <div class="question-card">{question}</div>
    """, unsafe_allow_html=True)


def render_score_card(score):
    if score >= 8:
        st.markdown(f'<div class="score-excellent">✅ Score: {score} / 10 — Excellent answer!</div>', unsafe_allow_html=True)
    elif score >= 5:
        st.markdown(f'<div class="score-good">👍 Score: {score} / 10 — Good effort!</div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="score-poor">📚 Score: {score} / 10 — Needs improvement</div>', unsafe_allow_html=True)


def render_feedback_cards(feedback, model_answer):
    col_l, col_r = st.columns(2)
    with col_l:
        st.markdown("**📝 Feedback**")
        st.markdown(f'<div class="feedback-card">{feedback}</div>', unsafe_allow_html=True)
    with col_r:
        st.markdown("**💡 Model Answer**")
        st.markdown(f'<div class="model-card">{model_answer}</div>', unsafe_allow_html=True)


def render_report_cards(scores):
    avg_score = round(sum(scores) / len(scores), 1)
    high = sum(1 for s in scores if s >= 8)
    low = sum(1 for s in scores if s < 5)

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(f"""
        <div class="report-card">
            <div class="report-number">{len(scores)}</div>
            <div class="report-label">Questions</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div class="report-card">
            <div class="report-number">{avg_score}</div>
            <div class="report-label">Avg Score</div>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown(f"""
        <div class="report-card">
            <div class="report-number" style="color:#68d391">{high}</div>
            <div class="report-label">Excellent</div>
        </div>
        """, unsafe_allow_html=True)
    with col4:
        st.markdown(f"""
        <div class="report-card">
            <div class="report-number" style="color:#fc8181">{low}</div>
            <div class="report-label">Needs Work</div>
        </div>
        """, unsafe_allow_html=True)
    return avg_score


def render_verdict(avg_score):
    if avg_score >= 8:
        st.markdown('<div class="score-excellent" style="text-align:center; font-size:1.2rem">🌟 Outstanding! You are interview-ready.</div>', unsafe_allow_html=True)
    elif avg_score >= 6:
        st.markdown('<div class="score-good" style="text-align:center; font-size:1.2rem">👍 Good performance! A little more practice and you will be ready.</div>', unsafe_allow_html=True)
    elif avg_score >= 4:
        st.markdown('<div class="score-poor" style="text-align:center; font-size:1.2rem">📚 Average. Focus on weak areas and practice more.</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="score-poor" style="text-align:center; font-size:1.2rem">💪 Keep practicing! Review the model answers carefully.</div>', unsafe_allow_html=True)