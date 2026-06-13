import streamlit as st
import psutil

# ---------------- PAGE SETUP ----------------
st.set_page_config(page_title="Keylogger Detection Tool", page_icon="🔐", layout="wide")

# ---------------- STYLING ----------------
st.markdown("""
<style>
/* Main background */
.stApp {
    background: linear-gradient(135deg, #0f172a, #1e293b, #312e81);
    color: white;
}

/* Hide Streamlit default header/footer */
#MainMenu, footer, header {
    visibility: hidden;
}

/* General text */
h1, h2, h3, h4, h5, h6, p, div, label, span {
    color: white !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #0b1120;
    border-right: 1px solid rgba(255,255,255,0.08);
}

/* Buttons */
.stButton > button {
    width: 100%;
    border-radius: 12px;
    padding: 12px;
    font-size: 15px;
    font-weight: bold;
    background: black !important;
    color: white !important;
    border: 1px solid #444 !important;
    transition: 0.3s ease;
}
.stButton > button:hover {
    background: #111 !important;
    color: white !important;
    transform: scale(1.02);
}

/* Input boxes */
div[data-baseweb="input"] > div,
div[data-baseweb="base-input"] > div {
    background-color: black !important;
    border: 1px solid #444 !important;
    border-radius: 12px !important;
}

div[data-baseweb="input"] input,
div[data-baseweb="base-input"] input {
    color: white !important;
    background-color: black !important;
}

div[data-baseweb="input"] input::placeholder,
div[data-baseweb="base-input"] input::placeholder {
    color: #bbbbbb !important;
}

/* Tabs */
button[data-baseweb="tab"] {
    color: white !important;
    font-weight: bold !important;
}

/* Cards */
.card {
    background: rgba(255,255,255,0.08);
    padding: 22px;
    border-radius: 18px;
    margin-bottom: 18px;
    box-shadow: 0 8px 20px rgba(0,0,0,0.25);
    border: 1px solid rgba(255,255,255,0.08);
}

.small-card {
    background: rgba(255,255,255,0.08);
    padding: 22px;
    border-radius: 18px;
    text-align: center;
    box-shadow: 0 8px 20px rgba(0,0,0,0.25);
    border: 1px solid rgba(255,255,255,0.08);
}

/* Login box */
.login-box {
    max-width: 600px;
    margin: auto;
    padding: 30px;
    background: rgba(255,255,255,0.06);
    border-radius: 22px;
    box-shadow: 0 8px 25px rgba(0,0,0,0.3);
    border: 1px solid rgba(255,255,255,0.08);
}

/* Horizontal line */
hr {
    border: 1px solid rgba(255,255,255,0.08);
}
</style>
""", unsafe_allow_html=True)

# ---------------- SESSION STATE ----------------
if "users" not in st.session_state:
    st.session_state.users = {"admin": "1234"}   # demo login

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "current_user" not in st.session_state:
    st.session_state.current_user = ""

if "results" not in st.session_state:
    st.session_state.results = []

if "quarantine" not in st.session_state:
    st.session_state.quarantine = []

if "scan_done" not in st.session_state:
    st.session_state.scan_done = False

if "page" not in st.session_state:
    st.session_state.page = "Dashboard"

# ---------------- DEMO KEYWORDS ----------------
keywords = ["powershell", "code", "chrome"]

# ---------------- SCAN FUNCTION ----------------
def scan_processes():
    found = {}
    for p in psutil.process_iter(['pid', 'name']):
        try:
            name = p.info['name']
            pid = p.info['pid']

            if name:
                lower_name = name.lower()
                for word in keywords:
                    if word in lower_name:
                        if name not in found:   # unique app names only
                            found[name] = pid
                        break
        except:
            pass
    return list(found.items())

