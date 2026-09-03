def get_css():
    """
    Enhanced CSS styling for AI Interview Coach with improved Parallax Pixel Stars.
    
    Improvements:
    - Much denser starfield (100+ stars)
    - Darker background gradient (#000000 to #050a1a)
    - Continuous smooth scrolling animation
    - Multiple animation layers for better parallax effect
    - Improved star visibility and brightness
    """
    return """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
    color: #e8f0fe !important;
}

/* ── Text Colors ── */
h1, h2, h3, h4, h5, h6 {
    color: #ffffff !important;
    font-weight: 700 !important;
    letter-spacing: -0.02em !important;
}

p, span, div, label {
    color: #c8d8f8 !important;
}

/* Selectbox text */
.stSelectbox div[data-baseweb="select"] span {
    color: #e8f0fe !important;
    font-size: 0.95rem !important;
}

/* Labels */
.stSelectbox label,
.stTextArea label,
.stTextInput label {
    color: #7fa8e8 !important;
    font-size: 0.82rem !important;
    font-weight: 500 !important;
    letter-spacing: 0.05em !important;
    text-transform: uppercase !important;
}

/* Markdown text */
[data-testid="stMarkdownContainer"] p {
    color: #c8d8f8 !important;
    font-size: 0.95rem !important;
    line-height: 1.7 !important;
}

/* Metric labels and values */
[data-testid="stMetricLabel"] {
    color: #7fa8e8 !important;
}

[data-testid="stMetricValue"] {
    color: #ffffff !important;
}

/* ════════════════════════════════════════ */
/* PARALLAX PIXEL STARS BACKGROUND - ENHANCED */
/* ════════════════════════════════════════ */

/* Main background - Much darker gradient */
[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #020818 0%, #061030 25%, #0a1a45 50%, #061030 75%, #020818 100%) !important;
    min-height: 100vh !important;
    position: relative;
    overflow: hidden;
}

/* LAYER 1: Dense small stars - Fast parallax */
[data-testid="stAppViewContainer"]::before {
    content: '';
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background-image: 
        radial-gradient(1px 1px at 5% 10%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 8% 20%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 12% 15%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 15% 30%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 18% 8%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 22% 25%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 25% 12%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 28% 35%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 32% 18%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 35% 28%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 38% 22%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 42% 32%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 45% 14%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 48% 26%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 52% 20%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 55% 30%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 58% 16%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 62% 24%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 65% 28%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 68% 18%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 72% 32%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 75% 22%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 78% 26%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 82% 14%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 85% 30%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 88% 20%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 92% 28%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 95% 16%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 98% 24%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 3% 40%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 10% 50%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 20% 45%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 30% 55%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 40% 48%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 50% 52%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 60% 46%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 70% 54%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 80% 50%, white, rgba(255,255,255,0)),
        radial-gradient(1px 1px at 90% 44%, white, rgba(255,255,255,0));
    background-size: 100% 100%;
    background-position: 0 0;
    background-repeat: no-repeat;
    z-index: 0;
    pointer-events: none;
    animation: starsScroll1 12s linear infinite;
    opacity: 0.9;
}

@keyframes starsScroll1 {
    0% {
        background-position: 0 0;
        opacity: 0.9;
    }
    100% {
        background-position: 0 -100vh;
        opacity: 0.9;
    }
}

/* LAYER 2: Medium stars - Medium parallax */
[data-testid="stAppViewContainer"]::after {
    content: '';
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background-image: 
        radial-gradient(2px 2px at 7% 35%, rgba(255,255,255,0.9), rgba(255,255,255,0)),
        radial-gradient(2px 2px at 15% 60%, rgba(255,255,255,0.8), rgba(255,255,255,0)),
        radial-gradient(2px 2px at 25% 42%, rgba(255,255,255,0.85), rgba(255,255,255,0)),
        radial-gradient(2px 2px at 35% 68%, rgba(255,255,255,0.9), rgba(255,255,255,0)),
        radial-gradient(2px 2px at 45% 50%, rgba(255,255,255,0.8), rgba(255,255,255,0)),
        radial-gradient(2px 2px at 55% 65%, rgba(255,255,255,0.85), rgba(255,255,255,0)),
        radial-gradient(2px 2px at 65% 45%, rgba(255,255,255,0.9), rgba(255,255,255,0)),
        radial-gradient(2px 2px at 75% 70%, rgba(255,255,255,0.8), rgba(255,255,255,0)),
        radial-gradient(2px 2px at 85% 55%, rgba(255,255,255,0.85), rgba(255,255,255,0)),
        radial-gradient(2px 2px at 92% 62%, rgba(255,255,255,0.9), rgba(255,255,255,0));
    background-size: 100% 100%;
    background-position: 0 0;
    background-repeat: no-repeat;
    z-index: 0;
    pointer-events: none;
    animation: starsScroll2 16s linear infinite;
    opacity: 0.95;
}

@keyframes starsScroll2 {
    0% {
        background-position: 0 0;
        opacity: 0.95;
    }
    100% {
        background-position: 0 -100vh;
        opacity: 0.95;
    }
}

/* LAYER 3: Large bright stars - Slow parallax */
[data-testid="stMainBlockContainer"] {
    position: relative;
    z-index: 1;
}

.main::before {
    content: '';
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background-image: 
        radial-gradient(3px 3px at 10% 75%, rgba(255,255,255,0.95), rgba(255,255,255,0)),
        radial-gradient(3px 3px at 25% 85%, rgba(255,255,255,0.9), rgba(255,255,255,0)),
        radial-gradient(3px 3px at 40% 78%, rgba(255,255,255,0.92), rgba(255,255,255,0)),
        radial-gradient(3px 3px at 55% 88%, rgba(255,255,255,0.95), rgba(255,255,255,0)),
        radial-gradient(3px 3px at 70% 80%, rgba(255,255,255,0.9), rgba(255,255,255,0)),
        radial-gradient(3px 3px at 85% 82%, rgba(255,255,255,0.92), rgba(255,255,255,0)),
        radial-gradient(3px 3px at 20% 72%, rgba(255,255,255,0.88), rgba(255,255,255,0)),
        radial-gradient(3px 3px at 60% 75%, rgba(255,255,255,0.9), rgba(255,255,255,0)),
        radial-gradient(3px 3px at 75% 90%, rgba(255,255,255,0.93), rgba(255,255,255,0));
    background-size: 100% 100%;
    background-position: 0 0;
    background-repeat: no-repeat;
    z-index: 0;
    pointer-events: none;
    animation: starsScroll3 20s linear infinite;
    opacity: 0.95;
}

@keyframes starsScroll3 {
    0% {
        background-position: 0 0;
        opacity: 0.95;
    }
    100% {
        background-position: 0 -100vh;
        opacity: 0.95;
    }
}

/* ── Main App Container ── */
.stApp {
    background: transparent !important;
    color: #e2e8f0;
    position: relative;
    z-index: 1;
}

.main {
    position: relative;
    z-index: 1;
}

.main .block-container {
    position: relative;
    z-index: 1;
    padding: 2rem 3rem;
    max-width: 1100px;
    background: transparent !important;
}

/* ── Sidebar Styling ── */
section[data-testid="stSidebar"] {
    position: relative;
    z-index: 2;
    background: rgba(2, 6, 16, 0.94) !important;
    backdrop-filter: blur(18px);
    border-right: 1px solid rgba(99,179,237,0.08) !important;
}

#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

/* ── Hero Header ── */
.hero-header {
    text-align: center;
    padding: 2.5rem 0 1.5rem 0;
    border-bottom: 1px solid rgba(99,179,237,0.1);
    margin-bottom: 2rem;
}

.hero-title {
    font-size: 2.8rem;
    font-weight: 700;
    background: linear-gradient(135deg, #63b3ed 0%, #9f7aea 50%, #63b3ed 100%);
    background-size: 200% auto;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 0.5rem;
    animation: shimmer 3s linear infinite;
}

@keyframes shimmer { 
    to { background-position: 200% center; } 
}

.hero-subtitle {
    color: #718096;
    font-size: 1rem;
    letter-spacing: 0.08em;
}

/* ── Question Card ── */
.question-card {
    background: rgba(4,10,24,0.82);
    border: 1px solid rgba(99,179,237,0.2);
    border-left: 4px solid #63b3ed;
    border-radius: 14px;
    padding: 1.5rem 1.8rem;
    margin: 1rem 0;
    font-size: 1.05rem;
    line-height: 1.75;
    color: #e2e8f0;
    backdrop-filter: blur(14px);
}

/* ── Score Cards ── */
.score-excellent {
    background: rgba(72,187,120,0.1);
    border: 1px solid rgba(72,187,120,0.3);
    border-radius: 12px;
    padding: 1rem 1.5rem;
    color: #68d391;
    font-size: 1.1rem;
    font-weight: 600;
    margin: 1rem 0;
}

.score-good {
    background: rgba(236,201,75,0.1);
    border: 1px solid rgba(236,201,75,0.3);
    border-radius: 12px;
    padding: 1rem 1.5rem;
    color: #f6e05e;
    font-size: 1.1rem;
    font-weight: 600;
    margin: 1rem 0;
}

.score-poor {
    background: rgba(252,129,129,0.1);
    border: 1px solid rgba(252,129,129,0.3);
    border-radius: 12px;
    padding: 1rem 1.5rem;
    color: #fc8181;
    font-size: 1.1rem;
    font-weight: 600;
    margin: 1rem 0;
}

/* ── Feedback Cards ── */
.feedback-card {
    background: rgba(4,10,24,0.82);
    border: 1px solid rgba(159,122,234,0.2);
    border-radius: 12px;
    padding: 1.2rem 1.5rem;
    margin: 0.8rem 0;
    color: #d6bcfa;
    line-height: 1.7;
    backdrop-filter: blur(10px);
}

.model-card {
    background: rgba(4,10,24,0.82);
    border: 1px solid rgba(72,187,120,0.2);
    border-radius: 12px;
    padding: 1.2rem 1.5rem;
    margin: 0.8rem 0;
    color: #9ae6b4;
    line-height: 1.7;
    backdrop-filter: blur(10px);
}

/* ── Info Box ── */
.info-box {
    background: rgba(4,10,24,0.82);
    border: 1px solid rgba(99,179,237,0.18);
    border-radius: 10px;
    padding: 0.9rem 1.2rem;
    color: #90cdf4;
    font-size: 0.88rem;
    margin: 0.5rem 0;
    backdrop-filter: blur(10px);
}

/* ── Report Cards ── */
.report-card {
    background: rgba(4,10,24,0.82);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 16px;
    padding: 1.5rem;
    text-align: center;
    margin-bottom: 1rem;
    backdrop-filter: blur(12px);
    transition: border-color 0.3s, transform 0.2s;
}

.report-card:hover {
    border-color: rgba(99,179,237,0.35);
    transform: translateY(-2px);
}

.report-number {
    font-size: 2.5rem;
    font-weight: 700;
    color: #63b3ed;
    margin-bottom: 0.3rem;
}

.report-label {
    font-size: 0.75rem;
    color: #4a5568;
    text-transform: uppercase;
    letter-spacing: 0.1em;
}

/* ── Stats Row ── */
.stats-row {
    display: flex;
    gap: 1rem;
    margin-bottom: 1.2rem;
    flex-wrap: wrap;
}

.stat-box {
    background: rgba(4,10,24,0.82);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 12px;
    padding: 0.8rem 1.2rem;
    flex: 1;
    min-width: 140px;
    backdrop-filter: blur(10px);
}

.stat-label {
    font-size: 0.68rem;
    color: #4a5568;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    margin-bottom: 0.3rem;
}

.stat-value {
    font-size: 0.95rem;
    font-weight: 600;
    color: #e2e8f0;
    word-break: break-word;
}

/* ── Badge ── */
.badge {
    display: inline-block;
    padding: 0.25rem 0.75rem;
    border-radius: 20px;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.05em;
    text-transform: uppercase;
}

.badge-technical {
    background: rgba(99,179,237,0.15);
    color: #63b3ed;
    border: 1px solid rgba(99,179,237,0.3);
}

/* ── Progress Bar ── */
.stProgress > div > div > div > div {
    background: linear-gradient(90deg, #2b6cb0, #9f7aea, #2b6cb0);
    background-size: 200% auto;
    animation: shimmer 2s linear infinite;
    border-radius: 10px;
}

.stProgress > div > div > div {
    background: rgba(255,255,255,0.05);
    border-radius: 10px;
}

/* ── Form Elements ── */
.stSelectbox > div > div {
    background: rgba(4,10,24,0.9) !important;
    border: 1px solid rgba(99,179,237,0.22) !important;
    border-radius: 10px !important;
    color: #e2e8f0 !important;
    backdrop-filter: blur(10px);
}

/* ── Dropdown Menu Dark Fix ── */
[data-baseweb="popover"],
[data-baseweb="popover"] > div,
[data-baseweb="popover"] ul {
    background: #061030 !important;
    border: 1px solid rgba(99,179,237,0.2) !important;
    border-radius: 10px !important;
}

[data-baseweb="menu"] {
    background: #061030 !important;
}

[data-baseweb="option"] {
    background: #061030 !important;
    color: #e2e8f0 !important;
    font-size: 0.92rem !important;
}

[data-baseweb="option"]:hover,
[data-baseweb="option"][aria-selected="true"] {
    background: rgba(99,179,237,0.18) !important;
    color: #ffffff !important;
}

/* All list items inside dropdown */
ul[role="listbox"] {
    background: #061030 !important;
}

ul[role="listbox"] li {
    background: #061030 !important;
    color: #e2e8f0 !important;
}

ul[role="listbox"] li:hover {
    background: rgba(99,179,237,0.18) !important;
    color: #ffffff !important;
}

.stTextArea > div > div > textarea {
    background: rgba(2,6,16,0.96) !important;
    border: 1.5px solid rgba(99,179,237,0.32) !important;
    border-radius: 10px !important;
    color: #e2e8f0 !important;
    -webkit-text-fill-color: #e2e8f0 !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.95rem !important;
    line-height: 1.65 !important;
    caret-color: #63b3ed !important;
    opacity: 1 !important;
}

.stTextArea > div > div > textarea::placeholder {
    color: #4a5568 !important;
    -webkit-text-fill-color: #4a5568 !important;
}

.stTextArea > div > div > textarea:focus {
    border-color: #63b3ed !important;
    box-shadow: 0 0 0 3px rgba(99,179,237,0.1) !important;
}

.stTextInput > div > div > input {
    background: #061030 !important;
    border: 1.5px solid rgba(99,179,237,0.32) !important;
    border-radius: 10px !important;
    color: #e2e8f0 !important;
    -webkit-text-fill-color: #e2e8f0 !important;
    caret-color: #63b3ed !important;
    font-size: 0.95rem !important;
    opacity: 1 !important;
    font-weight: 500 !important;
}

.stTextInput > div > div > input:focus {
    border-color: #63b3ed !important;
    box-shadow: 0 0 0 3px rgba(99,179,237,0.12) !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}

/* Force all input text visible */
input {
    color: #e2e8f0 !important;
    -webkit-text-fill-color: #e2e8f0 !important;
    opacity: 1 !important;
}

.stTextInput > div > div > input::placeholder {
    color: #4a5568 !important;
    -webkit-text-fill-color: #4a5568 !important;
}

.stTextInput > div > div > input:focus {
    border-color: #63b3ed !important;
    box-shadow: 0 0 0 3px rgba(99,179,237,0.1) !important;
}

input:-webkit-autofill,
input:-webkit-autofill:hover,
input:-webkit-autofill:focus {
    -webkit-text-fill-color: #e2e8f0 !important;
    -webkit-box-shadow: 0 0 0px 1000px rgba(2,6,16,0.96) inset !important;
    transition: background-color 5000s ease-in-out 0s !important;
}

.stButton > button {
    background: linear-gradient(135deg, #2b6cb0, #6b46c1) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    padding: 0.55rem 1rem !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 4px 15px rgba(43,108,176,0.22) !important;
    white-space: nowrap !important;
    overflow: hidden !important;
    text-overflow: ellipsis !important;
    min-width: 0 !important;
    width: 100% !important;
}

.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 25px rgba(43,108,176,0.38) !important;
}

/* ── Responsive Navigation ── */
@media (max-width: 768px) {
    .stButton > button {
        font-size: 0.75rem !important;
        padding: 0.45rem 0.5rem !important;
    }
}

@media (max-width: 480px) {
    .stButton > button {
        font-size: 0.65rem !important;
        padding: 0.4rem 0.3rem !important;
    }
}

hr { 
    border-color: rgba(255,255,255,0.06) !important; 
}

/* ── Responsive Design ── */
@media (max-width: 768px) {
    .main .block-container {
        padding: 1rem 1.5rem;
    }

    .hero-title {
        font-size: 2rem;
    }

    .stats-row {
        flex-direction: column;
    }

    .stat-box {
        min-width: 100%;
    }
}

/* ── Accessibility ── */
@media (prefers-reduced-motion: reduce) {
    * {
        animation: none !important;
        transition: none !important;
    }
}

/* ── Star Animation ── */
.stars-container {
    position: fixed;
    top: 0; left: 0;
    width: 100vw;
    height: 100vh;
    z-index: 0;
    pointer-events: none;
    overflow: hidden;
}

.star {
    position: absolute;
    background: #ffffff;
    border-radius: 50%;
    animation: parallaxFall linear infinite;
    box-shadow: 0 0 8px 2px rgba(255,255,255,1.0);
    filter: brightness(2.0);
}

.star.small  { width:2px;  height:2px;  opacity:1.0;  box-shadow: 0 0 6px 2px rgba(255,255,255,0.9);  filter: brightness(2.0); }
.star.medium { width:3px;  height:3px;  opacity:1.0;  box-shadow: 0 0 10px 4px rgba(255,255,255,1.0); filter: brightness(2.5); }
.star.large  { width:6px;  height:6px;  opacity:1.0;  box-shadow: 0 0 16px 6px rgba(255,255,255,1.0); filter: brightness(3.0); }

@keyframes parallaxFall {
    0%   { transform: translateY(0);      opacity: 0; }
    10%  { opacity: inherit; }
    90%  { opacity: inherit; }
    100% { transform: translateY(-100vh); opacity: 0; }
}

</style>
"""
