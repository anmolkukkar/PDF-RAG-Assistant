import time
import streamlit as st
from rag import ask_rag, add_pdf_to_db, get_chunk_count

# ──────────────────────────────────────────────────────────────────────────────
# PAGE CONFIG
# ──────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="RAG GPT",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ──────────────────────────────────────────────────────────────────────────────
# GLOBAL CSS  —  Aurora × Glassmorphism theme
# ──────────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
/* ── Base ── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* ── Hide Streamlit's default top bar (Deploy button etc.) ── */
header[data-testid="stHeader"] { display: none !important; }
#MainMenu { visibility: hidden !important; }
.stAppDeployButton { display: none !important; }
[data-testid="stToolbar"] { display: none !important; }

.stApp {
    background: #05050F;
    background-image:
        radial-gradient(ellipse 80% 50% at 20% -10%, rgba(124,58,237,0.18) 0%, transparent 60%),
        radial-gradient(ellipse 60% 40% at 80% 110%, rgba(6,182,212,0.14) 0%, transparent 60%),
        radial-gradient(ellipse 40% 30% at 50% 50%, rgba(16,185,129,0.04) 0%, transparent 70%);
    min-height: 100vh;
}

.block-container {
    padding: 0.6rem 1.8rem 1rem 1.8rem !important;
    max-width: 1200px;
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 4px; height: 4px; }
::-webkit-scrollbar-track { background: #0a0a18; }
::-webkit-scrollbar-thumb { background: #7C3AED55; border-radius: 99px; }
::-webkit-scrollbar-thumb:hover { background: #7C3AED; }

/* ── Animated orb behind header ── */
@keyframes orb-drift {
    0%   { transform: translate(0px, 0px) scale(1); }
    33%  { transform: translate(18px, -12px) scale(1.05); }
    66%  { transform: translate(-10px, 8px) scale(0.97); }
    100% { transform: translate(0px, 0px) scale(1); }
}
.orb {
    position: absolute;
    border-radius: 50%;
    filter: blur(72px);
    pointer-events: none;
    animation: orb-drift 12s ease-in-out infinite;
    z-index: 0;
}
.hero-wrap {
    position: relative;
    text-align: center;
    padding: 1.1rem 0 0.5rem 0;
    overflow: visible;
}
.orb-violet { width:320px; height:220px; background:rgba(124,58,237,0.22); top:-40px; left:50%; transform:translateX(-50%); }
.orb-cyan   { width:200px; height:140px; background:rgba(6,182,212,0.16);   top:20px;  left:30%; animation-delay:-4s; }
.orb-green  { width:150px; height:100px; background:rgba(16,185,129,0.12);  top:10px;  right:28%; animation-delay:-8s; }

/* ── Gradient text ── */
@keyframes gradient-shift {
    0%   { background-position: 0% 50%; }
    50%  { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}
.hero-title {
    font-size: 1.9rem;
    font-weight: 800;
    letter-spacing: -0.5px;
    line-height: 1.1;
    background: linear-gradient(135deg, #a78bfa, #38bdf8, #34d399, #a78bfa);
    background-size: 300% 300%;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    animation: gradient-shift 6s ease infinite;
    position: relative;
    z-index: 1;
}
.hero-sub {
    color: #6b7280;
    font-size: .78rem;
    font-weight: 400;
    letter-spacing: .3px;
    margin-top: 4px;
    position: relative;
    z-index: 1;
}
.hero-sub span {
    color: #a78bfa;
    font-weight: 500;
}

/* ── Live status pill ── */
@keyframes pulse-ring {
    0%   { transform: scale(0.9); opacity: 1; }
    100% { transform: scale(1.8); opacity: 0; }
}
.live-pill {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: rgba(16,185,129,0.10);
    border: 1px solid rgba(16,185,129,0.30);
    border-radius: 99px;
    padding: 3px 10px;
    font-size: .7rem;
    font-weight: 600;
    color: #34d399;
    position: relative;
    z-index: 1;
    margin-top: 6px;
}
.dot-wrap { position:relative; width:8px; height:8px; }
.dot-core { width:8px; height:8px; background:#34d399; border-radius:50%; position:absolute; }
.dot-ring {
    width:8px; height:8px; background:#34d399; border-radius:50%;
    position:absolute;
    animation: pulse-ring 1.8s ease-out infinite;
}

/* ── Metric cards ── */
@keyframes shimmer {
    0%   { background-position: -400px 0; }
    100% { background-position: 400px 0; }
}
.metric-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 8px;
    margin: 0.5rem 0 0.3rem 0;
}
.metric-card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 10px;
    padding: 8px 12px;
    position: relative;
    overflow: hidden;
    transition: border-color .25s, transform .25s;
}
.metric-card::after {
    content: '';
    position: absolute;
    top: 0; left: -100%; width: 60%; height: 100%;
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.04), transparent);
    animation: shimmer 3s infinite;
}
.metric-card:hover { border-color: rgba(124,58,237,0.4); transform: translateY(-2px); }
.metric-icon { font-size: 1rem; margin-bottom: 2px; }
.metric-value { font-size: 1.1rem; font-weight: 800; color: #f1f5f9; }
.metric-label { font-size: .62rem; color: #6b7280; font-weight: 500; text-transform: uppercase; letter-spacing: .6px; margin-top: 1px; }
.metric-accent { position:absolute; top:0; right:0; width:3px; height:100%; border-radius:0 16px 16px 0; }

/* ── Divider ── */
.aurora-divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, #7C3AED44, #06B6D444, #10B98144, transparent);
    margin: 0.5rem 0;
}

/* ── Chat messages ── */
.stChatMessage {
    background: rgba(255,255,255,0.025) !important;
    border: 1px solid rgba(255,255,255,0.06) !important;
    border-radius: 18px !important;
    backdrop-filter: blur(12px);
    margin-bottom: 10px !important;
}
[data-testid="stChatMessageContent"] p {
    color: #e2e8f0 !important;
    line-height: 1.75;
}

/* ── User message accent ── */
.stChatMessage[data-testid*="user"] {
    border-left: 3px solid #7C3AED !important;
}
/* ── Assistant message accent ── */
.stChatMessage[data-testid*="assistant"] {
    border-left: 3px solid #06B6D4 !important;
}

/* ── Source cards ── */
.source-card {
    position: relative;
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 14px;
    padding: 16px 18px;
    margin-bottom: 12px;
    overflow: hidden;
    transition: border-color .2s;
}
.source-card::before {
    content: '';
    position: absolute;
    inset: 0;
    border-radius: 14px;
    padding: 1px;
    background: linear-gradient(135deg, #7C3AED44, #06B6D444, #10B98144);
    -webkit-mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
    -webkit-mask-composite: xor;
    mask-composite: exclude;
    pointer-events: none;
}
.source-card:hover { border-color: rgba(124,58,237,0.35); }
.source-num {
    display: inline-flex; align-items: center; justify-content: center;
    width: 24px; height: 24px;
    background: linear-gradient(135deg,#7C3AED,#06B6D4);
    border-radius: 50%;
    font-size: .72rem; font-weight: 700; color: #fff;
    margin-bottom: 8px;
}
.source-text {
    font-size: .83rem;
    color: #94a3b8;
    line-height: 1.65;
    font-family: 'Inter', monospace;
}

/* ── Response time badge ── */
.rt-badge {
    display: inline-flex; align-items: center; gap: 5px;
    background: rgba(6,182,212,0.10);
    border: 1px solid rgba(6,182,212,0.25);
    border-radius: 99px;
    padding: 3px 11px;
    font-size: .73rem;
    color: #38bdf8;
    font-weight: 500;
    margin-top: 6px;
}

/* ── Expander ── */
.streamlit-expanderHeader {
    background: rgba(255,255,255,0.03) !important;
    border-radius: 10px !important;
    color: #94a3b8 !important;
    font-size: .82rem !important;
}
.streamlit-expanderContent {
    background: transparent !important;
    border: none !important;
}

/* ── Input box ── */
.stChatInputContainer {
    background: rgba(255,255,255,0.04) !important;
    border: 1px solid rgba(124,58,237,0.30) !important;
    border-radius: 14px !important;
    backdrop-filter: blur(10px);
    transition: border-color .2s;
}
.stChatInputContainer:focus-within {
    border-color: rgba(124,58,237,0.70) !important;
    box-shadow: 0 0 0 3px rgba(124,58,237,0.12) !important;
}
.stChatInputContainer textarea {
    color: #e2e8f0 !important;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: rgba(5,5,20,0.95) !important;
    border-right: 1px solid rgba(255,255,255,0.06) !important;
    backdrop-filter: blur(20px);
}
[data-testid="stSidebar"] .block-container {
    padding: 0.8rem 0.9rem !important;
}

.sb-logo {
    font-size: 1.1rem; font-weight: 800;
    background: linear-gradient(135deg, #a78bfa, #38bdf8);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 4px;
}
.sb-tagline { font-size:.72rem; color:#4b5563; font-weight:500; letter-spacing:.5px; }

.sb-section {
    font-size: .65rem; font-weight: 700; color: #4b5563;
    text-transform: uppercase; letter-spacing: 1px;
    margin: 0.65rem 0 0.35rem 0;
}

.sb-stat {
    display: flex; align-items: center; justify-content: space-between;
    padding: 5px 9px;
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 8px;
    margin-bottom: 4px;
    font-size: .75rem;
}
.sb-stat .sk { color: #6b7280; }
.sb-stat .sv { color: #e2e8f0; font-weight: 600; }

/* ── Sidebar KPI mini-cards ── */
.sb-kpi {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-left: 3px solid #7C3AED;
    border-radius: 8px;
    padding: 7px 10px;
    text-align: left;
}
.sb-kpi-icon { font-size: .85rem; margin-bottom: 2px; }
.sb-kpi-val  { font-size: 1rem; font-weight: 800; color: #f1f5f9; line-height: 1.2; }
.sb-kpi-lbl  { font-size: .6rem; color: #6b7280; text-transform: uppercase; letter-spacing: .5px; margin-top: 1px; }

.model-badge {
    display: flex; align-items: center; gap: 7px;
    background: rgba(16,185,129,0.08);
    border: 1px solid rgba(16,185,129,0.25);
    border-radius: 9px;
    padding: 7px 10px;
    font-size: .76rem; font-weight: 600; color: #34d399;
    margin-bottom: 0.5rem;
}

/* ── Sliders ── */
.stSlider [data-baseweb="slider"] div[role="slider"] {
    background: linear-gradient(135deg,#7C3AED,#06B6D4) !important;
    border: none !important;
}
.stSlider [data-baseweb="track"] div:first-child {
    background: linear-gradient(90deg,#7C3AED,#06B6D4) !important;
}

/* ── Clear button (small icon) ── */
[data-testid="stSidebar"] .stButton button {
    background: rgba(239,68,68,0.08) !important;
    border: 1px solid rgba(239,68,68,0.25) !important;
    color: #f87171 !important;
    border-radius: 8px !important;
    font-size: .9rem !important;
    padding: 2px 8px !important;
    min-height: 0 !important;
    height: 30px !important;
    width: auto !important;
    transition: all .2s !important;
}
[data-testid="stSidebar"] .stButton button:hover {
    background: rgba(239,68,68,0.18) !important;
    border-color: rgba(239,68,68,0.5) !important;
}

/* ── Suggestion buttons ── */
.stMainBlockContainer .stButton button {
    background: rgba(124,58,237,0.08) !important;
    border: 1px solid rgba(124,58,237,0.28) !important;
    color: #a78bfa !important;
    border-radius: 99px !important;
    font-size: .78rem !important;
    font-weight: 500 !important;
    padding: 5px 16px !important;
    width: auto !important;
    height: auto !important;
    min-height: 0 !important;
    transition: all .2s !important;
}
.stMainBlockContainer .stButton button:hover {
    background: rgba(124,58,237,0.18) !important;
    border-color: rgba(124,58,237,0.55) !important;
    transform: translateY(-1px) !important;
}

/* ── Empty state ── */
.empty-state {
    text-align: center;
    padding: 1.5rem 1rem;
    color: #374151;
}
.empty-icon { font-size: 2rem; margin-bottom: 8px; opacity: .6; }
.empty-title { font-size: .95rem; font-weight: 600; color: #4b5563; margin-bottom: 4px; }
.empty-body { font-size: .78rem; color: #374151; line-height: 1.6; }
.suggestion-pill {
    display: inline-block;
    background: rgba(124,58,237,0.10);
    border: 1px solid rgba(124,58,237,0.25);
    border-radius: 99px;
    padding: 5px 14px;
    font-size: .78rem;
    color: #a78bfa;
    margin: 4px;
    cursor: pointer;
}

/* ── Footer ── */
.footer {
    text-align: center;
    padding: 1.2rem 0 .5rem 0;
    font-size: .72rem;
    color: #374151;
    letter-spacing: .4px;
}
.footer span { color: #7C3AED; }
</style>
""", unsafe_allow_html=True)

# ──────────────────────────────────────────────────────────────────────────────
# SIDEBAR
# ──────────────────────────────────────────────────────────────────────────────
with st.sidebar:
    # ── Logo + clear button on same row ──
    logo_col, clear_col = st.columns([4, 1])
    with logo_col:
        st.markdown('<div class="sb-logo">✦ RAG GPT</div>', unsafe_allow_html=True)
        st.markdown('<div class="sb-tagline">RETRIEVAL-AUGMENTED GENERATION</div>', unsafe_allow_html=True)
    with clear_col:
        st.markdown("<div style='height:6px'></div>", unsafe_allow_html=True)
        if st.button("🗑", help="Clear conversation", key="clear_btn"):
            st.session_state.messages = []
            st.rerun()

    st.markdown("""
    <div class="model-badge" style="margin-top:8px;">
        <span>⬡</span>
        <div>
            <div style="font-size:.62rem;color:#6ee7b7;font-weight:500;">ACTIVE MODEL</div>
            <span style="font-size:.75rem;">Gemini 2.5 Flash</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Sliders FIRST so top_k is defined before KPI renders ──
    st.markdown('<div class="sb-section">⚙ Parameters</div>', unsafe_allow_html=True)
    top_k = st.slider("Top-K", 1, 10, 3, help="Chunks retrieved per query")
    temperature = st.slider("Temp", 0.0, 1.0, 0.2, step=0.05, help="Response creativity")

    # ── PDF Upload ──
    st.markdown('<div class="sb-section">📂 Upload PDF</div>', unsafe_allow_html=True)
    uploaded_pdf = st.file_uploader(
        "Add a PDF to knowledge base",
        type="pdf",
        label_visibility="collapsed",
        key="pdf_uploader"
    )
    if uploaded_pdf is not None:
        file_key = f"processed_{uploaded_pdf.name}_{uploaded_pdf.size}"
        if file_key not in st.session_state:
            with st.spinner(f"Processing {uploaded_pdf.name}…"):
                n_chunks = add_pdf_to_db(uploaded_pdf.read(), uploaded_pdf.name)
                st.session_state[file_key] = True
                st.session_state.pdf_count = st.session_state.get("pdf_count", 4) + 1
                # Regenerate suggestions from updated KB
                
            st.success(f"✅ Added {n_chunks} chunks from {uploaded_pdf.name}")
        else:
            st.markdown(
                f'<div style="font-size:.7rem;color:#34d399;padding:4px 0;">✅ {uploaded_pdf.name} already loaded</div>',
                unsafe_allow_html=True
            )

    # ── KPI cards — now top_k is defined ──
    chunk_count = get_chunk_count()
    pdf_count   = st.session_state.get("pdf_count", 4)
    st.markdown('<div class="sb-section">📊 Stats</div>', unsafe_allow_html=True)
    st.markdown(f"""
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:5px;margin-bottom:5px;">
        <div class="sb-kpi" style="border-left-color:#7C3AED;">
            <div class="sb-kpi-icon">📄</div>
            <div class="sb-kpi-val">{pdf_count}</div>
            <div class="sb-kpi-lbl">PDFs</div>
        </div>
        <div class="sb-kpi" style="border-left-color:#06B6D4;">
            <div class="sb-kpi-icon">🧩</div>
            <div class="sb-kpi-val">{chunk_count}</div>
            <div class="sb-kpi-lbl">Chunks</div>
        </div>
        <div class="sb-kpi" style="border-left-color:#10B981;">
            <div class="sb-kpi-icon">⬡</div>
            <div class="sb-kpi-val">Flash</div>
            <div class="sb-kpi-lbl">Model</div>
        </div>
        <div class="sb-kpi" style="border-left-color:#F59E0B;">
            <div class="sb-kpi-icon">🎯</div>
            <div class="sb-kpi-val">{top_k}</div>
            <div class="sb-kpi-lbl">Top-K</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="background:rgba(124,58,237,0.08);border:1px solid rgba(124,58,237,0.20);
                border-radius:8px;padding:7px 9px;font-size:.68rem;color:#7c6fad;line-height:1.55;margin-top:6px;">
        💡 <b style="color:#a78bfa;">Tip:</b> Lower temp = factual. Higher Top-K = more context.
    </div>
    """, unsafe_allow_html=True)

# ──────────────────────────────────────────────────────────────────────────────
# HERO HEADER
# ──────────────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-wrap">
    <div class="orb orb-violet"></div>
    <div class="orb orb-cyan"></div>
    <div class="orb orb-green"></div>
    <div style="display:flex;align-items:flex-start;justify-content:center;position:relative;">
        <div class="hero-title">✦ RAG GPT</div>
        <div style="position:absolute;right:0;top:50%;transform:translateY(-50%);
                    font-size:.7rem;color:#4b5563;font-weight:500;letter-spacing:.4px;
                    background:rgba(124,58,237,0.08);border:1px solid rgba(124,58,237,0.18);
                    border-radius:99px;padding:3px 10px;white-space:nowrap;">
            Built by <span style="color:#a78bfa;font-weight:700;">Anmol</span>
        </div>
    </div>
    <div class="hero-sub">Ask anything across your documents using <span>Retrieval-Augmented Generation</span></div>
    <div style="display:flex;justify-content:center;margin-top:10px;">
        <div class="live-pill">
            <div class="dot-wrap">
                <div class="dot-ring"></div>
                <div class="dot-core"></div>
            </div>
            Live · Gemini 2.5 Flash · ChromaDB
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="aurora-divider"></div>', unsafe_allow_html=True)

# ──────────────────────────────────────────────────────────────────────────────
# CHAT HISTORY
# ──────────────────────────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
if "pending_question" not in st.session_state:
    st.session_state.pending_question = None

if not st.session_state.messages:
    st.markdown("""
    <div class="empty-state">
        <div class="empty-icon">✦</div>
        <div class="empty-title">Start a conversation</div>
        <div class="empty-body">
            Your documents are indexed and ready.<br>
            Type your question below to begin.
        </div>
    </div>
    """, unsafe_allow_html=True)
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message["role"] == "assistant" and "rt" in message:
            st.markdown(
                f'<div class="rt-badge">⚡ {message["rt"]:.2f}s · {top_k} chunks retrieved</div>',
                unsafe_allow_html=True,
            )

# ──────────────────────────────────────────────────────────────────────────────
# CHAT INPUT
# ──────────────────────────────────────────────────────────────────────────────
question = st.chat_input("Ask anything about your documents…")

# Pick up suggestion-pill click if no manual input
if not question and st.session_state.pending_question:
    question = st.session_state.pending_question
    st.session_state.pending_question = None

if question:
    # Append & display user message
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    # Generate response
    with st.chat_message("assistant"):
        start = time.time()

        # st.empty() lets us swap the spinner out cleanly — no residual HTML
        thinking = st.empty()
        thinking.markdown("""
<div style="display:flex;align-items:center;gap:10px;color:#94a3b8;font-size:.85rem;padding:6px 0;">
    <div style="width:15px;height:15px;border:2px solid rgba(124,58,237,0.35);border-top-color:#7C3AED;
                border-radius:50%;animation:spin .7s linear infinite;flex-shrink:0;"></div>
    <span>Searching knowledge base…</span>
</div>
<style>@keyframes spin{to{transform:rotate(360deg)}}</style>
""", unsafe_allow_html=True)

        answer, chunks = ask_rag(question, k=top_k)
        end = time.time()
        elapsed = end - start

        # ── Deduplicate chunks (retriever sometimes returns the same passage
        #    multiple times when the same doc is stored across overlapping windows)
        seen, unique_chunks = set(), []
        for c in chunks:
            key = c.strip()[:200]          # fingerprint on first 200 chars
            if key not in seen:
                seen.add(key)
                unique_chunks.append(c)

        thinking.empty()          # ← wipes the spinner before answer renders
        st.markdown(answer)
        st.markdown(
            f'<div class="rt-badge">⚡ {elapsed:.2f}s &nbsp;·&nbsp; {len(unique_chunks)} unique chunk{"s" if len(unique_chunks) != 1 else ""} used</div>',
            unsafe_allow_html=True,
        )

        # Sources expander
        with st.expander(f"📚  View {len(unique_chunks)} source chunk{'s' if len(unique_chunks) != 1 else ''} used"):
            for i, chunk in enumerate(unique_chunks):
                st.markdown(f"""
                <div class="source-card">
                    <div class="source-num">{i + 1}</div>
                    <div class="source-text">{chunk[:500]}{'…' if len(chunk) > 500 else ''}</div>
                </div>
                """, unsafe_allow_html=True)

    # Persist message with timing
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "rt": elapsed,
    })

# ──────────────────────────────────────────────────────────────────────────────
# FOOTER
# ──────────────────────────────────────────────────────────────────────────────
st.markdown('<div class="aurora-divider"></div>', unsafe_allow_html=True)
st.markdown("""
<div class="footer">
    Built by <span>Anmol</span> &nbsp;✦&nbsp;
    Gemini 2.5 Flash &nbsp;·&nbsp; LangChain &nbsp;·&nbsp; ChromaDB &nbsp;·&nbsp; HuggingFace Embeddings
</div>
""", unsafe_allow_html=True)
