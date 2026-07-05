import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Reward System Application",
    page_icon="🏆",
    layout="wide"
)

# ---------------- PREMIUM CSS ----------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,700;1,600;1,700&family=Outfit:wght@300;400;500;600;700;800&display=swap');

.stApp {
    background:
        radial-gradient(circle at 5% 5%, rgba(244,213,138,0.55), transparent 28%),
        radial-gradient(circle at 95% 20%, rgba(122,78,45,0.35), transparent 28%),
        radial-gradient(circle at 50% 100%, rgba(184,134,11,0.32), transparent 35%),
        linear-gradient(135deg, #FFF7E6 0%, #EBD5A5 45%, #C9953F 100%);
    color: #2B1A10;
    font-family: 'Outfit', sans-serif;
}

.block-container {
    padding-top: 1.5rem;
}

.hero {
    background: linear-gradient(120deg, rgba(43,26,16,0.98), rgba(90,56,37,0.96), rgba(184,134,11,0.92));
    padding: 42px;
    border-radius: 34px;
    text-align: center;
    margin-bottom: 30px;
    border: 1px solid rgba(255,232,181,0.45);
    box-shadow: 0 25px 60px rgba(58,36,22,0.42);
    animation: rise 0.8s ease;
}

.hero h1 {
    font-family: 'Playfair Display', serif;
    font-size: 58px;
    font-style: italic;
    margin: 0;
    color: #FFF4DC;
    letter-spacing: 1px;
}

.hero p {
    font-family: 'Playfair Display', serif;
    font-size: 22px;
    font-style: italic;
    color: #FFE7B0;
    margin-top: 8px;
}

.login-box {
    background: rgba(255, 248, 231, 0.96);
    padding: 34px;
    border-radius: 30px;
    border: 1px solid rgba(184,134,11,0.65);
    box-shadow: 0 25px 55px rgba(90,56,37,0.28);
    animation: rise 0.9s ease;
}

.login-title {
    font-family: 'Playfair Display', serif;
    font-style: italic;
    font-size: 34px;
    color: #3A2416;
    text-align: center;
}

.login-subtitle {
    text-align: center;
    color: #5A3825;
    font-weight: 600;
    margin-bottom: 20px;
}

.premium-card {
    background: rgba(255, 248, 231, 0.94);
    padding: 28px;
    border-radius: 28px;
    border: 1px solid rgba(184,134,11,0.55);
    box-shadow: 0 16px 36px rgba(90,56,37,0.22);
    margin-bottom: 22px;
    transition: all 0.35s ease;
    animation: rise 0.75s ease;
}

.premium-card:hover {
    transform: translateY(-7px);
    box-shadow: 0 26px 55px rgba(90,56,37,0.35);
}

.dark-card {
    background: linear-gradient(135deg, #2B1A10, #5A3825, #8A5A18);
    padding: 30px;
    border-radius: 28px;
    color: #FFF4DC;
    border: 1px solid rgba(255,232,181,0.45);
    box-shadow: 0 20px 45px rgba(58,36,22,0.35);
    margin-bottom: 22px;
}

.dark-card h3,
.dark-card p,
.dark-card span {
    color: #FFF4DC !important;
}

.badge {
    display: inline-block;
    background: linear-gradient(90deg, #F4D58A, #D4A23A, #B8860B);
    color: #2B1A10;
    padding: 11px 22px;
    border-radius: 999px;
    font-weight: 900;
    box-shadow: 0 8px 22px rgba(184,134,11,0.40);
    margin: 5px;
}

section[data-testid="stSidebar"] {
    background:
        linear-gradient(180deg, #2B1A10 0%, #3A2416 45%, #5A3825 100%);
    border-right: 2px solid #B8860B;
}

section[data-testid="stSidebar"] * {
    color: #FFF4DC !important;
    font-weight: 700;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label {
    padding: 10px 12px;
    border-radius: 14px;
    transition: 0.3s;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
    background: rgba(244,213,138,0.18);
    transform: translateX(5px);
}

.stButton button {
    background: linear-gradient(90deg, #7A4E2D, #B8860B, #D4A23A);
    color: #FFF4DC !important;
    border-radius: 15px;
    border: none;
    padding: 10px 26px;
    font-weight: 900;
    transition: all 0.3s ease;
    box-shadow: 0 10px 26px rgba(184,134,11,0.38);
}

.stButton button:hover {
    transform: scale(1.05);
    box-shadow: 0 16px 36px rgba(184,134,11,0.58);
}

[data-testid="stMetric"] {
    background: rgba(255,248,231,0.94);
    border: 1px solid rgba(184,134,11,0.48);
    padding: 20px;
    border-radius: 24px;
    box-shadow: 0 14px 30px rgba(90,56,37,0.20);
    transition: 0.3s;
}

[data-testid="stMetric"]:hover {
    transform: translateY(-6px);
}

[data-testid="stMetricLabel"] {
    color: #4A2E18 !important;
    font-weight: 900;
}

[data-testid="stMetricValue"] {
    color: #8A5A18 !important;
    font-weight: 900;
}

h1, h2, h3, h4, h5, h6 {
    color: #2B1A10;
    font-weight: 800;
}

p, label, span {
    color: #3A2416;
}

a {
    color: #5A3825 !important;
    font-weight: 700;
    text-decoration: none;
}

input {
    border-radius: 14px !important;
}

[data-testid="stDataFrame"] {
    border-radius: 20px;
    overflow: hidden;
}

@keyframes rise {
    from {
        opacity: 0;
        transform: translateY(26px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}
</style>
""", unsafe_allow_html=True)

# ---------------- LOAD DATA ----------------
df = pd.read_csv("data.csv")
df.columns = df.columns.str.strip()
df = df.dropna(axis=1, how="all")

# ---------------- ADD REQUIRED FEATURES ----------------
if "Attendance" not in df.columns:
    attendance_values = [92, 85, 78, 96, 88, 91, 82, 74, 95, 89]
    df["Attendance"] = [attendance_values[i % len(attendance_values)] for i in range(len(df))]

if "Performance Score" not in df.columns:
    performance_values = [9, 8, 7, 10, 8, 9, 7, 6, 10, 8]
    df["Performance Score"] = [performance_values[i % len(performance_values)] for i in range(len(df))]

if "Feedback Rating" not in df.columns:
    feedback_values = [4.8, 4.2, 3.9, 4.9, 4.5, 4.6, 3.8, 3.5, 5.0, 4.3]
    df["Feedback Rating"] = [feedback_values[i % len(feedback_values)] for i in range(len(df))]

df["Reward Points"] = (
    df["Attendance"] * 0.4 +
    df["Performance Score"] * 10 * 0.4 +
    df["Feedback Rating"] * 10 * 0.2
).round(0).astype(int)

def assign_badge(row):
    if row["Reward Points"] >= 90:
        return "🏆 Star Performer"
    elif row["Reward Points"] >= 80:
        return "🥇 Gold Achiever"
    elif row["Reward Points"] >= 70:
        return "🥈 Silver Achiever"
    else:
        return "🌱 Rising Talent"

def assign_bonus(row):
    if row["Reward Points"] >= 90:
        return "₹5000 Bonus"
    elif row["Reward Points"] >= 80:
        return "₹3000 Bonus"
    elif row["Reward Points"] >= 70:
        return "₹1500 Bonus"
    else:
        return "Skill Growth Reward"

df["Badge"] = df.apply(assign_badge, axis=1)
df["Bonus"] = df.apply(assign_bonus, axis=1)

# ---------------- SESSION ----------------
if "login" not in st.session_state:
    st.session_state.login = False

# ---------------- LOGIN PAGE ----------------
if not st.session_state.login:

    st.markdown("""
    <div class="hero">
        <h1>🏆 RewardHub</h1>
        <p>“Where appreciation becomes motivation.”</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 1.25, 1])

    with col2:
        st.markdown('<div class="login-box">', unsafe_allow_html=True)
        st.markdown('<div class="login-title">HR Login Panel</div>', unsafe_allow_html=True)
        st.markdown('<div class="login-subtitle">Manage rewards with attendance, performance, points and badges</div>', unsafe_allow_html=True)

        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login"):
            if username == "admin" and password == "1234":
                st.session_state.login = True
                st.rerun()
            else:
                st.error("Invalid username or password")

        st.info("Username: admin | Password: 1234")
        st.markdown('</div>', unsafe_allow_html=True)

# ---------------- MAIN APP ----------------
else:

    st.sidebar.title("🏆 RewardHub")
    st.sidebar.markdown("Smart Employee Reward System")

    menu = st.sidebar.radio(
        "Navigation",
        [
            "🏠 Home",
            "👤 Employee Explorer",
            "🎁 Reward Recommendation",
            "📊 Analytics",
            "📁 Dataset"
        ]
    )

    st.sidebar.markdown("---")

    if st.sidebar.button("Logout"):
        st.session_state.login = False
        st.rerun()

    st.markdown("""
    <div class="hero">
        <h1>🏆 RewardHub</h1>
        <p>“Data-driven decisions using attendance, performance and feedback.”</p>
    </div>
    """, unsafe_allow_html=True)

    # ---------------- HOME ----------------
    if menu == "🏠 Home":

        st.subheader("✨ Executive Dashboard")

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("👥 Total Employees", len(df))
        c2.metric("📅 Avg Attendance", f"{round(df['Attendance'].mean(), 1)}%")
        c3.metric("⭐ Avg Performance", round(df["Performance Score"].mean(), 1))
        c4.metric("🏆 Avg Reward Points", round(df["Reward Points"].mean(), 1))

        st.markdown("""
        <div class="premium-card">
            <h3>About RewardHub</h3>
            <p>
            RewardHub is an intelligent HR reward recommendation system that studies employee preferences,
            attendance, performance, feedback and productivity data. It gives reward points, bonuses and
            badges to support fair and data-driven reward decisions.
            </p>
        </div>
        """, unsafe_allow_html=True)

    # ---------------- EMPLOYEE EXPLORER ----------------
    elif menu == "👤 Employee Explorer":

        st.subheader("👤 Employee Explorer")

        employee = st.selectbox("Select Employee", df["Enter your name"])
        emp = df[df["Enter your name"] == employee].iloc[0]

        col1, col2 = st.columns(2)

        with col1:
            st.markdown('<div class="premium-card">', unsafe_allow_html=True)
            st.write("### 👤 Employee Profile")
            st.write("**Name:**", emp["Enter your name"])
            st.write("**Age:**", emp["Age"])

            if "Gmail" in df.columns:
                st.markdown(
                    f"**Email:** <span style='color:#5A3825; font-weight:800;'>{emp['Gmail']}</span>",
                    unsafe_allow_html=True
                )

            st.write("**Attendance:**", f"{emp['Attendance']}%")
            st.write("**Performance Score:**", emp["Performance Score"])
            st.write("**Feedback Rating:**", emp["Feedback Rating"])
            st.write("**Reward Points:**", emp["Reward Points"])
            st.write("**Bonus:**", emp["Bonus"])
            st.write("**Reward Preference:**", emp["Reward type"])

            st.markdown(f"<span class='badge'>{emp['Badge']}</span>", unsafe_allow_html=True)
            st.markdown(f"<span class='badge'>{emp['Suggested Reward']}</span>", unsafe_allow_html=True)

            st.markdown('</div>', unsafe_allow_html=True)

        with col2:
            st.markdown('<div class="premium-card">', unsafe_allow_html=True)
            st.write("### 📊 Performance Tracking")

            performance_data = pd.Series({
                "Attendance": emp["Attendance"],
                "Performance": emp["Performance Score"] * 10,
                "Feedback": emp["Feedback Rating"] * 20,
                "Reward Points": emp["Reward Points"]
            })

            fig, ax = plt.subplots(figsize=(6, 3.5))
            performance_data.plot(kind="barh", ax=ax, color="#B8860B")
            ax.set_facecolor("#FFF4DC")
            fig.patch.set_facecolor("#FFF4DC")
            ax.set_xlabel("Score")
            ax.set_title("Attendance + Performance + Feedback")
            ax.spines["top"].set_visible(False)
            ax.spines["right"].set_visible(False)
            st.pyplot(fig)

            st.markdown('</div>', unsafe_allow_html=True)

    # ---------------- REWARD RECOMMENDATION ----------------
    elif menu == "🎁 Reward Recommendation":

        st.subheader("🎁 Reward Recommendation")

        employee = st.selectbox("Choose Employee", df["Enter your name"])
        emp = df[df["Enter your name"] == employee].iloc[0]

        st.markdown('<div class="premium-card">', unsafe_allow_html=True)
        st.write("### AI-Based Reward Decision")
        st.write("**Employee:**", emp["Enter your name"])
        st.write("**Attendance:**", f"{emp['Attendance']}%")
        st.write("**Performance Score:**", emp["Performance Score"])
        st.write("**Feedback Rating:**", emp["Feedback Rating"])
        st.write("**Reward Points:**", emp["Reward Points"])
        st.write("**Badge:**", emp["Badge"])
        st.write("**Bonus:**", emp["Bonus"])
        st.write("**Preference Category:**", emp["Reward type"])

        st.markdown(f"""
        <div class="dark-card">
            <h3>🏆 Final Suggested Reward</h3>
            <p>This reward is recommended using attendance, performance, feedback, reward points and employee preference.</p>
            <span class="badge">{emp['Suggested Reward']}</span>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Approve Reward"):
            st.success("Reward Approved Successfully!")

        st.markdown('</div>', unsafe_allow_html=True)

    # ---------------- ANALYTICS ----------------
    elif menu == "📊 Analytics":

        st.subheader("📊 Reward Analytics")

        reward_count = df["Reward type"].value_counts()
        badge_count = df["Badge"].value_counts()

        col1, col2 = st.columns(2)

        with col1:
            st.markdown('<div class="premium-card">', unsafe_allow_html=True)
            st.write("### Reward Type Count")

            fig, ax = plt.subplots(figsize=(6, 3.5))
            reward_count.plot(kind="bar", ax=ax, color="#7A4E2D")
            ax.set_facecolor("#FFF4DC")
            fig.patch.set_facecolor("#FFF4DC")
            ax.set_ylabel("Employees")
            ax.set_xlabel("Reward Type")
            ax.spines["top"].set_visible(False)
            ax.spines["right"].set_visible(False)
            st.pyplot(fig)

            st.markdown('</div>', unsafe_allow_html=True)

        with col2:
            st.markdown('<div class="premium-card">', unsafe_allow_html=True)
            st.write("### Badge Distribution")

            fig2, ax2 = plt.subplots(figsize=(6, 3.5))
            badge_count.plot(
                kind="pie",
                ax=ax2,
                autopct="%1.0f%%",
                colors=["#D4A23A", "#7A4E2D", "#B8860B", "#E8D2A6"]
            )
            ax2.set_ylabel("")
            fig2.patch.set_facecolor("#FFF4DC")
            st.pyplot(fig2)

            st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="premium-card">', unsafe_allow_html=True)
        st.write("### Attendance vs Reward Points")

        fig3, ax3 = plt.subplots(figsize=(8, 3.8))
        ax3.scatter(df["Attendance"], df["Reward Points"], color="#7A4E2D", s=90)
        ax3.set_facecolor("#FFF4DC")
        fig3.patch.set_facecolor("#FFF4DC")
        ax3.set_xlabel("Attendance %")
        ax3.set_ylabel("Reward Points")
        ax3.set_title("Fair Reward Decision Analysis")
        ax3.spines["top"].set_visible(False)
        ax3.spines["right"].set_visible(False)
        st.pyplot(fig3)

        st.markdown('</div>', unsafe_allow_html=True)

    # ---------------- DATASET ----------------
    elif menu == "📁 Dataset":

        st.subheader("📁 Employee Dataset")

        st.markdown('<div class="premium-card">', unsafe_allow_html=True)
        st.dataframe(df, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)