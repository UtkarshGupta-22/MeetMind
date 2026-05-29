import streamlit as st
import time
import re
from core.pdf_export import create_pdf_report
from core.followup_email import generate_followup_email
from core.risk_detector import detect_risks
from core.executive_summary import generate_executive_summary
from core.meeting_insights import generate_meeting_insights
from core.wordcloud_generator import generate_wordcloud
from core.analytics import get_meeting_analytics

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="MeetMind – AI Video Assistant",
    page_icon="🎙️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:wght@300;400;500&family=DM+Sans:wght@300;400;500&display=swap');

/* ── Reset & Base ── */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

/* ── Background ── */
.stApp {
    background: #0a0a0f;
    color: #e8e6f0;
}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background: #0f0f1a;
    border-right: 1px solid #1e1e2e;
}
section[data-testid="stSidebar"] .stMarkdown p {
    color: #8880a8;
    font-size: 0.78rem;
    font-family: 'DM Mono', monospace;
    letter-spacing: 0.08em;
    text-transform: uppercase;
}

/* ── Hero header ── */
.hero-title {
    font-family: 'Syne', sans-serif;
    font-weight: 800;
    font-size: 3.2rem;
    line-height: 1.05;
    background: linear-gradient(135deg, #c084fc 0%, #818cf8 50%, #38bdf8 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    letter-spacing: -0.02em;
    margin-bottom: 0.2rem;
}
.hero-sub {
    font-family: 'DM Mono', monospace;
    font-size: 0.82rem;
    color: #5a5478;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    margin-bottom: 2rem;
}

/* ── Cards ── */
.result-card {
    background: #11111c;
    border: 1px solid #1e1e32;
    border-radius: 14px;
    padding: 1.4rem 1.6rem;
    margin-bottom: 1rem;
    position: relative;
    overflow: hidden;
}
.result-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, #c084fc, #818cf8, #38bdf8);
    border-radius: 14px 14px 0 0;
}
.card-label {
    font-family: 'DM Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: #6b63a0;
    margin-bottom: 0.6rem;
}
.card-title {
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    font-size: 1.5rem;
    color: #f0eeff;
    line-height: 1.25;
}
.card-body {
    font-size: 0.9rem;
    color: #b8b4d4;
    line-height: 1.7;
    white-space: pre-wrap;
}

/* ── Transcript box ── */
.transcript-box {
    background: #0c0c18;
    border: 1px solid #1a1a2e;
    border-radius: 10px;
    padding: 1rem 1.4rem;
    font-family: 'DM Mono', monospace;
    font-size: 0.8rem;
    color: #7870a8;
    line-height: 1.8;
    max-height: 260px;
    overflow-y: auto;
}

