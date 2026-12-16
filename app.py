
import streamlit as st

st.set_page_config(
    page_title="Khagesh | Portfolio",
    page_icon="✳️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------- CONFIGURATION ---------------- #

NAME = "Khagesh"
ROLE = "Data & ML/AI Engineer"
EMAIL = "khagesh1997@gmail.com"
SECOND_ROLE = "Data Engineering"
THIRD_ROLE = "Data Science"

GITHUB = "https://github.com/khagesh1001"
LINKEDIN = "https://www.linkedin.com/in/khagesh-singh/"

RESUME = "enter resume link here"

PROJECTS = [
    {
        "number": "01",
        "name": "Where's my context?",
        "category": "Generative AI",
        "description": "A Retrieval-Augmented Generation (RAG) system that allows users to upload PDF documents and ask questions based on their content. It intelligently retrieves relevant information from the uploaded documents and generates accurate, context-aware responses, making it easier to extract insights and find information without manually searching through lengthy PDFs.",
        "tech": ["Python", "LangChain", "Streamlit", "ChromaDB", "LLMs", "Prompt Engineering"],
        "demo": "https://wheres-my-context.streamlit.app/",
        "github": "https://github.com/khagesh1001/Wheres-my-context",
        "emoji": "◈"
    },
    {
        "number": "02",
        "name": "CarsioSense.ML",
        "category": "MACHINE LEARNING",
        "description": "A Machine Learning-based Heart Disease Risk Prediction Model that analyzes patient health parameters and medical attributes to predict the likelihood of heart disease. The model uses trained ML algorithms to identify potential risk factors and provide data-driven predictions, helping users gain insights into their cardiovascular health.",
        "tech": ["Python", "Pandas", "MatplotLib", "NumPy", "Seaborn", "XGBoost", "Sci-kit Learn"],
        "demo": "https://cardio-sense.streamlit.app/",
        "github": "https://github.com/khagesh1001/CardioSense-app-repo.git",
        "emoji": "◉"
    },
    {
        "number": "03",
        "name": "Retail Pipeline",
        "category": "AI / AUTOMATION",
        "description": "This project implements an end-to-end retail data pipeline using Databricks, PySpark, SQL, and Power BI/Databricks dashboards. It follows the Medallion Architecture (Bronze, Silver, Gold) for batch of retail transactional data. The pipeline enables data cleaning, transformation, aggregation, and business analytics, as well as predictive modeling for key business metrics.",
        "tech": ["SQL", "Pyspark", "Databricks", "Power BI"],
        "demo": "enter project link here",
        "github": "https://github.com/khagesh1001/Retail_Data_Pipeline",
        "emoji": "✳"
    },
    {
        "number": "04",
        "name": "House Price Prediction",
        "category": "Machine Learning",
        "description": "An end-to-end machine learning regression project that estimates median housing values from California housing-block demographic, housing, income, and geographic features. The notebook covers exploratory analysis, preprocessing, baseline modeling, cross-validation model comparison, hyperparameter search, held-out evaluation, residual inspection, and a reusable prediction function.",
        "tech": ["Pandas", "NumPy", "Regression", "Seaborn"],
        "demo": "enter project link here",
        "github": "https://github.com/khagesh1001/HousePrice_Prediction_ML",
        "emoji": "⌘"
    }
]


# ---------------- THEME ---------------- #

if "theme" not in st.session_state:
    st.session_state.theme = "dark"

dark = st.session_state.theme == "dark"

if dark:
    BG = "#101114"
    CARD = "#191B20"
    TEXT = "#F4F1EB"
    MUTED = "#A3A3AD"
    ACCENT = "#C3F56B"
    BORDER = "#303139"
    INPUT_BG = "#22242A"
    BUTTON_BG = "#25272D"
    BUTTON_TEXT = "#F4F1EB"
    BUTTON_BORDER = "#383A42"
    BUTTON_HOVER = "#30333A"
else:
    BG = "#F7F6F2"
    CARD = "#FFFFFF"
    TEXT = "#191919"
    MUTED = "#777777"
    ACCENT = "#607E31"
    BORDER = "#E5E2DA"
    INPUT_BG = "#FFFFFF"
    BUTTON_BG = "#EAE8E1"
    BUTTON_TEXT = "#252525"
    BUTTON_BORDER = "#D8D5CC"
    BUTTON_HOVER = "#DEDBD2"


# ---------------- CSS ---------------- #

st.markdown(f"""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=DM+Sans:wght@400;500;600;700;800&family=Playfair+Display:ital,wght@1,500&display=swap');

:root {{
    --bg: {BG};
    --card: {CARD};
    --text: {TEXT};
    --muted: {MUTED};
    --accent: {ACCENT};
    --border: {BORDER};
    --button-bg: {BUTTON_BG};
    --button-text: {BUTTON_TEXT};
    --button-border: {BUTTON_BORDER};
    --button-hover: {BUTTON_HOVER};
}}

html {{
    scroll-behavior: smooth;
}}

.stApp {{
    background-color: var(--bg);
    color: var(--text);
    font-family: 'DM Sans', sans-serif;
}}

.block-container {{
    max-width: 1100px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}}

header[data-testid="stHeader"] {{
    background: transparent;
}}

#MainMenu, footer {{
    visibility: hidden;
}}

[data-testid="stSidebar"] {{
    display: none;
}}

h1, h2, h3, p, span, label {{
    color: var(--text);
}}

a {{
    color: var(--accent) !important;
    text-decoration: none !important;
}}

a:hover {{
    opacity: 0.7;
}}

.nav {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 12px 0 25px 0;
    border-bottom: 1px solid var(--border);
}}

.logo {{
    font-size: 21px;
    font-weight: 800;
    letter-spacing: -1px;
}}

.logo span {{
    color: var(--accent);
}}

.mono {{
    font-family: 'DM Mono', monospace;
    font-size: 11px;
    letter-spacing: 2px;
    color: var(--muted);
}}

.hero {{
    padding: 105px 0 90px 0;
}}

.eyebrow {{
    font-family: 'DM Mono', monospace;
    font-size: 12px;
    letter-spacing: 2px;
    color: var(--accent);
    margin-bottom: 25px;
}}

.hero-title {{
    font-size: clamp(45px, 8vw, 86px);
    line-height: 1.05;
    letter-spacing: -5px;
    font-weight: 800;
    margin: 0;
}}

.italic {{
    font-family: 'Playfair Display', serif;
    font-weight: 500;
    font-style: italic;
    color: var(--accent);
}}

.hero-desc {{
    font-size: 17px;
    line-height: 1.9;
    color: var(--muted);
    max-width: 620px;
    margin-top: 28px;
}}

.hero-note {{
    font-family: 'DM Mono', monospace;
    font-size: 11px;
    color: var(--muted);
    margin-top: 35px;
}}

.section {{
    padding-top: 75px;
    padding-bottom: 20px;
}}

.section-title {{
    font-size: 35px;
    font-weight: 800;
    letter-spacing: -1.5px;
    margin-bottom: 8px;
}}

.section-desc {{
    color: var(--muted);
    font-size: 14px;
    margin-bottom: 35px;
}}

.tech {{
    display: inline-block;
    font-family: 'DM Mono', monospace;
    font-size: 10px;
    padding: 6px 9px;
    margin: 5px 4px 5px 0;
    border: 1px solid var(--border);
    border-radius: 5px;
    color: var(--muted);
}}

.skill-card {{
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 20px;
    min-height: 120px;
    margin-bottom: 12px;
}}

.skill-heading {{
    font-size: 15px;
    font-weight: 700;
    margin-bottom: 10px;
}}

.skill-text {{
    font-size: 12px;
    line-height: 1.9;
    color: var(--muted);
}}

.about-box {{
    padding: 35px;
    border-radius: 14px;
    border: 1px solid var(--border);
    background: var(--card);
    font-size: 15px;
    line-height: 2;
    color: var(--muted);
}}

.quote {{
    font-family: 'Playfair Display', serif;
    font-size: 27px;
    font-style: italic;
    color: var(--text);
    line-height: 1.5;
    padding: 25px 0;
}}

.contact-box {{
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 40px;
    margin-top: 25px;
}}

.footer {{
    border-top: 1px solid var(--border);
    padding-top: 25px;
    margin-top: 80px;
    font-family: 'DM Mono', monospace;
    font-size: 11px;
    color: var(--muted);
}}

/* Regular buttons + link buttons */
div.stButton > button,
div.stLinkButton > a {{
    border-radius: 8px !important;
    background-color: var(--button-bg) !important;
    color: var(--button-text) !important;
    border: 1px solid var(--button-border) !important;
    font-weight: 600 !important;
    padding: 10px 20px;
    transition: all 0.2s ease;
}}

div.stButton > button:hover,
div.stLinkButton > a:hover {{
    background-color: var(--button-hover) !important;
    color: var(--button-text) !important;
    border-color: var(--accent) !important;
}}

/* ---------------- PROJECT HOVER DESIGN ---------------- */

.project-item {{
    position: relative;
    padding: 25px 22px;
    margin-bottom: 12px;
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    min-height: 125px;
    overflow: hidden;
    transition: all 0.3s ease;
}}

.project-item:hover {{
    border-color: var(--accent);
    transform: translateY(-3px);
}}

.project-heading {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
    font-size: 21px;
    font-weight: 700;
    letter-spacing: -0.7px;
    margin-bottom: 14px;
}}

.project-arrow {{
    color: var(--accent);
    font-size: 18px;
    transition: transform 0.3s ease;
}}

.project-item:hover .project-arrow {{
    transform: translate(4px, -4px);
}}

.project-tech {{
    display: flex;
    flex-wrap: wrap;
    gap: 7px;
}}

.project-tech span {{
    font-family: 'DM Mono', monospace;
    font-size: 10px;
    padding: 5px 9px;
    border: 1px solid var(--border);
    border-radius: 5px;
    color: var(--muted);
}}

.project-reveal {{
    max-height: 0;
    opacity: 0;
    overflow: hidden;
    transition: all 0.35s ease;
}}

.project-item:hover .project-reveal {{
    max-height: 180px;
    opacity: 1;
    margin-top: 17px;
}}

.project-description {{
    font-size: 13px;
    line-height: 1.8;
    color: var(--muted);
}}

.project-links {{
    display: flex;
    flex-wrap: wrap;
    gap: 18px;
    margin-top: 12px;
    font-size: 11px;
    font-weight: 700;
}}

/* Mobile fallback: always show descriptions and links */

@media (hover: none) {{
    .project-reveal {{
        max-height: 180px;
        opacity: 1;
        margin-top: 17px;
    }}
}}

@media (max-width: 640px) {{
    .hero {{
        padding: 65px 0 55px 0;
    }}

    .hero-title {{
        letter-spacing: -2px;
    }}

    .project-item {{
        padding: 20px 16px;
    }}

    .project-heading {{
        font-size: 17px;
    }}

    .contact-box {{
        padding: 25px;
    }}
}}

</style>
""", unsafe_allow_html=True)


# ---------------- NAVIGATION ---------------- #

nav1, nav2 = st.columns([5, 1])

with nav1:
    st.markdown(
        f'<div class="logo">{NAME.split()[0]}<span>.</span></div>',
        unsafe_allow_html=True
    )

with nav2:
    label = "☀️ Light" if dark else "🌙 Dark"

    if st.button(label, use_container_width=True):
        st.session_state.theme = "light" if dark else "dark"
        st.rerun()

st.markdown("""
<div class="nav">
    <div class="mono">PORTFOLIO / 2026</div>
    <div class="mono">AVAILABLE FOR OPPORTUNITIES ✳</div>
</div>
""", unsafe_allow_html=True)


# ---------------- HERO ---------------- #

st.markdown(f"""
<div class="hero">

<div class="eyebrow">HELLO WORLD. I'M {NAME.upper()} ✳</div>

<h1 class="hero-title">
Building things<br>
with data & <span class="italic">curiosity.</span>
</h1>

<div class="hero-desc">
I'm a <b>{ROLE}</b> passionate about building intelligent, data-driven solutions that solve real-world problems. With experience supporting <b>{SECOND_ROLE}</b> and <b>{THIRD_ROLE}</b> workflows, I work across the data lifecycle — from data processing and analysis to machine learning model development and AI-powered applications.
<br><br>
Part analytical thinker, part creative problem solver,
and full-time enemy of unnecessary manual work.
</div>

<div class="hero-note">
PYTHON &nbsp;·&nbsp; DATA &nbsp;·&nbsp; MACHINE LEARNING &nbsp;·&nbsp; BUILDING COOL STUFF
</div>

</div>
""", unsafe_allow_html=True)

b1, b2, b3 = st.columns([1, 1, 4])

with b1:
    st.link_button("GitHub ↗", GITHUB, use_container_width=True)

with b2:
    st.link_button("LinkedIn ↗", LINKEDIN, use_container_width=True)


# ---------------- PROJECTS ---------------- #

# ---------------- PROJECTS ---------------- #

st.markdown("""
<div class="section">
    <div class="mono">01 / SELECTED WORK</div>
    <div class="section-title">Things I've built.</div>
    <div class="section-desc">
        A collection of experiments, ideas and occasional existential debugging crises.
    </div>
</div>
""", unsafe_allow_html=True)

cols = st.columns(2, gap="medium")

for i, project in enumerate(PROJECTS):

    with cols[i % 2]:

        tech_html = "".join(
            f'<span>{tech}</span>'
            for tech in project["tech"]
        )

        demo = project["demo"].strip()
        github = project["github"].strip()

        demo_link = (
            f'<a href="{demo}" target="_blank">↗ Live Demo</a>'
            if demo and demo != "enter project link here"
            else ""
        )

        github_link = (
            f'<a href="{github}" target="_blank">↗ GitHub</a>'
            if github and github != "enter github link here"
            else ""
        )

        card_html = f"""
<div class="project-item">
    <div class="project-heading">
        <span>{project['name']}</span>
        <span class="project-arrow">↗</span>
    </div>

    <div class="project-tech">
        {tech_html}
    </div>

    <div class="project-reveal">
        <div class="project-description">
            {project['description']}
        </div>

        <div class="project-links">
            {demo_link}
            {github_link}
        </div>
    </div>
</div>
"""

        st.html(card_html)


# ---------------- WORK EXPERIENCE ---------------- #

# ---------------- WORK EXPERIENCE ---------------- #

st.markdown("""
<div class="section">
    <div class="mono">02 / PROFESSIONAL JOURNEY</div>
    <div class="section-title">Five years. One journey.</div>
    <div class="section-desc">
        Building with data, exploring AI, and continuously expanding
        what I can do with technology.
    </div>
</div>
""", unsafe_allow_html=True)


experience_css = """
<style>
.experience-card {
    background: #191B20;
    border: 1px solid #303139;
    border-radius: 14px;
    padding: 30px;
    margin-top: 20px;
}

.experience-top {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    flex-wrap: wrap;
    gap: 12px;
    margin-bottom: 24px;
}

.experience-company {
    font-family: 'DM Sans', sans-serif;
    font-size: 25px;
    font-weight: 700;
    color: #F4F1EB;
}

.experience-role {
    color: #A3A3AD;
    font-size: 14px;
    margin-top: 5px;
}

.experience-duration {
    font-family: 'DM Mono', monospace;
    color: #C3F56B;
    font-size: 12px;
    border: 1px solid #C3F56B;
    padding: 7px 12px;
    border-radius: 20px;
}

.experience-intro {
    color: #A3A3AD;
    font-size: 14px;
    line-height: 1.8;
    margin-bottom: 25px;
}

.experience-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 14px;
}

.experience-area {
    background: #101114;
    border: 1px solid #303139;
    border-radius: 10px;
    padding: 19px;
}

.experience-area-title {
    color: #C3F56B;
    font-family: 'DM Mono', monospace;
    font-size: 11px;
    letter-spacing: 1px;
    margin-bottom: 10px;
}

.experience-area-desc {
    color: #F4F1EB;
    font-size: 13px;
    line-height: 1.8;
}

.experience-impact {
    border-top: 1px solid #303139;
    margin-top: 25px;
    padding-top: 22px;
}

.impact-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 15px;
}

.impact-number {
    color: #C3F56B;
    font-size: 30px;
    font-weight: 700;
    font-family: 'DM Sans', sans-serif;
}

.impact-label {
    color: #A3A3AD;
    font-size: 12px;
    margin-top: 4px;
}

@media (max-width: 600px) {
    .experience-grid {
        grid-template-columns: 1fr;
    }
    .experience-card {
        padding: 20px;
    }
}
</style>
"""

experience_html = """
<div class="experience-card">

    <div class="experience-top">
        <div>
            <div class="experience-company">Accenture</div>
            <div class="experience-role">
                Data Science & Engineering · Analytics · AI/ML
            </div>
        </div>

        <div class="experience-duration">
            Nov 2020 — Feb 2026
        </div>
    </div>

    <div class="experience-intro">
        Over five years of working across data science, engineering,
        analytics and machine learning — building data pipelines,
        transforming raw data into business-ready insights,
        and exploring practical applications of AI.
    </div>

    <div class="experience-grid">

        <div class="experience-area">
            <div class="experience-area-title">01 / DATA ENGINEERING</div>
            <div class="experience-area-desc">
                Built and maintained 6+ ETL/ELT pipelines using
                SSIS, Azure Data Factory and Databricks.
                Worked with 20+ datasets and automated
                large-scale data processing workflows.
            </div>
        </div>

        <div class="experience-area">
            <div class="experience-area-title">02 / DATA ANALYTICS</div>
            <div class="experience-area-desc">
                Developed SQL transformations, optimised queries,
                performed data quality checks and built
                Databricks BI dashboards for leadership.
            </div>
        </div>

        <div class="experience-area">
            <div class="experience-area-title">03 / MACHINE LEARNING</div>
            <div class="experience-area-desc">
                Developed predictive models using curated datasets,
                covering feature engineering, model selection,
                evaluation and deployment workflows.
            </div>
        </div>

        <div class="experience-area">
            <div class="experience-area-title">04 / GENERATIVE AI</div>
            <div class="experience-area-desc">
                Exploring LLM applications, RAG architectures
                and AI-powered automation to build
                practical intelligent solutions.
            </div>
        </div>

    </div>

    <div class="experience-impact">
        <div class="experience-area-title">SELECTED IMPACT</div>

        <div class="impact-grid">
            <div>
                <div class="impact-number">300K+</div>
                <div class="impact-label">Daily records processed</div>
            </div>

            <div>
                <div class="impact-number">78%</div>
                <div class="impact-label">
                    Reduction in pipeline runtime
                </div>
            </div>
        </div>
    </div>

</div>
"""

# Combine CSS and HTML into one block
experience_block = experience_css + experience_html

# Render using Streamlit HTML renderer
st.html(experience_block)



# ---------------- SKILLS ---------------- #


# ---------------- SKILLS ---------------- #

st.markdown("""
<div class="section">
    <div class="mono">03 / MY TOOLKIT</div>
    <div class="section-title">Tools of the trade.</div>
    <div class="section-desc">
        My current arsenal. Not claiming to know everything. Yet.
    </div>
</div>
""", unsafe_allow_html=True)

skills = [
    ("01", "PROGRAMMING", "Python · SQL · Git · APIs"),
    ("02", "DATA ANALYTICS", "Pandas · NumPy · Excel · Power BI"),
    ("03", "MACHINE LEARNING", "Scikit-learn · Model Evaluation · Feature Engineering"),
    ("04", "VISUALIZATION", "Plotly · Matplotlib · Seaborn"),
    ("05", "DEPLOYMENT", "Azure · AWS · Streamlit · GitHub · Cloud"),
    ("06", "CURRENT OBSESSION", "AI · Automation · Learning new things")
]

skill_cols = st.columns(3)

for i, (number, title, desc) in enumerate(skills):

    with skill_cols[i % 3]:

        skill_card_html = f"""
        <div class="skill-card">
            <div class="mono">{number}</div>
            <div class="skill-heading">{title}</div>
            <div class="skill-text">{desc}</div>
        </div>
        """

        st.html(skill_card_html)



# ---------------- ABOUT ---------------- #
# ---------------- ABOUT ---------------- #

about_html = """
<div class="section">
    <div class="mono">04 / A LITTLE ABOUT ME</div>
    <div class="section-title">The human behind the code.</div>
</div>

<div class="about-box">
    I'm someone who likes asking questions, exploring patterns
    and finding interesting ways to solve problems.

    <br><br>

    I enjoy working at the intersection of technology,
    data and creativity. I believe the best projects aren't
    just technically impressive — they actually solve something.

    <br><br>

    When I'm not building projects, I'm probably learning
    something new, overthinking an idea or wondering why
    a perfectly fine piece of code suddenly stopped working.

    <div class="quote">
        "Making data make sense. One questionable
        Google search at a time."
    </div>
</div>
"""

st.html(about_html)


# ---------------- CONTACT ---------------- #

st.markdown("""
<div class="section">
    <div class="mono">05 / SAY HELLO</div>
    <div class="section-title">Have something interesting?</div>
</div>

<div class="contact-box">
    <div style="font-size:32px;font-weight:800;letter-spacing:-2px">
        Let's build something<br>worth talking about.
    </div>
    <p style="color:var(--muted);margin-top:15px">
        Open to opportunities, collaborations,
        interesting problems and good conversations.
    </p>
</div>
""", unsafe_allow_html=True)

c1, c2, c3 = st.columns(3)

with c1:
    st.link_button(
        "✉ Email me",
        f"mailto:{EMAIL}",
        use_container_width=True
    )

with c2:
    st.link_button(
        "LinkedIn ↗",
        LINKEDIN,
        use_container_width=True
    )

with c3:
    if RESUME != "enter resume link here":
        st.link_button(
            "Download Resume ↗",
            RESUME,
            use_container_width=True
        )
    else:
        st.button(
            "Resume coming soon",
            disabled=True,
            use_container_width=True
        )


# ---------------- FOOTER ---------------- #

st.markdown(f"""
<div class="footer">
    <div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:10px">
        <span>© 2026 {NAME.upper()}</span>
        <span>MADE WITH PYTHON, COFFEE & QUESTIONABLE SLEEP SCHEDULES.</span>
    </div>
    <div style="margin-top:15px;color:var(--accent)">
        THANKS FOR SCROLLING. YOU HAVE EXCELLENT TASTE.
    </div>
</div>
""", unsafe_allow_html=True)
