import streamlit as st
import streamlit.components.v1 as components
from PIL import Image
import datetime
import requests
import base64
from streamlit_lottie import st_lottie

# ---- Helper to load Lottie animation ----
def load_lottieurl(url: str):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()

# ---- PAGE CONFIG ----
st.set_page_config(page_title="Edubuddy", layout="wide")

# ---- BACKGROUND ----
def set_bg(image_file):
    with open(image_file, "rb") as f:
        data = f.read()
    encoded = base64.b64encode(data).decode()
    css = f"""
    <style>
    [data-testid="stAppViewContainer"] {{
        background-image: url("data:image/jpg;base64,{encoded}");
        background-size: cover;
        background-position: center;
    }}
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

set_bg("/Users/vinod/Desktop/colleg/digital-sphere-with-rays-burst-explosion/sl_122319_26350_11.jpg")

# ---- Lottie Animations ----
animations = {
    "landing": "https://assets10.lottiefiles.com/packages/lf20_cg3nj0oy.json",   # Robot welcome
    "dashboard": "https://assets2.lottiefiles.com/packages/lf20_jcikwtux.json", # Fireworks
    "progress": "https://assets1.lottiefiles.com/packages/lf20_jtbfg2nb.json",  # Progress chart
    "quizzes": "https://assets2.lottiefiles.com/packages/lf20_myejiggj.json",   # Quiz animation
    "rewards": "https://assets2.lottiefiles.com/packages/lf20_jtbfg2nb.json",   # Rewards/Trophy
    "feedback": "https://assets10.lottiefiles.com/packages/lf20_n1a3uo3s.json", # Feedback
    "goals": "https://assets10.lottiefiles.com/packages/lf20_w51pcehl.json",    # Task list
    "profile": "https://assets10.lottiefiles.com/packages/lf20_jtbfg2nb.json"   # Profile avatar
}

# ---- PAGE STATE ----
if "page" not in st.session_state:
    st.session_state.page = "landing"

# ------------------ LANDING PAGE ------------------
if st.session_state.page == "landing":
    st.markdown(
        "<h1 style='text-align:center; color:#00FFFF;'>🤖 Let's move into a better future of yours together with <b>Edubuddy</b></h1>",
        unsafe_allow_html=True
    )

    landing_html = f"""
    <div style="display: flex; justify-content: center; align-items: center; height: 400px;">
        <lottie-player src="{animations['landing']}"
        background="transparent" speed="1" style="width: 350px; height: 350px;" loop autoplay>
        </lottie-player>
    </div>
    <script src="https://unpkg.com/@lottiefiles/lottie-player@latest/dist/lottie-player.js"></script>
    """
    components.html(landing_html, height=400)

    if st.button("🚀 Login / Sign Up"):
        st.session_state.page = "signup"

# ------------------ SIGN-UP PAGE ------------------
elif st.session_state.page == "signup":
    st.title("Sign Up / Login")

    with st.form("signup_form"):
        name = st.text_input("Name")
        clas = st.text_input("Class")
        contact = st.text_input("Contact Number")
        email = st.text_input("Email ID")
        dob = st.date_input("Date of Birth", value=datetime.date(2005, 1, 1))
        desc = st.text_input("Describe yourself in one word")
        avatar = st.file_uploader("Upload your Profile Picture / Avatar", type=["jpg","png"])

        submitted = st.form_submit_button("Submit")
        if submitted:
            st.session_state.user = name
            st.session_state.class_ = clas
            st.session_state.contact = contact
            st.session_state.email = email
            st.session_state.dob = dob
            st.session_state.desc = desc
            st.session_state.avatar = avatar if avatar else None
            st.session_state.page = "dashboard"

# ------------------ DASHBOARD ------------------
elif st.session_state.page == "dashboard":
    st.header(f"Hello {st.session_state.user} 👋, welcome to your Dashboard!")

    st.sidebar.subheader("👤 Profile")
    if "avatar" in st.session_state and st.session_state.avatar is not None:
        img = Image.open(st.session_state.avatar)
        st.sidebar.image(img, width=100, caption=st.session_state.user)
    else:
        st.sidebar.write("No avatar uploaded")

    st.sidebar.write(f"**Class:** {st.session_state.class_}")
    st.sidebar.write(f"**Email:** {st.session_state.email}")

    menu = st.sidebar.radio("📌 Navigate", 
        ["Dashboard", "My Progress", "Quizzes", "Rewards", "Feedback", "Goals", "Profile"])

    # Select the right animation based on menu
    page_key = menu.lower().replace(" ", "")
    if page_key in animations:
        animation_html = f"""
        <div style="display: flex; justify-content: center; align-items: center; height: 250px;">
            <lottie-player src="{animations[page_key]}"
            background="transparent" speed="1" style="width: 250px; height: 250px;" loop autoplay>
            </lottie-player>
        </div>
        <script src="https://unpkg.com/@lottiefiles/lottie-player@latest/dist/lottie-player.js"></script>
        """
        components.html(animation_html, height=300)

    # ---- Main Sections ----
    if menu == "Dashboard":
        st.subheader("🎯 Daily Challenges / Goals")
        st.write("✅ Complete quizzes to increase your streak and unlock rewards!")

    elif menu == "My Progress":
        st.subheader("📈 My Progress")
        st.progress(0.4)

    elif menu == "Quizzes":
        st.subheader("📝 Gamified Quizzes")
        st.write("Choose your subject and level (Easy → Advanced).")

    elif menu == "Rewards":
        st.subheader("🏆 Rewards & Unlocks")
        st.write("Track your badges, avatars, and quiz packs unlocked.")

    elif menu == "Feedback":
        st.subheader("💡 Teacher's Feedback")
        st.write("Here you will receive personalized performance feedback.")

    elif menu == "Goals":
        st.subheader("📌 To-Do List")
        task = st.text_input("Add a new task")
        if st.button("Add Task"):
            st.success(f"Task '{task}' added!")

    elif menu == "Profile":
        st.subheader("👤 Profile Settings")
        if "avatar" in st.session_state and st.session_state.avatar is not None:
            img = Image.open(st.session_state.avatar)
            st.image(img, width=150, caption="Your Avatar")
        st.write(f"**Name:** {st.session_state.user}")
        st.write(f"**Class:** {st.session_state.class_}")
        st.write(f"**Contact:** {st.session_state.contact}")
        st.write(f"**Email:** {st.session_state.email}")
        st.write(f"**Date of Birth:** {st.session_state.dob}")
        st.write(f"**About You:** {st.session_state.desc}")
