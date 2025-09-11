import streamlit.components.v1 as components
import streamlit as st
from PIL import Image
import datetime
import requests
import base64

# ---- PAGE CONFIG ----
st.set_page_config(page_title="Edubuddy", layout="wide")

# ✅ Load Lottie Player JS once (global fix for animations)
st.markdown("""
<script src="https://unpkg.com/@lottiefiles/lottie-player@latest/dist/lottie-player.js"></script>
""", unsafe_allow_html=True)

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

set_bg("/Users/vinod/Desktop/colleg/digital-sphere-with-rays-burst-explosion/sl_122319_26350_11.jpg")   # 👈 replace with your actual file name

# ---- PAGE STATE ----
if "page" not in st.session_state:
    st.session_state.page = "landing"

# ------------------ LANDING PAGE ------------------
if st.session_state.page == "landing":
    st.markdown(
        "<h1 style='text-align:center; color:#00FFFF;'>🤖 Let's move into a better future of yours together with <b>Edubuddy</b></h1>",
        unsafe_allow_html=True
    )

    # Transparent Lottie animation
    landing_html = """
    <lottie-player src="https://assets10.lottiefiles.com/packages/lf20_cg3nj0oy.json"
    background="transparent" speed="1" style="width: 300px; height: 300px;" loop autoplay>
    </lottie-player>
    """
    components.html(landing_html, height=350, width=350)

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
            # Save user details into session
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

    # 🎉 Fireworks animation
    fireworks_html = """
    <lottie-player src="https://assets2.lottiefiles.com/packages/lf20_jcikwtux.json"
    background="transparent" speed="1" style="width: 250px; height: 250px;" loop autoplay>
    </lottie-player>
    """
    components.html(fireworks_html, height=300, width=300)

    # ---- Sidebar with mini-profile ----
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

    # ---- Main Sections ----
    if menu == "Dashboard":
        st.subheader("🎯 Daily Challenges / Goals")
        st.write("✅ Complete quizzes to increase your streak and unlock rewards!")

    elif menu == "My Progress":
        st.subheader("📈 My Progress")
        st.progress(0.4)  # Example progress bar

    elif menu == "Quizzes":
        st.subheader("📝 Gamified Quizzes")
        quiz_html = """
        <lottie-player src="https://assets2.lottiefiles.com/packages/lf20_t24tpvcu.json"
        background="transparent" speed="1" style="width: 200px; height: 200px;" loop autoplay>
        </lottie-player>
        """
        components.html(quiz_html, height=250, width=250)
        st.write("Choose your subject and level (Easy → Advanced).")

    elif menu == "Rewards":
        st.subheader("🏆 Rewards & Unlocks")
        rewards_html = """
        <lottie-player src="https://assets1.lottiefiles.com/packages/lf20_jtbfg2nb.json"
        background="transparent" speed="1" style="width: 200px; height: 200px;" loop autoplay>
        </lottie-player>
        """
        components.html(rewards_html, height=250, width=250)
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
