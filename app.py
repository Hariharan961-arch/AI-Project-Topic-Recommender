import streamlit as st
import pandas as pd
import html

from src.recommender import ProjectTopicRecommender


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="NEURAL // PROJECT MATRIX",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# CYBERPUNK CSS
# ============================================================

st.markdown("""
<style>

/* ---------- GLOBAL ---------- */

@import url(
    'https://fonts.googleapis.com/css2?family=Orbitron:wght@400;500;600;700;800&family=Rajdhani:wght@400;500;600;700&display=swap'
);

html, body, [class*="css"] {
    font-family: 'Rajdhani', sans-serif;
}

.stApp {
    background:
        radial-gradient(
            circle at 15% 10%,
            rgba(125, 40, 255, 0.15),
            transparent 28%
        ),
        radial-gradient(
            circle at 85% 15%,
            rgba(0, 220, 255, 0.08),
            transparent 25%
        ),
        linear-gradient(
            135deg,
            #050509 0%,
            #080611 50%,
            #030307 100%
        );

    color: #eeeeff;
}


/* ---------- SIDEBAR ---------- */

section[data-testid="stSidebar"] {
    background:
        linear-gradient(
            180deg,
            #07070d,
            #090612,
            #050509
        );

    border-right: 1px solid rgba(130, 60, 255, 0.35);

    box-shadow:
        5px 0 30px rgba(100, 0, 255, 0.12);
}

section[data-testid="stSidebar"] label {
    color: #aaa8c5 !important;
    font-family: 'Orbitron', sans-serif !important;
    font-size: 11px !important;
    letter-spacing: 1px;
}


/* ---------- MAIN TITLE ---------- */

.neural-title {
    font-family: 'Orbitron', sans-serif;
    font-size: 44px;
    font-weight: 800;
    letter-spacing: 3px;
    color: white;

    text-shadow:
        0 0 8px rgba(190, 100, 255, 0.9),
        0 0 25px rgba(120, 30, 255, 0.55);

    margin-bottom: 4px;
}

.neural-subtitle {
    color: #77799e;
    font-size: 16px;
    letter-spacing: 3px;
    font-family: 'Orbitron', sans-serif;
}

.neon-line {
    width: 190px;
    height: 3px;

    margin-top: 15px;
    margin-bottom: 25px;

    background:
        linear-gradient(
            90deg,
            #8b32ff,
            #00eaff,
            transparent
        );

    box-shadow:
        0 0 15px rgba(130, 50, 255, 0.8);
}


/* ---------- STATUS ---------- */

.status-bar {
    display: flex;
    justify-content: space-between;

    padding: 13px 18px;

    background: rgba(12, 10, 23, 0.9);

    border: 1px solid rgba(120, 70, 255, 0.3);

    border-radius: 6px;

    font-family: 'Orbitron', sans-serif;

    font-size: 10px;

    letter-spacing: 1px;

    margin-bottom: 25px;
}

.online {
    color: #00ffb3;

    text-shadow:
        0 0 10px #00ffb3;
}

.system-id {
    color: #777895;
}


/* ---------- PANELS ---------- */

.cyber-panel {
    background:
        linear-gradient(
            145deg,
            rgba(18, 14, 30, 0.95),
            rgba(7, 7, 14, 0.98)
        );

    border: 1px solid rgba(130, 70, 255, 0.32);

    border-radius: 8px;

    padding: 25px;

    margin-bottom: 22px;

    box-shadow:
        inset 0 0 30px rgba(100, 30, 255, 0.04),
        0 0 25px rgba(70, 0, 150, 0.12);
}

.panel-label {
    font-family: 'Orbitron', sans-serif;

    color: #b88aff;

    font-size: 13px;

    letter-spacing: 2px;

    margin-bottom: 15px;
}

.panel-heading {
    font-family: 'Orbitron', sans-serif;

    font-size: 25px;

    color: white;

    letter-spacing: 1px;
}

.panel-text {
    color: #85879f;

    font-size: 16px;

    line-height: 1.6;

    margin-top: 10px;
}


/* ---------- MODULES ---------- */

.module {
    background:
        linear-gradient(
            145deg,
            rgba(20, 14, 35, 0.9),
            rgba(7, 7, 13, 0.95)
        );

    border: 1px solid rgba(120, 65, 255, 0.35);

    border-radius: 7px;

    padding: 22px;

    text-align: center;

    box-shadow:
        0 0 20px rgba(90, 20, 180, 0.08);
}

.module-number {
    color: #626482;

    font-family: 'Orbitron', sans-serif;

    font-size: 10px;

    letter-spacing: 2px;
}

.module-name {
    color: white;

    font-family: 'Orbitron', sans-serif;

    font-size: 22px;

    font-weight: 700;

    margin-top: 8px;

    text-shadow:
        0 0 10px rgba(180, 90, 255, 0.5);
}


/* ---------- METRICS ---------- */

.metric-card {
    background:
        linear-gradient(
            145deg,
            rgba(20, 15, 35, 0.95),
            rgba(8, 8, 15, 0.98)
        );

    border: 1px solid rgba(130, 70, 255, 0.3);

    border-radius: 7px;

    padding: 18px;

    text-align: center;
}

.metric-label {
    color: #686a86;

    font-family: 'Orbitron', sans-serif;

    font-size: 9px;

    letter-spacing: 1px;
}

.metric-value {
    color: white;

    font-family: 'Orbitron', sans-serif;

    font-size: 25px;

    font-weight: 700;

    margin-top: 8px;

    text-shadow:
        0 0 12px rgba(170, 80, 255, 0.6);
}


/* ---------- PROJECT CARDS ---------- */

.project-card {
    background:
        linear-gradient(
            145deg,
            rgba(19, 14, 32, 0.98),
            rgba(6, 7, 13, 0.98)
        );

    border: 1px solid rgba(125, 65, 255, 0.35);

    border-left: 3px solid #8b32ff;

    border-radius: 8px;

    padding: 22px;

    margin-top: 14px;

    box-shadow:
        inset 0 0 25px rgba(100, 30, 255, 0.035),
        0 0 20px rgba(70, 0, 150, 0.08);
}

.project-number {
    color: #62647e;

    font-family: 'Orbitron', sans-serif;

    font-size: 10px;

    letter-spacing: 2px;
}

.project-title {
    color: white;

    font-family: 'Orbitron', sans-serif;

    font-size: 20px;

    font-weight: 700;

    margin-top: 8px;

    margin-bottom: 12px;
}

.project-description {
    color: #8d8fa8;

    font-size: 15px;

    line-height: 1.5;
}


/* ---------- TAGS ---------- */

.tag {
    display: inline-block;

    color: #c5a8ff;

    background: rgba(100, 40, 180, 0.10);

    border: 1px solid rgba(130, 70, 255, 0.32);

    border-radius: 4px;

    padding: 5px 9px;

    margin: 5px 4px 0 0;

    font-size: 11px;

    letter-spacing: 0.5px;
}


/* ---------- SCORE ---------- */

.score-box {
    text-align: right;

    padding-top: 5px;
}

.score-label {
    color: #686a83;

    font-family: 'Orbitron', sans-serif;

    font-size: 9px;

    letter-spacing: 1px;
}

.score-value {
    color: #b87cff;

    font-family: 'Orbitron', sans-serif;

    font-size: 30px;

    font-weight: 800;

    text-shadow:
        0 0 10px #7c2cff,
        0 0 25px rgba(130, 40, 255, 0.5);
}


/* ---------- TERMINAL ---------- */

.terminal {
    background: #020204;

    border: 1px solid rgba(0, 255, 180, 0.18);

    border-radius: 6px;

    padding: 18px;

    color: #6dffc8;

    font-family: 'Courier New', monospace;

    font-size: 13px;

    line-height: 1.8;
}


/* ---------- BUTTON ---------- */

.stButton > button {
    background:
        linear-gradient(
            90deg,
            #6425c9,
            #8b31ff
        ) !important;

    color: white !important;

    border: 1px solid rgba(200, 150, 255, 0.55) !important;

    border-radius: 5px !important;

    font-family: 'Orbitron', sans-serif !important;

    font-size: 11px !important;

    letter-spacing: 1px !important;

    box-shadow:
        0 0 18px rgba(120, 40, 255, 0.3) !important;
}

.stButton > button:hover {
    box-shadow:
        0 0 28px rgba(150, 60, 255, 0.55) !important;
}


/* ---------- INPUTS ---------- */

div[data-baseweb="input"],
div[data-baseweb="textarea"] {
    background: #080810 !important;
}


/* ---------- SLIDER ---------- */

div[data-testid="stSlider"] {
    color: #b988ff;
}


/* ---------- SCROLLBAR ---------- */

::-webkit-scrollbar {
    width: 7px;
}

::-webkit-scrollbar-track {
    background: #040407;
}

::-webkit-scrollbar-thumb {
    background: #5420a0;
    border-radius: 5px;
}


/* ---------- FOOTER ---------- */

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# LOAD MODEL
# ============================================================

@st.cache_resource
def load_model():
    return ProjectTopicRecommender()


try:
    recommender = load_model()

except Exception as e:

    st.error("NEURAL ENGINE INITIALIZATION FAILED")

    st.exception(e)

    st.stop()


# ============================================================
# HEADER
# ============================================================

st.html("""
<div class="neural-title">
    NEURAL // PROJECT MATRIX
</div>

<div class="neural-subtitle">
    AI-POWERED PROJECT INTELLIGENCE SYSTEM
</div>

<div class="neon-line"></div>
""")


# ============================================================
# SYSTEM STATUS
# ============================================================

st.html("""
<div class="status-bar">

    <span class="online">
        ● SYSTEM ONLINE
    </span>

    <span class="system-id">
        NEURAL ENGINE // TF-IDF // COSINE MATRIX
    </span>

    <span class="online">
        AI READY
    </span>

</div>
""")


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown(
        "## ◈ USER PROFILE"
    )

    name = st.text_input(
        "IDENTITY",
        value="Alex"
    )

    interests_text = st.text_area(
        "INTEREST MATRIX",
        value="NLP, AI, Healthcare, Chatbot",
        height=100
    )

    skills_text = st.text_area(
        "SKILL MATRIX",
        value="Python, NLP, Transformers, Machine Learning",
        height=100
    )

    experience = st.selectbox(
        "EXPERIENCE LEVEL",
        [
            "Beginner",
            "Intermediate",
            "Advanced"
        ]
    )

    st.markdown("---")

    st.markdown(
        "## ◈ FILTER MATRIX"
    )

    difficulty = st.selectbox(
        "DIFFICULTY",
        [
            "Any",
            "Beginner",
            "Intermediate",
            "Advanced"
        ]
    )


    # --------------------------------------------------------
    # DOMAIN LIST
    # --------------------------------------------------------

    if hasattr(recommender, "topics_df"):

        df = recommender.topics_df

    elif hasattr(recommender, "projects"):

        df = recommender.projects

    else:

        df = pd.DataFrame()


    if (
        not df.empty
        and "domain" in df.columns
    ):

        domain_list = sorted(
            df["domain"]
            .dropna()
            .astype(str)
            .unique()
            .tolist()
        )

    else:

        domain_list = [
            "Agriculture",
            "Automotive",
            "Customer Service",
            "E-Commerce",
            "Energy",
            "Finance",
            "Healthcare",
            "Industrial",
            "Social Media"
        ]


    domain = st.selectbox(
        "DOMAIN",
        ["Any"] + domain_list
    )


    top_n = st.slider(
        "RESULT LIMIT",
        1,
        10,
        5
    )


    st.markdown("")


    run = st.button(
        "⚡ INITIALIZE RECOMMENDER",
        use_container_width=True
    )


    st.markdown("---")


    st.html("""
    <div class="terminal">

    > NEURAL CORE<br>
    > STATUS: ONLINE<br>
    > MODEL: CONTENT BASED<br>
    > VECTOR: TF-IDF<br>
    > MATCH: COSINE<br>
    > SYSTEM: READY

    </div>
    """)


# ============================================================
# DEFAULT SCREEN
# ============================================================

if not run:

    st.html("""
    <div class="cyber-panel">

        <div class="panel-label">
            ◈ NEURAL CORE
        </div>

        <div class="panel-heading">
            PROJECT INTELLIGENCE AWAITING INPUT
        </div>

        <div class="panel-text">
            Enter your academic interests, technical
            capabilities and experience level.
            The recommendation engine will analyze
            your profile against the project matrix.
        </div>

    </div>
    """)


    st.html("""
    <div class="panel-label">
        ◈ SYSTEM ARCHITECTURE
    </div>
    """)


    col1, col2, col3, col4 = st.columns(4)


    with col1:

        st.html("""
        <div class="module">
            <div class="module-number">
                MODULE 01
            </div>

            <div class="module-name">
                NLP
            </div>
        </div>
        """)


    with col2:

        st.html("""
        <div class="module">
            <div class="module-number">
                MODULE 02
            </div>

            <div class="module-name">
                TF-IDF
            </div>
        </div>
        """)


    with col3:

        st.html("""
        <div class="module">
            <div class="module-number">
                MODULE 03
            </div>

            <div class="module-name">
                VECTOR
            </div>
        </div>
        """)


    with col4:

        st.html("""
        <div class="module">
            <div class="module-number">
                MODULE 04
            </div>

            <div class="module-name">
                MATCH
            </div>
        </div>
        """)


    st.markdown("")


    st.html("""
    <div class="terminal">

    > INITIALIZATION SEQUENCE<br>
    > [████████████████████] 100%<br>
    > NLP ENGINE .......... READY<br>
    > TF-IDF ENGINE ....... READY<br>
    > SIMILARITY ENGINE ... READY<br>
    > PROJECT DATABASE .... READY<br>
    > AWAITING USER INPUT...

    </div>
    """)


# ============================================================
# RUN RECOMMENDER
# ============================================================

if run:

    if not interests_text.strip():

        st.error("INTEREST MATRIX EMPTY")

        st.stop()


    if not skills_text.strip():

        st.error("SKILL MATRIX EMPTY")

        st.stop()


    interests = [
        x.strip()
        for x in interests_text.split(",")
        if x.strip()
    ]


    skills = [
        x.strip()
        for x in skills_text.split(",")
        if x.strip()
    ]


    selected_difficulty = (
        None
        if difficulty == "Any"
        else difficulty
    )


    selected_domain = (
        None
        if domain == "Any"
        else domain
    )


    # ========================================================
    # PROCESSING
    # ========================================================

    with st.spinner(
        "🧠 NEURAL ENGINE PROCESSING..."
    ):

        try:

            results = recommender.get_filtered_recommendations(
                interests=interests,
                skills=skills,
                experience_level=experience,
                difficulty=selected_difficulty,
                domain=selected_domain,
                top_n=top_n
            )

        except TypeError:

            # Compatibility fallback
            results = recommender.get_filtered_recommendations(
                interests=interests,
                skills=skills,
                experience_level=experience,
                top_n=top_n
            )

        except Exception as e:

            st.error(
                "RECOMMENDATION ENGINE ERROR"
            )

            st.exception(e)

            st.stop()


    # ========================================================
    # NORMALIZE RESULT
    # ========================================================

    if results is None:

        st.warning(
            "NO PROJECTS FOUND"
        )

        st.stop()


    if isinstance(results, list):

        results = pd.DataFrame(results)


    if results.empty:

        st.warning(
            "NO COMPATIBLE PROJECTS FOUND"
        )

        st.info(
            "Try changing your interests, skills, "
            "domain or difficulty."
        )

        st.stop()


    # ========================================================
    # PROFILE ANALYSIS
    # ========================================================

    st.html("""
    <div class="panel-label">
        ◈ PROFILE ANALYSIS
    </div>
    """)


    m1, m2, m3, m4 = st.columns(4)


    with m1:

        st.html(f"""
        <div class="metric-card">

            <div class="metric-label">
                IDENTITY
            </div>

            <div class="metric-value">
                {html.escape(name[:14])}
            </div>

        </div>
        """)


    with m2:

        st.html(f"""
        <div class="metric-card">

            <div class="metric-label">
                INTEREST VECTORS
            </div>

            <div class="metric-value">
                {len(interests)}
            </div>

        </div>
        """)


    with m3:

        st.html(f"""
        <div class="metric-card">

            <div class="metric-label">
                SKILL VECTORS
            </div>

            <div class="metric-value">
                {len(skills)}
            </div>

        </div>
        """)


    with m4:

        st.html(f"""
        <div class="metric-card">

            <div class="metric-label">
                PROJECT NODES
            </div>

            <div class="metric-value">
                {len(results)}
            </div>

        </div>
        """)


    st.markdown("")


    # ========================================================
    # MATCH GRAPH
    # ========================================================

    if "similarity_score" in results.columns:

        graph = results[
            ["title", "similarity_score"]
        ].copy()


        graph["similarity_score"] = pd.to_numeric(
            graph["similarity_score"],
            errors="coerce"
        ).fillna(0)


        graph["similarity_score"] *= 100


        graph = graph.set_index("title")


        st.html("""
        <div class="panel-label">
            ◈ MATCH MATRIX
        </div>
        """)


        st.bar_chart(
            graph["similarity_score"]
        )


    # ========================================================
    # RECOMMENDATIONS
    # ========================================================

    st.html("""
    <div class="panel-label">
        ◈ RECOMMENDATION STREAM
    </div>
    """)


    for index, (_, project) in enumerate(
        results.iterrows(),
        start=1
    ):

        title = str(
            project.get(
                "title",
                "Unknown Project"
            )
        )


        description = str(
            project.get(
                "description",
                "AI-powered project recommendation."
            )
        )


        project_domain = str(
            project.get(
                "domain",
                "General"
            )
        )


        project_difficulty = str(
            project.get(
                "difficulty",
                "Unknown"
            )
        )


        duration = str(
            project.get(
                "duration",
                "Not specified"
            )
        )


        tech_stack = project.get(
            "tech_stack",
            []
        )


        # ----------------------------------------------------
        # SAFE SCORE
        # ----------------------------------------------------

        try:

            score = float(
                project.get(
                    "similarity_score",
                    0
                )
            )

        except (
            ValueError,
            TypeError
        ):

            score = 0


        # Handle percentage scores safely
        if score > 1:

            percentage = score

        else:

            percentage = score * 100


        percentage = max(
            0,
            min(
                100,
                percentage
            )
        )


        # ----------------------------------------------------
        # TECH TAGS
        # ----------------------------------------------------

        if isinstance(
            tech_stack,
            list
        ):

            technologies = tech_stack

        else:

            technologies = str(
                tech_stack
            ).split(",")


        tags = ""


        for technology in technologies:

            technology = str(
                technology
            ).strip()


            if technology:

                tags += (
                    '<span class="tag">'
                    + html.escape(technology)
                    + '</span>'
                )


        # ----------------------------------------------------
        # PROJECT CARD
        # ----------------------------------------------------

        st.html(f"""
        <div class="project-card">

            <div class="project-number">
                PROJECT NODE // {index:02d}
            </div>

            <div class="project-title">
                {html.escape(title)}
            </div>

            <div class="project-description">
                {html.escape(description)}
            </div>

            <div style="margin-top:12px;">

                <span class="tag">
                    DOMAIN // {html.escape(project_domain)}
                </span>

                <span class="tag">
                    LEVEL // {html.escape(project_difficulty)}
                </span>

                <span class="tag">
                    DURATION // {html.escape(duration)}
                </span>

            </div>

            <div style="
                color:#686a86;
                font-family:Orbitron;
                font-size:9px;
                letter-spacing:1px;
                margin-top:17px;
            ">
                TECHNOLOGY MATRIX
            </div>

            <div>
                {tags}
            </div>

        </div>
        """)


        # ----------------------------------------------------
        # SCORE
        # ----------------------------------------------------

        left, right = st.columns(
            [3, 1]
        )


        with left:

            st.progress(
                percentage / 100
            )


        with right:

            st.html(f"""
            <div class="score-box">

                <div class="score-label">
                    NEURAL MATCH
                </div>

                <div class="score-value">
                    {percentage:.1f}%
                </div>

            </div>
            """)


        st.markdown("")


    # ========================================================
    # ANALYTICS
    # ========================================================

    if "similarity_score" in results.columns:

        scores = pd.to_numeric(
            results["similarity_score"],
            errors="coerce"
        ).fillna(0)


        scores = scores.apply(
            lambda x:
                x if x > 1
                else x * 100
        )


        average_score = scores.mean()

        maximum_score = scores.max()

        minimum_score = scores.min()


        st.markdown("---")


        st.html("""
        <div class="panel-label">
            ◈ NEURAL ANALYTICS
        </div>
        """)


        a1, a2, a3 = st.columns(3)


        with a1:

            st.html(f"""
            <div class="metric-card">

                <div class="metric-label">
                    AVERAGE MATCH
                </div>

                <div class="metric-value">
                    {average_score:.1f}%
                </div>

            </div>
            """)


        with a2:

            st.html(f"""
            <div class="metric-card">

                <div class="metric-label">
                    PEAK MATCH
                </div>

                <div class="metric-value">
                    {maximum_score:.1f}%
                </div>

            </div>
            """)


        with a3:

            st.html(f"""
            <div class="metric-card">

                <div class="metric-label">
                    LOWEST MATCH
                </div>

                <div class="metric-value">
                    {minimum_score:.1f}%
                </div>

            </div>
            """)


# ============================================================
# FOOTER
# ============================================================

st.html("""
<div style="
    text-align:center;
    margin-top:50px;
    margin-bottom:20px;
    color:#484a64;
    font-family:Orbitron;
    font-size:9px;
    letter-spacing:2px;
    line-height:1.8;
">

    NEURAL // PROJECT MATRIX<br>
    AI PROJECT TOPIC RECOMMENDER<br>
    NLP • TF-IDF • COSINE SIMILARITY

</div>
""")