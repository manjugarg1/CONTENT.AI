
import streamlit as st
import re
import html
from datetime import datetime

from graph import run_content_pipeline


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="CONTENT.AI | Multi-Agent Content Studio",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown("""
<style>

/* Main application */

.stApp {
    background-color: #f7f8fc;
    color: #172033;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background: #101827;
    border-right: 1px solid #26344b;
}

[data-testid="stSidebar"] * {
    color: #f4f7fb;
}

.sidebar-brand {
    font-size: 25px;
    font-weight: 800;
    letter-spacing: -0.8px;
    margin-top: 25px;
    margin-bottom: 5px;
}

.sidebar-subtitle {
    color: #9ba8ba !important;
    font-size: 14px;
    margin-bottom: 35px;
}

.sidebar-heading {
    font-size: 17px;
    font-weight: 700;
    margin-top: 28px;
    margin-bottom: 18px;
}

.agent-item {
    font-size: 15px;
    font-weight: 600;
    padding: 11px 0;
    color: #e3eaf5;
}

.sidebar-footer {
    color: #9ba8ba !important;
    font-size: 13px;
    margin-top: 35px;
}

/* Hero section */

.hero {
    background: linear-gradient(115deg, #101827 0%, #203f6b 100%);
    padding: 38px 42px;
    border-radius: 18px;
    margin-bottom: 35px;
    color: white;
    box-shadow: 0 12px 30px rgba(22, 43, 75, 0.12);
}

.eyebrow {
    color: #9fc5ff;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 15px;
}

.hero h1 {
    color: white !important;
    font-size: 37px;
    font-weight: 800;
    line-height: 1.2;
    margin: 0 0 12px 0;
}

.hero p {
    color: #d5e2f3;
    font-size: 16px;
    margin: 0;
}

.hero-flow {
    margin-top: 25px;
    color: #dceaff;
    font-size: 14px;
    font-weight: 600;
    letter-spacing: 0.3px;
}

/* Section headings */

.section-title {
    font-size: 25px;
    font-weight: 750;
    color: #172033;
    margin-bottom: 5px;
}

.section-subtitle {
    color: #788398;
    font-size: 14px;
    margin-bottom: 22px;
}

/* Input fields */

.stTextArea textarea,
.stTextInput input,
.stSelectbox div[data-baseweb="select"] {
    background: white !important;
    border-radius: 9px !important;
}

/* Buttons */

.stButton > button {
    border-radius: 9px;
    font-weight: 650;
    min-height: 43px;
    transition: all 0.2s ease;
}

.stButton > button[kind="primary"] {
    background: #3478df;
    border: none;
    color: white;
}

.stButton > button[kind="primary"]:hover {
    background: #245fbd;
    border: none;
}

/* Cards */

.content-card {
    background: white;
    border: 1px solid #e6eaf1;
    border-radius: 13px;
    padding: 21px;
    margin-bottom: 16px;
    box-shadow: 0 3px 12px rgba(20, 35, 60, 0.035);
}

.card-label {
    color: #3478df;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 1px;
    margin-bottom: 12px;
}

.metric-card {
    background: white;
    border: 1px solid #e6eaf1;
    border-radius: 12px;
    padding: 19px;
    text-align: center;
}

.metric-label {
    color: #788398;
    font-size: 13px;
    margin-bottom: 7px;
}

.metric-value {
    color: #172033;
    font-size: 27px;
    font-weight: 800;
}

/* Tabs */

.stTabs [data-baseweb="tab-list"] {
    gap: 18px;
    border-bottom: 1px solid #e5e9f0;
}

.stTabs [data-baseweb="tab"] {
    font-weight: 650;
    padding: 12px 8px;
}

/* Divider and footer */

hr {
    border-color: #e5e9f0;
}

.footer {
    color: #8993a4;
    font-size: 12px;
    text-align: center;
    margin-top: 45px;
    padding-top: 18px;
    border-top: 1px solid #e7eaf0;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown(
        '<div class="sidebar-brand">✦ CONTENT.AI</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-subtitle">Multi-Agent Content Studio</div>',
        unsafe_allow_html=True
    )

    st.markdown("---")

    st.markdown(
        '<div class="sidebar-heading">Pipeline</div>',
        unsafe_allow_html=True
    )

    agents = [
        "01  Research Agent",
        "02  Writer Agent",
        "03  Editor Agent",
        "04  Fact-Checking Agent",
        "05  Evaluation Agent"
    ]

    for agent in agents:
        st.markdown(
            f'<div class="agent-item">{agent}</div>',
            unsafe_allow_html=True
        )

    st.markdown("---")

    st.markdown(
        '<div class="sidebar-footer">'
        'Groq · LangGraph · Tavily · FAISS'
        '</div>',
        unsafe_allow_html=True
    )


# ============================================================
# HERO SECTION
# ============================================================

st.markdown("""
<div class="hero">
    <div class="eyebrow">AI CONTENT WORKSPACE</div>
    <h1>Create smarter social content.</h1>
    <p>
        Research, generate, edit, verify and evaluate
        social media content using collaborative AI agents.
    </p>
    <div class="hero-flow">
        Research &nbsp;→&nbsp; Generate &nbsp;→&nbsp;
        Edit &nbsp;→&nbsp; Verify &nbsp;→&nbsp; Evaluate
    </div>
</div>
""", unsafe_allow_html=True)


# ============================================================
# INPUT SECTION
# ============================================================

st.markdown(
    '<div class="section-title">Create your content</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">'
    'Enter your topic and publishing preferences to begin.'
    '</div>',
    unsafe_allow_html=True
)

left_col, right_col = st.columns([1.35, 0.9], gap="large")

with left_col:

    topic = st.text_area(
        "What is your topic?",
        placeholder="e.g. Impact of Artificial Intelligence on Education",
        height=115,
        key="topic_input"
    )

with right_col:

    platform = st.selectbox(
        "Social media platform",
        ["LinkedIn", "Instagram", "Facebook", "X (Twitter)"]
    )

    audience = st.text_input(
        "Target audience",
        placeholder="e.g. College students and educators"
    )


st.caption(
    "Generate three post variations, check factual claims, "
    "and evaluate content quality."
)


# ============================================================
# SESSION STATE
# ============================================================

if "pipeline_result" not in st.session_state:
    st.session_state.pipeline_result = None

if "last_run_details" not in st.session_state:
    st.session_state.last_run_details = None


# ============================================================
# PROGRESS CALLBACK
# ============================================================

def update_progress(*args, **kwargs):
    """
    Accepts progress information from the LangGraph pipeline.
    Handles different callback argument formats safely.
    """

    messages = []

    for value in args:
        if isinstance(value, str):
            messages.append(value)

    for key, value in kwargs.items():
        if isinstance(value, str):
            messages.append(value)

    message = " ".join(messages).strip()

    if not message:
        message = "Processing pipeline..."

    if "progress_box" in st.session_state:
        st.session_state.progress_box.write("⚙️ " + message)


# ============================================================
# GENERATE CONTENT
# ============================================================

generate_button = st.button(
    "✨ Generate Content",
    type="primary",
    use_container_width=True
)


if generate_button:

    if not topic.strip():
        st.warning("Please enter a topic before generating content.")

    elif not audience.strip():
        st.warning("Please enter your target audience.")

    else:

        try:

            st.session_state.pipeline_result = None

            st.markdown("---")

            st.subheader("Content generation in progress")

            status_container = st.status(
                "Initializing AI agents...",
                expanded=True
            )

            with status_container:

                st.session_state.progress_box = st.empty()

                st.write("Starting the multi-agent workflow...")

                result = run_content_pipeline(
                    topic=topic.strip(),
                    platform=platform,
                    audience=audience.strip(),
                    progress_callback=update_progress
                )

                if not isinstance(result, dict):
                    raise ValueError(
                        "The pipeline did not return a valid result."
                    )

                st.session_state.pipeline_result = result

                st.session_state.last_run_details = {
                    "topic": topic.strip(),
                    "platform": platform,
                    "audience": audience.strip(),
                    "time": datetime.now().strftime("%d %b %Y, %I:%M %p")
                }

                st.session_state.progress_box.success(
                    "All pipeline stages have finished."
                )

                status_container.update(
                    label="Content generation completed!",
                    state="complete",
                    expanded=False
                )

            st.success("Your content has been generated successfully.")

        except Exception as e:

            st.error(
                "Something went wrong while generating content."
            )

            st.exception(e)


# ============================================================
# RESULT HELPERS
# ============================================================

def get_variations(content):

    if not content:
        return []

    pattern = (
        r"(?m)^#{1,4}\s*VARIATION\s*(\d+)[^\n]*\n(.*?)"
        r"(?=^#{1,4}\s*VARIATION\s*\d+[^\n]*|\Z)"
    )

    matches = re.findall(
        pattern,
        str(content),
        flags=re.DOTALL | re.IGNORECASE
    )

    variations = []

    for number, text in matches:
        cleaned = text.strip()

        if cleaned:
            variations.append((number, cleaned))

    if variations:
        return variations

    # Fallback: show the complete content if headings differ.
    return [("1", str(content).strip())]


def display_source_evidence(evidence):

    if not evidence:
        st.info("No separate source excerpts were returned.")
        return

    if isinstance(evidence, str):
        st.markdown(evidence)
        return

    if isinstance(evidence, list):

        for index, item in enumerate(evidence, start=1):

            if isinstance(item, dict):

                title = item.get("title") or f"Source {index}"
                url = item.get("url", "")
                snippet = (
                    item.get("content")
                    or item.get("snippet")
                    or item.get("text")
                    or ""
                )

                with st.container(border=True):

                    st.markdown(f"**{title}**")

                    if snippet:
                        st.write(snippet)

                    if url:
                        st.markdown(f"[Open source]({url})")

            else:
                st.write(item)

        return

    st.write(evidence)


def extract_score(evaluation):

    if not evaluation:
        return None

    patterns = [
        r"(?:Overall\s+Score|Overall\s+Rating)\s*[:\-]?\s*(\d+(?:\.\d+)?)\s*/\s*10",
        r"(\d+(?:\.\d+)?)\s*/\s*10"
    ]

    for pattern in patterns:

        match = re.search(
            pattern,
            str(evaluation),
            flags=re.IGNORECASE
        )

        if match:
            score = float(match.group(1))
            return max(0, min(10, score))

    return None


def extract_recommendation(evaluation):

    if not evaluation:
        return "Not available"

    text = str(evaluation).lower()

    if "needs improvement" in text:
        return "Needs improvement"

    if "ready for review" in text:
        return "Ready for review"

    return "Not specified"


# ============================================================
# DISPLAY RESULTS
# ============================================================

result = st.session_state.pipeline_result

if result:

    st.markdown("---")

    st.markdown(
        '<div class="section-title">Your generated results</div>',
        unsafe_allow_html=True
    )

    details = st.session_state.last_run_details or {}

    # Summary metrics

    metric1, metric2, metric3 = st.columns(3)

    with metric1:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">Platform</div>
            <div class="metric-value" style="font-size:20px">
                {}
            </div>
        </div>
        """.format(html.escape(details.get("platform", "N/A"))),
        unsafe_allow_html=True)

    with metric2:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">Content variations</div>
            <div class="metric-value">3</div>
        </div>
        """, unsafe_allow_html=True)

    with metric3:

        score = extract_score(result.get("evaluation", ""))

        score_text = (
            f"{score:g}/10" if score is not None else "N/A"
        )

        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">Overall quality score</div>
            <div class="metric-value">{}</div>
        </div>
        """.format(html.escape(score_text)),
        unsafe_allow_html=True)

    st.write("")

    # Result tabs

    tab1, tab2, tab3, tab4 = st.tabs([
        "✍️ Content Variations",
        "🔎 Research & Sources",
        "✓ Fact Checking",
        "📊 Evaluation"
    ])


    # --------------------------------------------------------
    # TAB 1: CONTENT VARIATIONS
    # --------------------------------------------------------

    with tab1:

        st.subheader("Generated social media posts")

        st.caption(
            "Review the three generated variations and copy "
            "the version you want to use."
        )

        content = result.get("content", "")

        variations = get_variations(content)

        if not variations:

            st.info("No content variations were returned.")

        else:

            for number, variation in variations:

                with st.container(border=True):

                    st.markdown(
                        f"#### Variation {number}"
                    )

                    st.markdown(variation)

                    st.code(
                        variation,
                        language="text"
                    )


    # --------------------------------------------------------
    # TAB 2: RESEARCH AND SOURCES
    # --------------------------------------------------------

    with tab2:

        st.subheader("Research findings")

        research = result.get("research", "")

        if research:

            research_text = str(research)

            # Separate source list if the research agent
            # includes it in the research brief.

            source_marker = "## Sources Retrieved from Web Search"

            if source_marker in research_text:

                research_parts = research_text.split(
                    source_marker,
                    1
                )

                st.markdown(research_parts[0])

                with st.expander(
                    "Sources retrieved from web search",
                    expanded=True
                ):
                    st.markdown(source_marker)
                    st.markdown(research_parts[1])

            else:

                st.markdown(research_text)

        else:

            st.info("No research brief was returned.")

        st.markdown("---")

        st.subheader("Source evidence")

        evidence = result.get("source_evidence", "")

        with st.expander(
            "View retrieved source excerpts",
            expanded=True
        ):

            display_source_evidence(evidence)

        st.caption(
            "Note: Retrieved search excerpts provide supporting context. "
            "They are not a substitute for independently reviewing "
            "the complete original webpages."
        )


    # --------------------------------------------------------
    # TAB 3: FACT CHECKING
    # --------------------------------------------------------

    with tab3:

        st.subheader("Factual verification report")

        fact_report = result.get("fact_report", "")

        if fact_report:

            st.markdown(str(fact_report))

        else:

            st.info("No fact-checking report was returned.")

        st.caption(
            "Verification labels depend on the evidence retrieved "
            "and the information available to the fact-checking agent."
        )


    # --------------------------------------------------------
    # TAB 4: EVALUATION
    # --------------------------------------------------------

    with tab4:

        st.subheader("Content quality evaluation")

        evaluation = result.get("evaluation", "")

        if evaluation:

            score = extract_score(evaluation)

            recommendation = extract_recommendation(evaluation)

            if score is not None:

                score_col, recommendation_col = st.columns(2)

                with score_col:

                    st.markdown("**Overall quality score**")

                    st.markdown(
                        f"<h1 style='color:#3478df'>{score:g}/10</h1>",
                        unsafe_allow_html=True
                    )

                    st.progress(score / 10)

                with recommendation_col:

                    st.markdown("**Final recommendation**")

                    if recommendation == "Ready for review":

                        st.success(recommendation)

                    elif recommendation == "Needs improvement":

                        st.warning(recommendation)

                    else:

                        st.info(recommendation)

                st.markdown("---")

            st.markdown("### Detailed evaluation")

            st.markdown(str(evaluation))

        else:

            st.info("No evaluation report was returned.")

    # --------------------------------------------------------
    # RUN INFORMATION
    # --------------------------------------------------------

    if details:

        st.markdown("---")

        st.caption(
            f"Topic: {details.get('topic', 'N/A')}  |  "
            f"Platform: {details.get('platform', 'N/A')}  |  "
            f"Generated: {details.get('time', 'N/A')}"
        )

    if st.button("Clear results", use_container_width=False):

        st.session_state.pipeline_result = None
        st.session_state.last_run_details = None

        st.rerun()


# ============================================================
# EMPTY STATE
# ============================================================

else:

    st.markdown("---")

    st.info(
        "Your generated content and reports will appear here "
        "after you run the AI pipeline."
    )


# ============================================================
# FOOTER
# ============================================================

st.markdown("""
<div class="footer">
    CONTENT.AI · Multi-Agent AI Content Generation and Verification Pipeline
    <br><br>
    Powered by Groq · LangGraph · Tavily · FAISS
</div>
""", unsafe_allow_html=True)