# ---------------- LOGIN / SIGNUP PAGE ----------------
if not st.session_state.logged_in:
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("""
    <div class="login-box">
        <h1 style='text-align:center;'>🔐 Keylogger Detection Tool</h1>
        <p style='text-align:center; color:#d1d5db;'>A simple cybersecurity prototype to detect suspicious apps</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    tab1, tab2 = st.tabs(["🔑 Login", "📝 Sign Up"])

    with tab1:
        st.subheader("Login")
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login"):
            if username in st.session_state.users and st.session_state.users[username] == password:
                st.session_state.logged_in = True
                st.session_state.current_user = username
                st.success("Login successful!")
                st.rerun()
            else:
                st.error("Invalid username or password")

    with tab2:
        st.subheader("Create New Account")
        new_user = st.text_input("Create Username")
        new_pass = st.text_input("Create Password", type="password")
        confirm_pass = st.text_input("Confirm Password", type="password")

        if st.button("Sign Up"):
            if new_user == "" or new_pass == "":
                st.warning("Please fill all fields")
            elif new_user in st.session_state.users:
                st.warning("Username already exists")
            elif new_pass != confirm_pass:
                st.error("Passwords do not match")
            else:
                st.session_state.users[new_user] = new_pass
                st.success("Account created successfully! Now login.")

# ---------------- MAIN APP ----------------
else:
    # Sidebar
    st.sidebar.title("🔐 Navigation")
    st.sidebar.write(f"👤 Logged in as: **{st.session_state.current_user}**")
    st.sidebar.markdown("---")

    if st.sidebar.button("📊 Dashboard"):
        st.session_state.page = "Dashboard"

    if st.sidebar.button("🔍 Scan System"):
        st.session_state.page = "Scan"

    if st.sidebar.button("📂 Quarantine"):
        st.session_state.page = "Quarantine"

    if st.sidebar.button("ℹ️ About Project"):
        st.session_state.page = "About"

    st.sidebar.markdown("---")

    if st.sidebar.button("🚪 Logout"):
        st.session_state.logged_in = False
        st.session_state.current_user = ""
        st.session_state.page = "Dashboard"
        st.rerun()

    # ---------------- DASHBOARD ----------------
    if st.session_state.page == "Dashboard":
        st.title("Dashboard")
        st.write("Welcome to your **Keylogger Detection Tool**")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown(f"""
            <div class="small-card">
                <h3>⚠ Suspicious Apps</h3>
                <h2>{len(st.session_state.results)}</h2>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown(f"""
            <div class="small-card">
                <h3>🛡 Quarantined</h3>
                <h2>{len(st.session_state.quarantine)}</h2>
            </div>
            """, unsafe_allow_html=True)

        with col3:
            if not st.session_state.scan_done:
                status = "Scan to get results 🔍"
            else:
                status = "Safe ✅" if len(st.session_state.results) == 0 else "Warning ⚠"

            st.markdown(f"""
            <div class="small-card">
                <h3>📊 System Status</h3>
                <h2>{status}</h2>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("###")

        st.markdown("""
        <div class="card">
            <h3>🔎 Project Overview</h3>
            <p>
            This tool is a prototype cybersecurity application that helps users detect suspicious running apps 
            and manage them using simple actions like terminate and quarantine.
            </p>
        </div>
        """, unsafe_allow_html=True)

    # ---------------- SCAN PAGE ----------------
    elif st.session_state.page == "Scan":
        st.title("🔍 Scan System")
        st.write("Click the button below to scan for suspicious running apps.")

        if st.button("🚀 Start Scan"):
            st.session_state.results = scan_processes()
            st.session_state.scan_done = True

        st.markdown("---")
        st.subheader("⚠ Scan Results")

        if st.session_state.scan_done:
            if st.session_state.results:
                for name, pid in st.session_state.results:
                    st.markdown(f"""
                    <div class="card">
                        <h3>⚠ {name}</h3>
                        <p><b>PID:</b> {pid}</p>
                    </div>
                    """, unsafe_allow_html=True)

                    col1, col2 = st.columns(2)

                    with col1:
                        if st.button(f"🛑 Terminate {name}", key=f"t_{pid}"):
                            try:
                                psutil.Process(pid).terminate()
                                st.success(f"{name} terminated successfully")
                            except:
                                st.error("Could not terminate process")

                    with col2:
                        if st.button(f"🛡 Quarantine {name}", key=f"q_{pid}"):
                            if (name, pid) not in st.session_state.quarantine:
                                st.session_state.quarantine.append((name, pid))
                                st.success(f"{name} moved to quarantine")
                            else:
                                st.warning(f"{name} is already in quarantine")
            else:
                st.success("✅ No suspicious activity detected")
        else:
            st.info("Click on 'Start Scan' to begin scanning.")

    # ---------------- QUARANTINE PAGE ----------------
    elif st.session_state.page == "Quarantine":
        st.title("📂 Quarantine Records")
        st.write("Manage quarantined suspicious apps here.")

        if st.session_state.quarantine:
            for i, (name, pid) in enumerate(st.session_state.quarantine):
                st.markdown(f"""
                <div class="card">
                    <h3>🛡 {name}</h3>
                    <p><b>PID:</b> {pid}</p>
                </div>
                """, unsafe_allow_html=True)

                col1, col2 = st.columns(2)

                with col1:
                    if st.button(f"❌ Remove {name}", key=f"r_{i}"):
                        st.session_state.quarantine.pop(i)
                        st.success(f"{name} removed from quarantine")
                        st.rerun()

                with col2:
                    if st.button(f"🗑 Delete Permanently {name}", key=f"d_{i}"):
                        try:
                            psutil.Process(pid).terminate()
                        except:
                            pass
                        st.session_state.quarantine.pop(i)
                        st.success(f"{name} deleted permanently")
                        st.rerun()

            st.markdown("###")
            if st.button("🧹 Clear All Quarantine"):
                st.session_state.quarantine = []
                st.success("All quarantine records cleared")
                st.rerun()
        else:
            st.info("No quarantined apps yet.")

    # ---------------- ABOUT PAGE ----------------
    elif st.session_state.page == "About":
        st.title("ℹ️ About Project")

        st.markdown("""
        <div class="card">
            <h3>🔐 Project Title</h3>
            <p>Keylogger Detection Tool</p>
        </div>

        <div class="card">
            <h3>📌 Problem Statement</h3>
            <p>
            Suspicious apps may run in the background without the user's knowledge 
            and may create privacy or security risks.
            </p>
        </div>

        <div class="card">
            <h3>💡 Proposed Solution</h3>
            <p>
            This tool scans running apps, identifies suspicious ones using predefined keywords, 
            and allows the user to take actions such as terminate or quarantine.
            </p>
        </div>

        <div class="card">
            <h3>🛠 Technologies Used</h3>
            <p>Python, Streamlit, psutil</p>
        </div>
        """, unsafe_allow_html=True)