/* ── Tag pills ── */
.pill-grid {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    margin-top: 0.4rem;
}
.pill {
    background: #1a1a2e;
    border: 1px solid #2a2a44;
    border-radius: 20px;
    padding: 0.3rem 0.85rem;
    font-size: 0.8rem;
    color: #a89ed4;
    font-family: 'DM Sans', sans-serif;
}
.pill-action  { border-color: #c084fc44; color: #c084fc; background: #c084fc11; }
.pill-decision{ border-color: #38bdf844; color: #38bdf8; background: #38bdf811; }
.pill-question{ border-color: #fb923c44; color: #fb923c; background: #fb923c11; }

/* ── Chat ── */
.chat-wrap {
    background: #0c0c18;
    border: 1px solid #1a1a2e;
    border-radius: 14px;
    padding: 1rem;
    max-height: 420px;
    overflow-y: auto;
    display: flex;
    flex-direction: column;
    gap: 0.75rem;
    margin-bottom: 1rem;
}
.msg-user {
    align-self: flex-end;
    background: linear-gradient(135deg, #7c3aed, #4f46e5);
    color: #fff;
    border-radius: 16px 16px 4px 16px;
    padding: 0.55rem 1rem;
    max-width: 75%;
    font-size: 0.88rem;
    line-height: 1.5;
}
.msg-bot {
    align-self: flex-start;
    background: #16162a;
    border: 1px solid #2a2a44;
    color: #c8c4e8;
    border-radius: 16px 16px 16px 4px;
    padding: 0.55rem 1rem;
    max-width: 75%;
    font-size: 0.88rem;
    line-height: 1.6;
}
.msg-label {
    font-family: 'DM Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    margin-bottom: 0.2rem;
    color: #5a5478;
}

/* ── Inputs & Buttons ── */
.stTextInput > div > div > input,
.stSelectbox > div > div {
    background: #11111c !important;
    border: 1px solid #2a2a44 !important;
    border-radius: 10px !important;
    color: #e8e6f0 !important;
    font-family: 'DM Sans', sans-serif !important;
}
.stButton > button {
    background: linear-gradient(135deg, #7c3aed, #4f46e5) !important;
    color: #fff !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    padding: 0.6rem 1.8rem !important;
    transition: opacity 0.2s !important;
}
.stButton > button:hover { opacity: 0.88 !important; }

/* ── Progress / status ── */
.status-line {
    font-family: 'DM Mono', monospace;
    font-size: 0.78rem;
    color: #6b63a0;
    padding: 0.3rem 0;
}
.status-line span { color: #c084fc; }

/* ── Divider ── */
hr { border-color: #1e1e2e !important; margin: 1.8rem 0 !important; }

/* ── Expander ── */
.streamlit-expanderHeader {
    font-family: 'DM Mono', monospace !important;
    font-size: 0.78rem !important;
    color: #6b63a0 !important;
    letter-spacing: 0.1em !important;
    text-transform: uppercase !important;
    background: #11111c !important;
    border: 1px solid #1e1e2e !important;
    border-radius: 8px !important;
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 4px; height: 4px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: #2a2a44; border-radius: 4px; }

/* ── Tabs ── */
.stTabs [data-baseweb="tab-list"] {
    gap: 4px;
    background: transparent !important;
    border-bottom: 1px solid #1e1e2e;
}
.stTabs [data-baseweb="tab"] {
    font-family: 'DM Mono', monospace !important;
    font-size: 0.75rem !important;
    letter-spacing: 0.1em !important;
    text-transform: uppercase !important;
    color: #5a5478 !important;
    background: transparent !important;
    border: none !important;
    padding: 0.5rem 1.2rem !important;
}
.stTabs [aria-selected="true"] {
    color: #c084fc !important;
    border-bottom: 2px solid #c084fc !important;
}

/* ── Metric ── */
[data-testid="metric-container"] {
    background: #11111c;
    border: 1px solid #1e1e2e;
    border-radius: 12px;
    padding: 0.8rem 1rem !important;
}
[data-testid="metric-container"] label {
    font-family: 'DM Mono', monospace !important;
    font-size: 0.68rem !important;
    letter-spacing: 0.12em !important;
    text-transform: uppercase !important;
    color: #6b63a0 !important;
}
[data-testid="metric-container"] [data-testid="stMetricValue"] {
    font-family: 'Syne', sans-serif !important;
    font-size: 1.6rem !important;
    color: #c084fc !important;
}
</style>
""", unsafe_allow_html=True)


# ── Session state init ─────────────────────────────────────────────────────────
for key in [
    "pipeline_result",
    "chat_history",
    "processing",
    "executive_summary",
    "followup_email",
    "risk_analysis"
]:
    if key not in st.session_state:
        if key == "chat_history":
            st.session_state[key] = []
        elif key == "processing":
            st.session_state[key] = False
        else:
            st.session_state[key] = None


# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='padding: 1.2rem 0 0.5rem 0;'>
        <div style='font-family:Syne,sans-serif;font-weight:800;font-size:1.3rem;
                    background:linear-gradient(135deg,#c084fc,#818cf8);
                    -webkit-background-clip:text;-webkit-text-fill-color:transparent;
                    background-clip:text;'>
            MeetMind
        </div>
        <div style='font-family:"DM Mono",monospace;font-size:0.65rem;
                    color:#4a4268;letter-spacing:0.15em;text-transform:uppercase;
                    margin-top:0.15rem;'>AI VIDEO ASSISTANT</div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()
    st.markdown("SOURCE")
    source_type = st.radio(
        "", ["YouTube URL", "Local File Path"],
        label_visibility="collapsed"
    )

    st.markdown("LANGUAGE")
    language = st.selectbox(
        "", ["english", "hinglish"],
        label_visibility="collapsed"
    )

    st.divider()

    if st.session_state.pipeline_result:
        res = st.session_state.pipeline_result
        analytics = get_meeting_analytics(res)
        st.markdown("SESSION STATS")
        words = len(res.get("transcript", "").split())
        ai  = len(res.get("action_items", []))
        kd  = len(res.get("key_decisions", []))
        oq  = len(res.get("open_questions", []))
        ch  = len(st.session_state.chat_history) // 2

        for label, val, color in [
            ("Words", words, "#c084fc"),
            ("Actions", ai, "#c084fc"),
            ("Decisions", kd, "#38bdf8"),
            ("Questions", oq, "#fb923c"),
            ("Chat turns", ch, "#4ade80"),
        ]:
            st.markdown(f"""
            <div style='display:flex;justify-content:space-between;align-items:center;
                        padding:0.35rem 0;border-bottom:1px solid #1a1a2e;'>
                <span style='font-family:"DM Mono",monospace;font-size:0.7rem;
                             color:#5a5478;text-transform:uppercase;
                             letter-spacing:0.1em;'>{label}</span>
                <span style='font-family:Syne,sans-serif;font-weight:700;
                             font-size:1rem;color:{color};'>{val}</span>
            </div>
            """, unsafe_allow_html=True)

        st.divider()
        if st.button("↺ New Session", use_container_width=True):
            st.session_state.pipeline_result = None
            st.session_state.chat_history = []
            st.session_state.risk_analysis = None
            st.session_state.followup_email = None
            st.session_state.executive_summary = None
            st.rerun()


# ── Main layout ───────────────────────────────────────────────────────────────
st.markdown('<div class="hero-title">MeetMind</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-sub">Transcribe · Summarise · Query · Decide</div>', unsafe_allow_html=True)

# ── Input section ─────────────────────────────────────────────────────────────
if not st.session_state.pipeline_result:

    col_inp, col_btn = st.columns([5, 1])
    with col_inp:
        if source_type == "YouTube URL":
            source = st.text_input(
                "", placeholder="https://www.youtube.com/watch?v=...",
                label_visibility="collapsed"
            )
        else:
            source = st.text_input(
                "", placeholder="/path/to/meeting.mp4  or  recording.wav",
                label_visibility="collapsed"
            )

    with col_btn:
        st.markdown("<div style='height:1.8rem'></div>", unsafe_allow_html=True)
        run_btn = st.button("Analyse →", use_container_width=True)

    # ── Run pipeline ──────────────────────────────────────────────────────────
    if run_btn:
        if not source or not source.strip():
            st.warning("Please enter a YouTube URL or file path first.")
        else:
            progress_placeholder = st.empty()
            steps = [
                ("🎧", "Processing audio chunks…"),
                ("📝", "Transcribing with Whisper…"),
                ("✨", "Generating title…"),
                ("📋", "Summarising content…"),
                ("⚡", "Extracting action items…"),
                ("🔑", "Extracting key decisions…"),
                ("❓", "Extracting open questions…"),
                ("🔍", "Building RAG index…"),
            ]

            with progress_placeholder.container():
                st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)
                prog_bar = st.progress(0)
                status_box = st.empty()

                for i, (icon, msg) in enumerate(steps):
                    status_box.markdown(
                        f'<div class="status-line">{icon}  <span>{msg}</span></div>',
                        unsafe_allow_html=True
                    )
                    prog_bar.progress((i + 1) / len(steps))
                    time.sleep(0.25)   # visual polish only

            progress_placeholder.empty()

            # ── Actual pipeline call ──────────────────────────────────────
            try:
                from main import run_pipeline   # your existing module
                with st.spinner("Running pipeline — this may take a minute…"):
                    result = run_pipeline(source.strip(), language)
                st.session_state.pipeline_result = result
                st.session_state.chat_history = []
                st.rerun()
            except ImportError:
                st.error(
                    "Could not import `pipeline.py`.  "
                    "Make sure it lives in the same directory and all dependencies are installed."
                )
            except Exception as e:
                st.error(f"Pipeline error: {e}")


# ── Results section ───────────────────────────────────────────────────────────
if st.session_state.pipeline_result:
    res = st.session_state.pipeline_result
    analytics = get_meeting_analytics(res)


    # ── Title card ──
    st.markdown(f"""
    <div class="result-card">
        <div class="card-label">Detected Title</div>
        <div class="card-title">{res.get('title', 'Untitled')}</div>
    </div>
    """, unsafe_allow_html=True)

    col1,col2,col3,col4,col5,col6 = st.columns(6)

    with col1:
        st.metric(
        "Words",
        analytics["word_count"]
    )

    with col2:
        st.metric(
        "Sentences",
        analytics["sentence_count"]
    )

    with col3:
        st.metric(
            "Est. Minutes",
            analytics["duration_estimate"]
        )

    with col4:
        st.metric(
            "Actions",
            analytics["action_count"]
        )

    with col5:
        st.metric(
            "Decisions",
            analytics["decision_count"]
        )

    with col6:
        st.metric(
            "Questions",
            analytics["question_count"]
        )

    tab_sum, tab_detail, tab_cloud, tab_chat = st.tabs(
        [
            "OVERVIEW",
            "DETAILS & TRANSCRIPT",
            "WORD CLOUD",
            "CHAT"
        ]
    )
    # ─── Tab 1 : Overview ────────────────────────────────────────────────────
    with tab_sum:
        st.markdown(f"""
        <div class="result-card">
            <div class="card-label">Summary</div>
            <div class="card-body">{res.get('summary', '—')}</div>
        </div>
        """, unsafe_allow_html=True)

        col_a, col_b, col_c = st.columns(3)

        if (
            "executive_summary" not in st.session_state
            or st.session_state.executive_summary is None
        ):
            with st.spinner("Generating CEO Brief..."):
                st.session_state.executive_summary = (
                    generate_executive_summary(
                        res["transcript"]
                    )
                )
                
        if (
            "followup_email" not in st.session_state
            or st.session_state.followup_email is None
        ):
            with st.spinner("Generating Follow-Up Email..."):
                st.session_state.followup_email = (
                    generate_followup_email(
                        res["transcript"]
                    )
             )

        if (
            "risk_analysis" not in st.session_state
            or st.session_state.risk_analysis is None
        ):
            with st.spinner("Analyzing Risks..."):
                st.session_state.risk_analysis = (
                    detect_risks(
                        res["transcript"]
                )
            )
                
        st.markdown(
            f"""
            <div class="result-card">
                <div class="card-label">CEO Brief</div>
                <div class="card-body">
                    {st.session_state.executive_summary}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown(
            f"""
            <div class="result-card">
            <div class="card-label">Risk Analysis</div>
            <div class="card-body">
                {st.session_state.risk_analysis}
            </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown(
            f"""
            <div class="result-card">
                <div class="card-label">Follow-Up Email</div>
                <div class="card-body">
                    {st.session_state.followup_email}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.download_button(
                "📧 Download Follow-Up Email",
                data=st.session_state.followup_email,
                file_name="followup_email.txt",
                mime="text/plain"
            )

        insights = generate_meeting_insights(res)

        st.markdown(
            '<div class="card-label">Meeting Insights</div>',
            unsafe_allow_html=True
        )

        for insight in insights:
            st.markdown(
            f"""
            <div class="result-card">
            <div class="card-body">{insight}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

        pdf_file = create_pdf_report(res)

        with open(pdf_file, "rb") as f:

            st.download_button(
                label="📄 Download Executive Report",
                data=f,
                file_name="meeting_report.pdf",
                mime="application/pdf"
            )

        def render_pills(items, css_class, empty_msg):
            if not items:
                return f'<span style="color:#3a3458;font-size:0.8rem;">{empty_msg}</span>'
            pills = "".join(
                f'<div class="pill {css_class}">{item}</div>'
                for item in (items if isinstance(items, list) else [items])
            )
            return f'<div class="pill-grid">{pills}</div>'

        with col_a:
            action_items = res.get("action_items", [])
            if isinstance(action_items, str):
                action_items = [line.strip("•- ").strip() for line in action_items.splitlines() if line.strip()]
            st.markdown(f"""
            <div class="result-card" style="height:100%">
                <div class="card-label">Action Items</div>
                {render_pills(action_items, "pill-action", "None identified")}
            </div>
            """, unsafe_allow_html=True)

        with col_b:
            key_decisions = res.get("key_decisions", [])
            if isinstance(key_decisions, str):
                key_decisions = [line.strip("•- ").strip() for line in key_decisions.splitlines() if line.strip()]
            st.markdown(f"""
            <div class="result-card" style="height:100%">
                <div class="card-label">Key Decisions</div>
                {render_pills(key_decisions, "pill-decision", "None identified")}
            </div>
            """, unsafe_allow_html=True)

        with col_c:
            open_questions = res.get("open_questions", [])
            if isinstance(open_questions, str):
                open_questions = [line.strip("•- ").strip() for line in open_questions.splitlines() if line.strip()]
            st.markdown(f"""
            <div class="result-card" style="height:100%">
                <div class="card-label">Open Questions</div>
                {render_pills(open_questions, "pill-question", "None identified")}
            </div>
            """, unsafe_allow_html=True)

    # ─── Tab 2 : Details & Transcript ────────────────────────────────────────
    with tab_detail:
        for section_title, key, css_class in [
            ("Action Items", "action_items", "pill-action"),
            ("Key Decisions", "key_decisions", "pill-decision"),
            ("Open Questions", "open_questions", "pill-question"),
        ]:
            items = res.get(key, [])
            if isinstance(items, str):
                items = [l.strip("•- ").strip() for l in items.splitlines() if l.strip()]

            with st.expander(f"  {section_title}  ({len(items)})"):
                if items:
                    for item in items:
                        st.markdown(f'<div class="pill {css_class}" style="margin:4px 0;display:inline-block;">{item}</div>', unsafe_allow_html=True)
                else:
                    st.markdown('<span style="color:#3a3458;font-size:0.85rem;">Nothing extracted.</span>', unsafe_allow_html=True)

        st.markdown("---")
        st.markdown('<div class="card-label" style="margin-bottom:0.5rem;">Full Transcript</div>', unsafe_allow_html=True)
        
        transcript = res.get("transcript", "")

        st.markdown(
            '<div class="card-label">Transcript Search</div>',
            unsafe_allow_html=True
        )

        search_term = st.text_input(
            "Search Transcript",
            placeholder="Search keywords..."
        )

        display_transcript = transcript

        if search_term:

            pattern = re.compile(
                re.escape(search_term),
                re.IGNORECASE
            )

            display_transcript = pattern.sub(
                lambda m:
                f"<mark style='background:#c084fc;color:black;padding:2px;border-radius:4px;'>{m.group()}</mark>",
                transcript
            )

        st.markdown(
            f'<div class="transcript-box">{display_transcript}</div>',
            unsafe_allow_html=True
        )

        
        # transcript = res.get("transcript", "")
        # st.markdown(f'<div class="transcript-box">{transcript}</div>', unsafe_allow_html=True)

        st.download_button(
            label="⬇  Download Transcript",
            data=transcript,
            file_name="transcript.txt",
            mime="text/plain",
        )

    with tab_cloud:

        st.markdown(
        '<div class="card-label">Discussion Topics</div>',
        unsafe_allow_html=True
        )

        fig = generate_wordcloud(
        res.get("transcript", "")
        )

        st.pyplot(fig)    

    # ─── Tab 3 : Chat ─────────────────────────────────────────────────────────
    with tab_chat:
        st.markdown("""
        <div style='font-family:"DM Mono",monospace;font-size:0.7rem;
                    color:#5a5478;letter-spacing:0.1em;text-transform:uppercase;
                    margin-bottom:0.8rem;'>
            Ask anything about the meeting
        </div>
        """, unsafe_allow_html=True)

        # Render chat history
        if st.session_state.chat_history:
            chat_html = '<div class="chat-wrap">'
            for entry in st.session_state.chat_history:
                if entry["role"] == "user":
                    chat_html += f"""
                    <div>
                        <div class="msg-label" style="text-align:right;">You</div>
                        <div style="display:flex;justify-content:flex-end;">
                            <div class="msg-user">{entry["content"]}</div>
                        </div>
                    </div>"""
                else:
                    chat_html += f"""
                    <div>
                        <div class="msg-label">MeetMind</div>
                        <div class="msg-bot">{entry["content"]}</div>
                    </div>"""
            chat_html += "</div>"
            st.markdown(chat_html, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="chat-wrap" style="align-items:center;justify-content:center;
                         color:#2a2444;font-family:'DM Mono',monospace;font-size:0.8rem;">
                No messages yet — ask your first question below.
            </div>
            """, unsafe_allow_html=True)

        # Input row
        q_col, btn_col = st.columns([5, 1])
        with q_col:
            user_q = st.text_input(
                "", placeholder="What were the main takeaways?",
                label_visibility="collapsed",
                key="chat_input"
            )
        with btn_col:
            st.markdown("<div style='height:1.8rem'></div>", unsafe_allow_html=True)
            send = st.button("Send →", use_container_width=True)

        if send and user_q.strip():
            rag_chain = res.get("rag_chain")
            if rag_chain is None:
                st.error("RAG chain not available.")
            else:
                try:
                    from core.rag_engine import ask_question
                    with st.spinner("Thinking…"):
                        answer = ask_question(rag_chain, user_q.strip())
                    st.session_state.chat_history.append({"role": "user", "content": user_q.strip()})
                    st.session_state.chat_history.append({"role": "assistant", "content": answer})
                    st.rerun()
                except Exception as e:
                    st.error(f"Error querying RAG chain: {e}")

        if st.session_state.chat_history:
            if st.button("Clear chat", use_container_width=False):
                st.session_state.chat_history = []
                st.rerun()