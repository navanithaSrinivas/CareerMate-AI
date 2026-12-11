
import streamlit as st
import os
from dotenv import load_dotenv
from google import genai
from pypdf import PdfReader


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="CareerMate AI",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# 2. PREMIUM PURPLE THEME
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.stApp {
    background:
        radial-gradient(ellipse at 15% 5%, #29205a 0%, transparent 35%),
        radial-gradient(ellipse at 90% 90%, #211849 0%, transparent 35%),
        #0b1020;
    color: #f5f3ff;
    font-family: 'Inter', sans-serif;
}

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #17142f, #101020);
    border-right: 1px solid #39305f;
}

h1, h2, h3 {
    color: #f5f3ff !important;
    font-weight: 700 !important;
}

p, label, .stMarkdown {
    color: #dedaf0;
}

.hero-box {
    background: linear-gradient(115deg, #302467, #1c1738 65%, #211d46);
    border: 1px solid #7660bb;
    border-radius: 24px;
    padding: 48px 42px;
    margin: 8px 0 30px 0;
    box-shadow: 0 15px 45px rgba(0,0,0,0.25);
}

.hero-tag {
    display: inline-block;
    background: rgba(176, 143, 255, 0.13);
    color: #c9adff;
    border: 1px solid rgba(176, 143, 255, 0.3);
    border-radius: 30px;
    padding: 8px 15px;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-bottom: 20px;
}

.hero-title {
    font-size: clamp(36px, 5vw, 58px);
    line-height: 1.12;
    font-weight: 800;
    color: white;
    letter-spacing: -2px;
    margin: 0 0 16px 0;
}

.hero-title span {
    background: linear-gradient(90deg, #c7a6ff, #8e9bff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-description {
    color: #d0cee5;
    font-size: 16px;
    line-height: 1.8;
    max-width: 650px;
}

.hero-footer {
    color: #c6aaff;
    font-size: 12px;
    margin-top: 28px;
    letter-spacing: 0.5px;
}

.feature-card {
    background: linear-gradient(145deg, #211d40, #17172f);
    border: 1px solid #39345f;
    border-radius: 18px;
    padding: 23px;
    min-height: 155px;
    transition: 0.2s ease;
    margin-bottom: 12px;
}

.feature-card:hover {
    border-color: #9b7ce5;
    background: linear-gradient(145deg, #30265b, #1c1a3b);
}

.feature-icon {
    font-size: 27px;
    margin-bottom: 12px;
}

.feature-title {
    font-size: 17px;
    font-weight: 700;
    color: #ffffff;
    margin-bottom: 7px;
}

.feature-description {
    color: #bdb9d5;
    font-size: 13px;
    line-height: 1.6;
}

.section-label {
    color: #bda5ff;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
}

.stButton > button {
    background: linear-gradient(100deg, #7656df, #596fe0);
    color: white;
    border: 1px solid #8873df;
    border-radius: 11px;
    padding: 11px 16px;
    font-weight: 700;
    transition: 0.2s ease;
}

.stButton > button:hover {
    border-color: #d4bdff;
    color: white;
    transform: translateY(-1px);
}

.stTextInput input,
.stTextArea textarea {
    background: #191d38;
    color: white;
    border: 1px solid #555080;
    border-radius: 10px;
}

.stSelectbox div[data-baseweb="select"] > div {
    background: #191d38;
    border-color: #555080;
    color: white;
}

.stFileUploader section {
    background: #191d38;
    border: 1px dashed #7660bb;
    border-radius: 14px;
}

div[data-testid="stChatMessage"] {
    background: #191d38;
    border: 1px solid #37305f;
    border-radius: 14px;
    padding: 12px;
}

div[data-testid="stMetric"] {
    background: #211d40;
    border: 1px solid #39345f;
    border-radius: 13px;
    padding: 15px;
}

hr {
    border-color: #39345f;
}
.chat-link {
    display: inline-block;
    background: linear-gradient(90deg, #8b5cf6, #6366f1);
    color: white !important;
    padding: 10px 20px;
    border-radius: 10px;
    text-decoration: none !important;
    font-weight: 600;
    margin-bottom: 20px;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. GEMINI CONFIGURATION
# ==========================================

load_dotenv()

try:
    api_key = st.secrets["GEMINI_API_KEY"]
except Exception:
    api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("Gemini API key not found. Please check your .env file.")
    st.stop()

client = genai.Client(api_key=api_key)

CHAT_MODEL = "gemini-3.5-flash-lite"
CAREER_MODEL = "gemini-4-hydrogen"


# ==========================================
# 4. SESSION STATE
# ==========================================

PAGES = [
    "Resume Analyzer",
    "Skills Roadmap",
    "Career Chatbot",
    "Interview Preparation"
]

if "active_page" not in st.session_state:
    st.session_state.active_page = "Dashboard"

if "workspace_selector" not in st.session_state:
    st.session_state.workspace_selector = "Resume Analyzer"

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "resume_result" not in st.session_state:
    st.session_state.resume_result = None

if "interview_result" not in st.session_state:
    st.session_state.interview_result = None

if "roadmap_result" not in st.session_state:
    st.session_state.roadmap_result = None


def navigate_to(page):
    st.session_state.active_page = page

    if page in PAGES:
        st.session_state.workspace_selector = page


def select_workspace():
    st.session_state.active_page = st.session_state.workspace_selector


def get_response(model, prompt):
    response = client.models.generate_content(
        model=model,
        contents=prompt
    )

    if not response.text:
        raise ValueError("The AI returned an empty response.")

    return response.text


# ==========================================
# 5. SIDEBAR
# ==========================================
if st.query_params.get("dashboard") == "1":
    st.session_state.active_page = "Dashboard"
    st.query_params.clear()
with st.sidebar:
    page = st.session_state.active_page

    st.markdown("""
    <a href="?dashboard=1" target="_self" class="brand-link">
         <div class="sidebar-brand">
             <h2>✦ CareerMate AI</h2>
             <p>Your Personal Career Assistant</p>
        </div>
    </a>
    """, unsafe_allow_html=True)

    st.button(
        "🏠  DASHBOARD",
        key="dashboard_button",
        on_click=navigate_to,
        args=("Dashboard",),
        use_container_width=True,
        type="primary"
    )

    st.markdown("---")

    st.markdown("### YOUR WORKSPACE")

    st.radio(
         "Choose a workspace",
         PAGES,
         key="workspace_selector",
         on_change=select_workspace,
         label_visibility="collapsed"
   )
    st.divider()

    st.markdown("### ✨ Career Toolkit")

    st.markdown("""
    🤖 AI Career Guidance

    📄 Resume Analysis

    🎯 Interview Preparation

    🗺️ Career Roadmaps
    """)

    st.divider()

    st.markdown(
        "<p style='color:#a99bcf;font-size:12px;'>"
        "✦ Powered by Google Gemini AI"
        "</p>",
        unsafe_allow_html=True
    )


# ==========================================
# 6. CAREER CHATBOT HOME
# ==========================================

if page == "Dashboard":

    st.markdown("""
    <div class="hero-box">
        <div class="hero-tag">
            ✦ YOUR PERSONAL AI CAREER ASSISTANT
        </div>
        <div class="hero-title">
            Build Your Future<br>
            <span>With Intelligence.</span>
        </div>
        <div class="hero-description">
            Discover your potential, sharpen your skills and
            prepare for your dream career — all in one place.
        </div>
        <div class="hero-footer">
            ✦ Powered by Google Gemini
            &nbsp;&nbsp; ● AI Assistant Online
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<p class="section-label">YOUR PERSONAL WORKSPACE</p>',
        unsafe_allow_html=True
    )

    st.header("Explore Your Career Toolkit")
    st.caption("Everything you need to take the next step in your career.")
    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">📄</div>
            <div class="feature-title">Resume Analyzer</div>
            <div class="feature-description">
                Analyze your PDF resume, discover strengths
                and get actionable improvement suggestions.
            </div>
        </div>
        """, unsafe_allow_html=True)
        st.button(
            "Open Resume Analyzer →",
            key="home_resume",
            on_click=navigate_to,
            args=("Resume Analyzer",)
        )

        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🗺️</div>
            <div class="feature-title">Skills Roadmap</div>
            <div class="feature-description">
                Generate a personalized six-month learning
                plan based on your career ambitions.
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.button(
            "Build My Roadmap →",
            key="home_roadmap",
            on_click=navigate_to,
            args=("Skills Roadmap",)
        )

    with col2:

        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🤖</div>
            <div class="feature-title">AI Career Chatbot</div>
            <div class="feature-description">
                Get instant guidance about careers, skills,
                education and professional development.
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.button(
            "Chat with AI →",
            key="home_chat",
            on_click=navigate_to,
            args=("Career Chatbot",)
        )
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🎯</div>
            <div class="feature-title">Interview Preparation</div>
            <div class="feature-description">
                Generate role-specific interview questions
                and practice for your next opportunity.
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.button(
            "Start Preparation →",
            key="home_interview",
            on_click=navigate_to,
            args=("Interview Preparation",)
        )
    st.divider()


elif page == "Career Chatbot":

    st.header("💬 Chat with CareerMate AI")

    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    user_prompt = st.chat_input(
        "Ask CareerMate about careers, skills, internships..."
    )

    if user_prompt:

        st.session_state.chat_history.append({
            "role": "user",
            "content": user_prompt
        })

        with st.chat_message("user"):
            st.markdown(user_prompt)

        with st.chat_message("assistant"):

            with st.spinner("CareerMate is thinking..."):

                try:
                    prompt = f"""
                    You are CareerMate AI, an intelligent and
                    professional career guidance assistant.

                    Help users with:
                    - Career planning
                    - Resume improvement
                    - Technical skills
                    - Internships and placements
                    - Interview preparation
                    - Professional development

                    Give detailed, practical and beginner-friendly
                    answers. Use headings and examples when useful.

                    User question:
                    {user_prompt}
                    """

                    answer = get_response(CHAT_MODEL, prompt)

                    st.markdown(answer)

                    st.session_state.chat_history.append({
                        "role": "assistant",
                        "content": answer
                    })

                except Exception as e:
                    st.error(f"Chatbot error: {e}")

    if st.session_state.chat_history:
        if st.button("Clear Chat History", key="clear_chat"):
            st.session_state.chat_history = []
            st.rerun()    
# ==========================================
# 7. RESUME ANALYZER
# ==========================================

elif page == "Resume Analyzer":

    st.markdown(
        '<p class="section-label">CAREER TOOL 01</p>',
        unsafe_allow_html=True
    )

    st.title("📄 AI Resume Analyzer")

    st.write(
        "Upload your resume and receive detailed AI-powered feedback."
    )

    st.markdown("""
    <div class="feature-card">
        <div class="feature-title">Your resume, professionally reviewed.</div>
        <div class="feature-description">
            Discover your strengths, identify improvement areas
            and explore career opportunities.
        </div>
    </div>
    """, unsafe_allow_html=True)

    uploaded_file = st.file_uploader(
        "Upload your resume (PDF)",
        type=["pdf"]
    )

    if uploaded_file and st.button("✨ Analyze My Resume"):

        with st.spinner("CareerMate is reviewing your resume..."):

            try:
                reader = PdfReader(uploaded_file)

                resume_text = "\n".join(
                    page.extract_text() or ""
                    for page in reader.pages
                )

                if not resume_text.strip():
                    st.warning(
                        "No readable text found in this PDF. "
                        "Please upload a text-based PDF."
                    )

                else:

                    prompt = f"""
                    Act as an expert professional resume reviewer.

                    Analyze the following resume thoroughly.

                    Provide these sections:

                    1. Overall Resume Assessment
                    2. Key Strengths
                    3. Weaknesses and Missing Information
                    4. Technical and Soft Skills Identified
                    5. ATS Friendliness and Formatting Suggestions
                    6. Specific Improvements
                    7. Suitable Job Roles and Career Opportunities
                    8. A final action plan to improve the resume

                    Be specific and explain your recommendations.

                    RESUME:
                    {resume_text}
                    """

                    result = get_response(CAREER_MODEL, prompt)

                    st.session_state.resume_result = result

                    st.success("Resume analysis completed!")

            except Exception as e:
                st.error(f"Resume analysis error: {e}")

    if st.session_state.resume_result:

        st.divider()
        st.subheader("✨ Your Resume Analysis")
        st.markdown(st.session_state.resume_result)


# ==========================================
# 8. INTERVIEW PREPARATION
# ==========================================

elif page == "Interview Preparation":

    st.markdown(
        '<p class="section-label">CAREER TOOL 02</p>',
        unsafe_allow_html=True
    )

    st.title("🎯 Interview Preparation")

    st.write(
        "Prepare for your dream job with AI-generated interview questions."
    )

    st.markdown("""
    <div class="feature-card">
        <div class="feature-title">Practice with confidence.</div>
        <div class="feature-description">
            Generate questions tailored to your target role
            and experience level.
        </div>
    </div>
    """, unsafe_allow_html=True)

    role = st.text_input(
        "Target job role",
        placeholder="Example: Python Developer"
    )

    experience = st.selectbox(
        "Experience level",
        ["Fresher", "Student", "Intern", "1-2 Years", "3+ Years"]
    )

    difficulty = st.selectbox(
        "Question difficulty",
        ["Beginner", "Intermediate", "Advanced", "Mixed"]
    )

    if st.button("✨ Generate Interview Questions"):

        if not role.strip():
            st.warning("Please enter a job role.")

        else:

            with st.spinner("Preparing your interview questions..."):

                try:

                    prompt = f"""
                    Act as an experienced technical interviewer.

                    Generate 5 high-quality interview questions.

                    Job role: {role}
                    Experience: {experience}
                    Difficulty: {difficulty}

                    Include:
                    1. Technical questions
                    2. Conceptual questions
                    3. Practical scenario-based questions
                    4. Problem-solving questions
                    5. HR or behavioral questions

                    For each question:
                    - Explain what the interviewer expects.
                    - Give important points to include in an answer.
                    - Provide a sample answer where appropriate.

                    Keep the questions relevant to the role.
                    """

                    result = get_response(CAREER_MODEL, prompt)

                    st.session_state.interview_result = result

                    st.success("Your interview questions are ready!")

                except Exception as e:
                    st.error(f"Interview error: {e}")

    if st.session_state.interview_result:

        st.divider()
        st.subheader("Your Interview Practice Set")
        st.markdown(st.session_state.interview_result)


# ==========================================
# 9. SKILLS ROADMAP
# ==========================================

elif page == "Skills Roadmap":

    st.markdown(
        '<p class="section-label">CAREER TOOL 03</p>',
        unsafe_allow_html=True
    )

    st.title("🗺️ AI Skills Roadmap Generator")

    st.write(
        "Build a personalized learning roadmap for your career goal."
    )

    st.markdown("""
    <div class="feature-card">
        <div class="feature-title">Turn your ambition into a plan.</div>
        <div class="feature-description">
            Discover what to learn, which projects to build
            and how to prepare for your target career.
        </div>
    </div>
    """, unsafe_allow_html=True)

    career_goal = st.text_input(
        "What is your career goal?",
        placeholder="Example: Become an AI Engineer"
    )

    current_level = st.selectbox(
        "Your current skill level",
        [
            "Complete Beginner",
            "Beginner",
            "Intermediate",
            "Advanced"
        ]
    )

    hours = st.selectbox(
        "How much time can you study daily?",
        ["1 hour", "2 hours", "3 hours", "4+ hours"]
    )

    if st.button("✨ Generate My Roadmap"):

        if not career_goal.strip():
            st.warning("Please enter your career goal.")

        else:

            with st.spinner("Creating your personalized roadmap..."):

                try:

                    prompt = f"""
                    Act as an expert career mentor and learning planner.

                    Create a practical six-month learning roadmap.

                    Career goal: {career_goal}
                    Current level: {current_level}
                    Available study time: {hours} daily

                    Organize the plan month by month.

                    Include:
                    1. Topics to learn
                    2. Skills to develop
                    3. Practical exercises
                    4. Mini projects
                    5. Recommended tools
                    6. Portfolio projects
                    7. Career preparation tips
                    8. Monthly milestones

                    Make the roadmap realistic, structured
                    and suitable for the user's current level.
                    """

                    result = get_response(CAREER_MODEL, prompt)

                    st.session_state.roadmap_result = result

                    st.success("Your personalized roadmap is ready!")

                except Exception as e:
                    st.error(f"Roadmap error: {e}")

    if st.session_state.roadmap_result:

        st.divider()
        st.subheader("Your Six-Month Career Roadmap")
        st.markdown(st.session_state.roadmap_result)
