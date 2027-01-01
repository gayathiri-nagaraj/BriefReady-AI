
import os
import re
import json
from datetime import datetime

import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="BriefReady AI | Team Aevora",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ---------- Theme ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #100D1C;
    --surface: #1C1630;
    --card: #211A35;
    --border: #493568;
    --ink: #F5F1FF;
    --muted: #B8ADC9;
    --violet: #956BFF;
    --pink: #EE8AB5;
    --gold: #E9D9B5;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

/* Main application */
.stApp,
[data-testid="stAppViewContainer"],
.main {
    background: var(--bg) !important;
    color: var(--ink) !important;
}

.block-container {
    max-width: 1400px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

/* Header */
[data-testid="stHeader"] {
    background: var(--bg) !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: var(--surface) !important;
}

[data-testid="stSidebar"] * {
    color: var(--ink) !important;
}

/* General text */
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stApp p,
.stApp li,
.stApp label {
    color: var(--ink);
}

/* Hero section */
.hero {
    padding: 2rem 2.1rem;
    border-radius: 24px;
    color: white;
    background:
        radial-gradient(circle at 88% 10%, #7954B9 0, transparent 28%),
        linear-gradient(115deg, #211634 0%, #39245F 58%, #6845A8 100%);
    border: 1px solid #7652A9;
    box-shadow: 0 18px 45px rgba(0,0,0,.3);
    margin-bottom: 1.3rem;
}

.hero-kicker {
    color: #D9C5FF;
    font-size: .72rem;
    letter-spacing: .18em;
    text-transform: uppercase;
    font-weight: 800;
}

.hero h1 {
    font-family: Manrope, sans-serif;
    font-size: clamp(2.1rem, 4vw, 3.25rem);
    color: white;
    font-weight: 800;
}

.hero p {
    color: #E7DFFF;
    line-height: 1.65;
}

.hero-pill {
    display: inline-block;
    padding: .4rem .75rem;
    border: 1px solid #ffffff45;
    border-radius: 999px;
    color: white;
    margin-top: 1rem;
}

/* Section labels */
.section-label {
    color: #B99AFF;
    font-weight: 800;
    font-size: .72rem;
    letter-spacing: .15em;
    text-transform: uppercase;
}

/* Custom panels */
.panel,
.metric {
    background: var(--card) !important;
    color: var(--ink) !important;
    border: 1px solid var(--border) !important;
    border-radius: 17px;
    padding: 1.15rem;
    box-shadow: 0 8px 28px rgba(0,0,0,.2);
    margin-bottom: .8rem;
}

.metric .label,
.small-muted {
    color: var(--muted) !important;
    font-size: .82rem;
}

.metric .value {
    font-family: Manrope, sans-serif;
    font-size: 2rem;
    font-weight: 800;
    color: #D4BFFF !important;
}

.metric .foot {
    color: var(--muted) !important;
    font-size: .72rem;
}

.card-title {
    font-family: Manrope, sans-serif;
    font-weight: 800;
    color: var(--ink) !important;
}

/* Streamlit metric cards */
[data-testid="stMetric"] {
    background: var(--card) !important;
    border: 1px solid var(--border) !important;
    border-radius: 16px !important;
    padding: 18px !important;
}

[data-testid="stMetricLabel"],
[data-testid="stMetricValue"],
[data-testid="stMetricDelta"] {
    color: var(--ink) !important;
}

/* Buttons */
div.stButton > button,
div.stDownloadButton > button {
    background: linear-gradient(110deg, #7046B8, #956BFF) !important;
    color: white !important;
    border: 1px solid #B99AFF !important;
    border-radius: 11px !important;
    font-weight: 700;
    min-height: 2.7rem;
}

div.stButton > button:hover,
div.stDownloadButton > button:hover {
    background: #A078F0 !important;
    border-color: white !important;
}

/* Text areas and inputs */
.stTextArea textarea,
.stTextInput input,
.stNumberInput input {
    background: #211A35 !important;
    color: white !important;
    border: 1px solid #7954B9 !important;
    border-radius: 12px !important;
}

.stTextArea textarea::placeholder,
.stTextInput input::placeholder {
    color: #A99DBD !important;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    background: var(--surface) !important;
    border-radius: 12px;
    gap: 8px;
}

.stTabs [data-baseweb="tab"] {
    color: #D9C5FF !important;
}

.stTabs [aria-selected="true"] {
    color: white !important;
    border-bottom-color: var(--violet) !important;
}

/* Expanders */
[data-testid="stExpander"] {
    background: var(--card) !important;
    border: 1px solid var(--border) !important;
    border-radius: 13px !important;
}

[data-testid="stExpander"] summary {
    background: var(--card) !important;
    color: var(--ink) !important;
}

[data-testid="stExpanderDetails"] {
    background: var(--card) !important;
    color: var(--ink) !important;
}

[data-testid="stExpander"] p,
[data-testid="stExpander"] span {
    color: var(--ink) !important;
}

/* Alerts */
[data-testid="stAlert"] {
    background: var(--card) !important;
    color: var(--ink) !important;
    border: 1px solid var(--border) !important;
}

/* Tables and data editor */
[data-testid="stDataEditor"],
[data-testid="stTable"] {
    background: var(--card) !important;
    color: var(--ink) !important;
}

/* Progress bar */
.stProgress > div > div > div {
    background: var(--violet) !important;
}

/* Dividers */
hr {
    border-color: var(--border) !important;
}

/* Code blocks */
.stCode,
pre {
    background: #171126 !important;
    color: #E5D8FF !important;
}

/* Footer */
footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ---------- Analysis engine ----------
VAGUE_TERMS = [
    "modern", "quickly", "fast", "simple", "user-friendly",
    "attractive", "secure", "scalable", "easy", "best",
    "good", "soon", "professional", "intuitive", "seamless",
    "robust", "efficient"
]

MISSING_CHECKS = [
    ("Project deadline", ["deadline", "due date", "delivery date", "by 20", "by monday", "by friday"]),
    ("Target users", ["audience", "target users", "for students", "for customers", "users", "admin"]),
    ("Pages and screens", ["pages", "screens", "dashboard", "home page", "profile page"]),
    ("Core features", ["feature", "function", "login", "payment", "search", "booking", "upload"]),
    ("Content ownership", ["content", "images", "photos", "copywriting", "provide the text"]),
    ("Branding and design references", ["brand", "logo", "colour", "color", "design reference", "figma"]),
    ("Acceptance criteria", ["approve", "approval", "acceptance criteria", "success criteria", "test cases"]),
    ("Platform and devices", ["android", "ios", "mobile app", "web app", "website", "desktop"]),
    ("Budget or constraints", ["budget", "cost", "inr", "rupees", "₹"]),
]

QUESTION_MAP = {
    "Project deadline": "What is the target delivery date, and are there any milestone dates?",
    "Target users": "Who are the primary users, and what should each user be able to do?",
    "Pages and screens": "Which pages or screens are required for the first release?",
    "Core features": "Which features are essential for the first version, and which can wait?",
    "Content ownership": "Who will provide and approve the text, images and other content?",
    "Branding and design references": "Do you have a logo, brand colours, design references or sample websites?",
    "Acceptance criteria": "How will the client decide that the work is complete and successful?",
    "Platform and devices": "Which platforms and devices must be supported?",
    "Budget or constraints": "Is there an approved budget or any technical constraints?",
}


def demo_analysis(text):
    sentences = [
        s.strip()
        for s in re.split(r'(?<=[.!?])\s+|\n+', text.strip())
        if s.strip()
    ]

    confirmed = [{"item": s, "source": s} for s in sentences]
    low = text.lower()

    unclear = [
        {
            "item": f'"{term}" is subjective and needs a measurable definition.',
            "source": term
        }
        for term in VAGUE_TERMS
        if re.search(r'\b' + re.escape(term) + r'\b', low)
    ]

    missing = [
        label for label, keys in MISSING_CHECKS
        if not any(k in low for k in keys)
    ]

    questions = [
        {"priority": "High", "question": QUESTION_MAP[m]}
        for m in missing
    ]

    questions += [
        {
            "priority": "Medium",
            "question": f'What measurable result would make "{x["source"]}" acceptable?'
        }
        for x in unclear
    ]

    return {
        "confirmed": confirmed,
        "unclear": unclear,
        "missing": missing,
        "questions": questions,
        "mode": "Demo rules",
        "note": "Rule-based demo only. It is not an AI-generated analysis. Review all findings with the client."
    }


def get_api_key():
    key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")

    try:
        key = key or st.secrets.get("GEMINI_API_KEY", "")
    except Exception:
        pass

    return key


def gemini_analysis(text):
    from google import genai
    from google.genai import types

    api_key = get_api_key()

    model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

    try:
        model = st.secrets.get("GEMINI_MODEL", model)
    except Exception:
        pass

    schema = {
        "type": "OBJECT",
        "properties": {
            "confirmed": {
                "type": "ARRAY",
                "items": {
                    "type": "OBJECT",
                    "properties": {
                        "item": {"type": "STRING"},
                        "source": {"type": "STRING"}
                    },
                    "required": ["item", "source"]
                }
            },
            "unclear": {
                "type": "ARRAY",
                "items": {
                    "type": "OBJECT",
                    "properties": {
                        "item": {"type": "STRING"},
                        "source": {"type": "STRING"}
                    },
                    "required": ["item", "source"]
                }
            },
            "missing": {
                "type": "ARRAY",
                "items": {"type": "STRING"}
            },
            "questions": {
                "type": "ARRAY",
                "items": {
                    "type": "OBJECT",
                    "properties": {
                        "priority": {
                            "type": "STRING",
                            "enum": ["High", "Medium", "Low"]
                        },
                        "question": {"type": "STRING"}
                    },
                    "required": ["priority", "question"]
                }
            }
        },
        "required": ["confirmed", "unclear", "missing", "questions"]
    }

    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model=model,
        contents="Analyse this project request:\n\n" + text,
        config=types.GenerateContentConfig(
            system_instruction=(
                "You are BriefReady AI, a precise requirements analyst. "
                "Only mark information as confirmed if explicitly stated. "
                "Include exact source phrases. "
                "Identify ambiguous wording and missing project details separately. "
                "Never invent requirements. "
                "Ask concise, practical client questions. "
                "Return only valid JSON matching the schema."
            ),
            response_mime_type="application/json",
            response_schema=schema,
            temperature=0.2,
            max_output_tokens=3000
        )
    )

    if not response.text:
        raise ValueError("The AI returned an empty response.")

    data = json.loads(response.text)

    for k in ["confirmed", "unclear", "missing", "questions"]:
        if not isinstance(data.get(k), list):
            raise ValueError("The AI response format was incomplete.")

    data["mode"] = f"Gemini AI · {model}"
    data["note"] = (
        "AI can make mistakes. Verify every finding with the client. "
        "The request text is sent to Google's Gemini API for processing."
    )

    return data


def score_result(data):
    total = len(MISSING_CHECKS)
    missing = len(data.get("missing", []))
    unclear = len(data.get("unclear", []))

    score = max(
        0,
        min(100, round(((total - missing) / total) * 100 - min(unclear * 3, 18)))
    )

    return score


def make_markdown(text, data, checklist):
    lines = [
        "# BriefReady AI — Project Brief Review",
        "",
        f"**Generated:** {datetime.now().strftime('%d %b %Y, %I:%M %p')}",
        f"**Analysis mode:** {data.get('mode', 'Unknown')}",
        "",
        "## Original request",
        text,
        "",
        "## Confirmed requirements"
    ]

    lines += [
        f"- {x['item']} (Source: {x.get('source', '')})"
        for x in data.get("confirmed", [])
    ] or ["- None detected"]

    lines += ["", "## Unclear requirements"]

    lines += [
        f"- {x['item']} (Source: {x.get('source', '')})"
        for x in data.get("unclear", [])
    ] or ["- None detected"]

    lines += ["", "## Missing information"]

    lines += [
        f"- {x}" for x in data.get("missing", [])
    ] or ["- None detected"]

    lines += ["", "## Questions for the client"]

    lines += [
        f"- [{x.get('priority', 'Medium')}] {x['question']}"
        for x in data.get("questions", [])
    ] or ["- No questions generated"]

    lines += ["", "## Review checklist"]

    lines += [
        f"- [{'x' if x['Done'] else ' '}] {x['Checklist item']}"
        for x in checklist
    ]

    lines += ["", "> Note: " + data.get("note", "")]

    return "\n".join(lines)


# ---------- Session state ----------
if "analysis" not in st.session_state:
    st.session_state.analysis = None

if "request" not in st.session_state:
    st.session_state.request = ""

if "checklist_df" not in st.session_state:
    st.session_state.checklist_df = pd.DataFrame(
        columns=["Done", "Checklist item"]
    )

if "checklist_version" not in st.session_state:
    st.session_state.checklist_version = 0


if "checklist_rows" not in st.session_state:
    st.session_state.checklist_rows = []


# ---------- Sidebar ----------
with st.sidebar:
    st.markdown("## ✦ BriefReady AI")
    st.caption("TEAM AEVORA · ROUND 2")
    st.markdown("---")
    st.markdown("### Workspace")
    st.markdown("🧠 Request intelligence")
    st.markdown("🧩 Scope clarity")
    st.markdown("🛡️ Risk signals")
    st.markdown("📋 Client-ready brief")
    st.markdown("---")

    api_ready = bool(get_api_key())

    if api_ready:
        st.success("Gemini API key detected")
    else:
        st.warning("Demo mode active")

    st.caption("Add GEMINI_API_KEY in Streamlit Secrets to enable live AI.")
    st.markdown("---")
    st.caption("Built by Team Aevora")
    st.caption("Abhirami A · Dhanasri K · Gayathiri N")

# ---------- Hero ----------
st.markdown("""
<div class="hero">
    <div class="hero-kicker">PROJECT CLARITY ENGINE · ROUND 2</div>
    <h1>Turn vague ideas into<br>development-ready briefs.</h1>
    <p>
        BriefReady AI reads the request, separates facts from ambiguity,
        finds missing scope, and prepares the questions your team should
        ask before building.
    </p>
    <span class="hero-pill">
        ✦ Extract&nbsp;&nbsp; · &nbsp;&nbsp;Flag&nbsp;&nbsp; ·
        &nbsp;&nbsp;Ask&nbsp;&nbsp; · &nbsp;&nbsp;Review
    </span>
</div>
""", unsafe_allow_html=True)

# ---------- Input ----------
left, right = st.columns([1.45, 0.75], gap="large")

with left:
    st.markdown(
        '<div class="section-label">01 / INPUT</div>',
        unsafe_allow_html=True
    )

    st.markdown("### Describe the project")

    st.caption(
        "Paste a client message, project idea, or rough requirement. "
        "The analyser will not assume unstated details."
    )

    samples = {
        "Choose an example": "",
        "College website": (
            "Build a modern website for our college. Students should be "
            "able to view announcements, course details and event updates. "
            "It should be easy to use on mobile."
        ),
        "Food delivery app": (
            "Create a food delivery app for local restaurants. Customers "
            "can browse menus, add food to cart and place orders. "
            "Restaurant owners should manage their menus."
        ),
        "AI resume builder": (
            "Develop a resume builder for final-year engineering students. "
            "Users can enter education, skills and projects, choose a "
            "template and download a PDF resume."
        )
    }

    chosen = st.selectbox(
        "Try a sample request",
        list(samples.keys()),
        label_visibility="collapsed"
    )

    if chosen != "Choose an example" and st.button("Load sample"):
        st.session_state.request = samples[chosen]

    request_text = st.text_area(
        "Project request",
        key="request",
        height=205,
        placeholder="Example: We need a website for our college where students can...",
        label_visibility="collapsed"
    )

    c1, c2 = st.columns(2)

    with c1:
        analyse_clicked = st.button(
            "✦ Analyse project request",
            type="primary",
            use_container_width=True
        )

    with c2:
        if st.button("Clear workspace", use_container_width=True):
            st.session_state.analysis = None
            st.session_state.request = ""
            st.session_state.checklist_df = pd.DataFrame(
                columns=["Done", "Checklist item"]
            )
            st.session_state.checklist_rows = []
            st.session_state.checklist_version += 1
            st.rerun()

    st.caption(f"{len(request_text)} / 12,000 characters")


with right:
    st.markdown(
        '<div class="section-label">WHAT YOU GET</div>',
        unsafe_allow_html=True
    )

    st.markdown("### From messy to manageable")

    for icon, title, desc in [
        ("🟢", "Confirmed facts", "Only details stated in the request."),
        ("🟠", "Ambiguity alerts", "Vague words that need clarification."),
        ("🔴", "Scope gaps", "Important information not provided."),
        ("💬", "Client questions", "Useful questions, prioritised by importance."),
        ("📄", "Ready-to-share brief", "Download your review and checklist.")
    ]:
        st.markdown(
            f"""
            <div class="panel" style="padding:.75rem 1rem;margin-bottom:.55rem">
                <b>{icon} &nbsp; {title}</b>
                <div class="small-muted">{desc}</div>
            </div>
            """,
            unsafe_allow_html=True
        )


# ---------- Run analysis ----------
if analyse_clicked:

    if len(request_text.strip()) < 12:
        st.error("Please enter a little more detail (at least 12 characters).")

    elif len(request_text) > 12000:
        st.error("Please keep the request below 12,000 characters.")

    else:
        with st.spinner("Reading the request and building your project clarity map..."):

            try:
                if get_api_key():
                    result = gemini_analysis(request_text)
                else:
                    result = demo_analysis(request_text)

                st.session_state.analysis = result
                st.session_state.request_snapshot = request_text

                checklist = list(dict.fromkeys(
                    result.get("missing", []) +
                    [
                        "Confirm scope with the client",
                        "Get client approval before development"
                    ]
                ))

                st.session_state.checklist_df = pd.DataFrame(
                    [
                        {"Done": False, "Checklist item": item}
                        for item in checklist
                    ]
                )

                # Reset editor state only when a new analysis is created.
                st.session_state.checklist_version += 1
                st.session_state.checklist_rows = []

            except Exception as e:
                st.error(f"Analysis failed: {str(e)[:300]}")
                st.info(
                    "Check the Gemini key in Streamlit Secrets, "
                    "the selected model and your API quota."
                )


# ---------- Results ----------
data = st.session_state.analysis

if data:

    text_snapshot = st.session_state.get(
        "request_snapshot",
        request_text
    )

    score = score_result(data)

    st.markdown("---")

    st.markdown(
        '<div class="section-label">02 / INTELLIGENCE REPORT</div>',
        unsafe_allow_html=True
    )

    st.markdown("## Your project clarity dashboard")

    st.caption(
        f"Analysis source: {data.get('mode', 'Unknown')} "
        "· Generated for this request"
    )

    a, b, c, d = st.columns(4)

    metrics = [
        (a, "CLARITY SCORE", f"{score}%", "Estimated completeness indicator"),
        (b, "CONFIRMED FACTS", str(len(data.get("confirmed", []))), "Explicit details found"),
        (c, "AMBIGUITY FLAGS", str(len(data.get("unclear", []))), "Phrases to clarify"),
        (d, "SCOPE GAPS", str(len(data.get("missing", []))), "Details not yet provided"),
    ]

    for col, label, value, foot in metrics:
        with col:
            st.markdown(
                f"""
                <div class="metric">
                    <div class="label">{label}</div>
                    <div class="value">{value}</div>
                    <div class="foot">{foot}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

    score_col, insight_col = st.columns([0.85, 1.5], gap="large")

    with score_col:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown("### Project readiness")
        st.progress(score / 100)

        if score >= 80:
            st.success("Good starting clarity")
        elif score >= 50:
            st.warning("Needs clarification")
        else:
            st.error("High discovery effort needed")

        st.caption(
            "This score is a heuristic indicator based on detected "
            "missing fields and ambiguity. It is not a validated "
            "project-quality score."
        )

        st.markdown('</div>', unsafe_allow_html=True)

    with insight_col:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown("### ✨ Executive insight")

        if data.get("missing"):
            st.write(
                f"Your request has **{len(data['missing'])} information "
                "gaps** to resolve before estimating the work. "
                "Start with the high-priority client questions below."
            )
        else:
            st.write(
                "The initial checklist did not detect the standard "
                "scope gaps. Review the confirmed details and make "
                "sure acceptance criteria are explicit."
            )

        if data.get("unclear"):
            st.write(
                "Pay special attention to vague language such as "
                + ", ".join(
                    f'**{x["source"]}**'
                    for x in data["unclear"][:4]
                ) + "."
            )

        st.markdown('</div>', unsafe_allow_html=True)

    tab1, tab2, tab3, tab4 = st.tabs([
        "🧠 Requirement map",
        "💬 Ask the client",
        "📋 Action checklist",
        "📤 Export brief"
    ])

    # ---------- Requirement map ----------
    with tab1:
        col1, col2 = st.columns(2, gap="large")

        with col1:
            st.markdown("### 🟢 Confirmed requirements")
            st.caption("Statements explicitly found in the submitted request.")

            if data.get("confirmed"):
                for i, item in enumerate(data["confirmed"], 1):
                    with st.expander(
                        f"{i:02d} · {item['item'][:90]}",
                        expanded=True
                    ):
                        st.write(item["item"])
                        st.caption("Evidence from request")
                        st.code(item.get("source", ""))
            else:
                st.info("No confirmed requirements were extracted.")

        with col2:
            st.markdown("### 🟠 Ambiguity alerts")
            st.caption("These phrases need measurable definitions.")

            if data.get("unclear"):
                for item in data["unclear"]:
                    st.warning(item["item"])
                    st.caption("Source: " + item.get("source", ""))
            else:
                st.success("No common vague terms were detected. Still review manually.")

        st.markdown("### 🔴 Missing information")

        if data.get("missing"):
            gap_cols = st.columns(3)

            for i, gap in enumerate(data["missing"]):
                with gap_cols[i % 3]:
                    st.markdown(
                        f"""
                        <div class="panel" style="border-left:4px solid #ec709b">
                            <b>{gap}</b>
                            <div class="small-muted">Not stated in request</div>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )
        else:
            st.success("No standard missing fields were detected.")

    # ---------- Ask the client ----------
    with tab2:
        st.markdown("### Questions worth asking before development")
        st.caption("Use these to turn assumptions into agreed requirements.")

        if data.get("questions"):
            for i, q in enumerate(data["questions"], 1):
                st.markdown(f"**{i:02d}. {q['question']}**")
                st.caption(f"Priority: {q.get('priority', 'Medium')}")
                st.divider()
        else:
            st.success("No follow-up questions were generated.")

    # ---------- FIXED ACTION CHECKLIST ----------
    with tab3:
        st.markdown("### Turn gaps into next actions")
        st.caption("Tick items as your team confirms them.")

        checklist_df = st.session_state.checklist_df

        if checklist_df.empty:
            st.info("No checklist items available yet.")
        else:
            completed = 0

            for i, row in checklist_df.iterrows():
                checkbox_key = f"briefready_done_{st.session_state.checklist_version}_{i}"

                if checkbox_key not in st.session_state:
                    st.session_state[checkbox_key] = bool(row["Done"])

                checked = st.checkbox(
                    str(row["Checklist item"]),
                    key=checkbox_key
                )

                st.session_state.checklist_df.at[i, "Done"] = checked

                if checked:
                    completed += 1

            total = len(checklist_df)
            st.progress(completed / total if total else 0)
            st.caption(f"{completed} of {total} actions completed")
    # ---------- Export brief ----------
    with tab4:
        st.markdown("### Your client-ready project brief")
        st.caption("Export a structured record of the analysis and your team's checklist.")

        # Always export the latest stored checklist.
        checklist_rows = st.session_state.checklist_df.to_dict(
            orient="records"
        )

        markdown_report = make_markdown(
            text_snapshot,
            data,
            checklist_rows
        )

        st.download_button(
            "⬇ Download project brief (.md)",
            markdown_report,
            file_name="BriefReady_Project_Brief.md",
            mime="text/markdown",
            type="primary"
        )

        json_report = json.dumps(
            {
                "request": text_snapshot,
                "analysis": data,
                "checklist": checklist_rows
            },
            indent=2,
            ensure_ascii=False
        )

        st.download_button(
            "⬇ Download analysis data (.json)",
            json_report,
            file_name="BriefReady_Analysis.json",
            mime="application/json"
        )

        st.text_area(
            "Preview report",
            markdown_report,
            height=320
        )

        st.info(
            "For your competition PDF, take screenshots of this "
            "live results page and add your real deployed website "
            "and GitHub URLs."
        )

    st.markdown("---")
    st.caption("⚠️ " + data.get("note", "Review all AI output before sharing."))

else:
    st.markdown("---")

    st.markdown(
        '<div class="panel" style="text-align:center;padding:2rem">',
        unsafe_allow_html=True
    )

    st.markdown("### ✦ Your clarity workspace is ready")

    st.write(
        "Add a project request and select **Analyse project request** "
        "to reveal the requirement map, risk signals, client questions "
        "and exportable brief."
    )

    st.markdown('</div>', unsafe_allow_html=True)


st.markdown(
    """
    <div style='text-align:center;color:#8a849e;font-size:.75rem;padding:2rem 0 0'>
        BRIEFREADY AI · TEAM AEVORA · BUILD WITH CLARITY
    </div>
    """,
    unsafe_allow_html=True
)
