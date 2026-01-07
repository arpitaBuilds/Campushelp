import streamlit as st
from utils import load_faqs, get_response

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="CampusAssist",
    page_icon="🎓",
    layout="centered"
)

# ---------------- LOAD DATA ----------------
faqs = load_faqs()

# ---------------- SIDEBAR ----------------
st.sidebar.title("🎓 CampusAssist")
st.sidebar.markdown(
    """
    **Smart College Help Desk**  
    Get instant answers to common college-related queries.
    """
)

st.sidebar.markdown("---")
st.sidebar.subheader("📌 Available Categories")

for key in faqs.keys():
    st.sidebar.markdown(f"- {key.capitalize()}")

st.sidebar.markdown("---")
st.sidebar.markdown("👩‍💻 **Developed by:** 2nd Year Student")
st.sidebar.markdown("🚀 **Hack-O-Week Project**")

# ---------------- MAIN TITLE ----------------
st.markdown(
    """
    <h1 style='text-align: center;'>🎓 CampusAssist</h1>
    <p style='text-align: center; color: grey;'>
    Interactive College FAQ Assistant
    </p>
    """,
    unsafe_allow_html=True
)

st.markdown("---")

# ---------------- ABOUT SECTION ----------------
with st.expander("ℹ️ About This Application"):
    st.write(
        """
        **CampusAssist** is a rule-based interactive FAQ system designed to help
        students quickly get answers to common college-related questions.
        
        🔹 Covers admissions, exams, fees, scholarships, placements, and campus facilities  
        🔹 Uses keyword-based intelligent matching  
        🔹 Built with Python & Streamlit  
        🔹 Easily extendable with NLP & ML features  
        """
    )

# ---------------- QUICK CATEGORY ----------------
st.subheader("⚡ Quick Category Lookup")

category = st.selectbox(
    "Select a category",
    [key.capitalize() for key in faqs.keys()]
)

if st.button("Show Answer"):
    st.success(faqs[category.lower()]["answer"])

st.markdown("---")

# ---------------- CHAT SECTION ----------------
st.subheader("💬 Ask Your Question")

user_query = st.text_input(
    "Type your question below",
    placeholder="e.g. What is the minimum attendance required?"
)

if st.button("Get Response"):
    if user_query.strip():
        response = get_response(user_query, faqs)
        st.info(response)
    else:
        st.warning("Please enter a question first!")

# ---------------- FOOTER ----------------
st.markdown("---")
st.markdown(
    """
    <p style='text-align: center; color: grey; font-size: 14px;'>
    © 2026 CampusAssist | Built with ❤️ using Streamlit
    </p>
    """,
    unsafe_allow_html=True
)
