import streamlit as st

# ==========================================================
# SMART COMMUNITY SERVICE PORTAL - STREAMLIT VERSION
# Converted from the supplied Tkinter dashboard
# ==========================================================

st.set_page_config(
    page_title="Smart Community Service Portal",
    page_icon="🏙️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------- SESSION STATE ----------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "page" not in st.session_state:
    st.session_state.page = "Dashboard"

if "complaints" not in st.session_state:
    st.session_state.complaints = []

if "requests" not in st.session_state:
    st.session_state.requests = []

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
.main {
    background-color: #f4f7fb;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
}

.portal-header {
    background: #1565c0;
    padding: 20px 28px;
    border-radius: 12px;
    color: white;
    margin-bottom: 25px;
}

.portal-title {
    font-size: 30px;
    font-weight: 800;
}

.portal-welcome {
    font-size: 15px;
    opacity: .95;
}

.dashboard-title {
    font-size: 38px;
    font-weight: 800;
    color: #111111;
    text-align: center;
}

.dashboard-subtitle {
    color: #777777;
    text-align: center;
    font-size: 16px;
    margin-bottom: 30px;
}

.module-card {
    background: white;
    border: 1px solid #d9e0ea;
    border-radius: 12px;
    padding: 25px 18px;
    min-height: 190px;
    box-shadow: 0 5px 15px rgba(0,0,0,.04);
    text-align: center;
}

.module-icon {
    font-size: 38px;
}

.module-title {
    color: #1565c0;
    font-size: 21px;
    font-weight: 700;
    margin-top: 7px;
}

.module-description {
    color: #777777;
    font-size: 13px;
    min-height: 35px;
}

.login-box {
    background: white;
    padding: 35px;
    border-radius: 15px;
    border: 1px solid #d9e0ea;
    box-shadow: 0 12px 35px rgba(21,101,192,.12);
}

.login-title {
    color: #1565c0;
    text-align: center;
    font-size: 30px;
    font-weight: 800;
}

.login-subtitle {
    color: #777777;
    text-align: center;
}

.section-title {
    color: #1565c0;
    font-size: 27px;
    font-weight: 800;
}

.info-card {
    background: white;
    padding: 18px;
    border: 1px solid #d9e0ea;
    border-radius: 10px;
    margin-bottom: 10px;
}

.stButton > button {
    border-radius: 7px;
    font-weight: 700;
}
</style>
""", unsafe_allow_html=True)


# ==========================================================
# LOGIN PAGE
# ==========================================================

def login_page():

    left, right = st.columns([1.35, 1])

    with left:
        image_path = "smart_community_portal.png"

        if os.path.exists(image_path):
            st.image(image_path, use_container_width=True)
        else:
            st.markdown("""
            <div style="
                min-height:520px;
                display:flex;
                align-items:center;
                justify-content:center;
                background:#eaf4ff;
                border-radius:15px;">
                <div style="
                    text-align:center;
                    color:#1565c0;
                    font-size:35px;
                    font-weight:800;">
                    SMART COMMUNITY<br>SERVICE PORTAL
                </div>
            </div>
            """, unsafe_allow_html=True)

    with right:
        st.markdown('<div class="login-box">', unsafe_allow_html=True)

        st.markdown(
            '<div class="login-title">SMART COMMUNITY</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<p class="login-subtitle">SERVICE PORTAL</p>',
            unsafe_allow_html=True
        )

        st.markdown("### Welcome Back!")
        st.caption("Login to your community account")

        username = st.text_input(
            "Username",
            placeholder="Enter username"
        )

        password = st.text_input(
            "Password",
            type="password",
            placeholder="Enter password"
        )

        if st.button(
            "LOGIN",
            type="primary",
            use_container_width=True
        ):
            if username == "" or password == "":
                st.warning(
                    "Please enter username and password."
                )

            elif username == "admin" and password == "1234":
                st.session_state.logged_in = True
                st.session_state.page = "Dashboard"
                st.rerun()

            else:
                st.error(
                    "Invalid username or password."
                )

        st.markdown(
            "<p style='text-align:center;color:#777;'>"
            "Demo login: <b>admin</b> / <b>1234</b>"
            "</p>",
            unsafe_allow_html=True
        )

        st.markdown("</div>", unsafe_allow_html=True)


# ==========================================================
# DASHBOARD HEADER
# ==========================================================

def dashboard_header():

    col1, col2 = st.columns([4, 1])

    with col1:
        st.markdown("""
        <div class="portal-header">
            <div class="portal-title">
                SMART COMMUNITY SERVICE PORTAL
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.write("")
        st.write("**Welcome, Admin**")


# ==========================================================
# COMPLAINTS
# ==========================================================

def complaints_page():

    st.markdown(
        '<div class="section-title">Community Complaints</div>',
        unsafe_allow_html=True
    )

    st.write("Submit your community complaint.")

    title = st.text_input("Complaint Title")

    description = st.text_area(
        "Complaint Description",
        height=160
    )

    if st.button(
        "Submit Complaint",
        type="primary"
    ):
        if title.strip() == "" or description.strip() == "":
            st.warning(
                "Please enter complaint title and description."
            )
        else:
            st.session_state.complaints.append({
                "title": title,
                "description": description
            })

            st.success(
                "Complaint submitted successfully!"
            )

    if st.session_state.complaints:
        st.subheader("Submitted Complaints")

        for i, complaint in enumerate(
            st.session_state.complaints,
            1
        ):
            st.markdown(
                f"""
                <div class="info-card">
                    <b>{i}. {complaint['title']}</b><br>
                    {complaint['description']}
                </div>
                """,
                unsafe_allow_html=True
            )


# ==========================================================
# SERVICES
# ==========================================================

def services_page():

    st.markdown(
        '<div class="section-title">Available Community Services</div>',
        unsafe_allow_html=True
    )

    services = [
        "Water Supply",
        "Waste Collection",
        "Street Light Repair",
        "Road Maintenance",
        "Public Garden Maintenance",
        "Emergency Services"
    ]

    for service in services:

        col1, col2 = st.columns([4, 1])

        with col1:
            st.markdown(
                f"""
                <div class="info-card">
                    <b>{service}</b>
                </div>
                """,
                unsafe_allow_html=True
            )

        with col2:
            if st.button(
                "Request",
                key=f"service_{service}"
            ):
                st.session_state.requests.append({
                    "request": service,
                    "status": "Pending"
                })

                st.success(
                    f"Request for {service} submitted."
                )


# ==========================================================
# ANNOUNCEMENTS
# ==========================================================

def announcements_page():

    st.markdown(
        '<div class="section-title">Latest Announcements</div>',
        unsafe_allow_html=True
    )

    announcements = [
        "Water supply will be interrupted on Sunday.",
        "Community cleanliness drive this Saturday.",
        "New street lights installed in Ward 5.",
        "Property tax payment deadline announced.",
        "Community meeting will be held next week."
    ]

    for i, announcement in enumerate(
        announcements,
        1
    ):
        st.markdown(
            f"""
            <div class="info-card">
                <b>{i}.</b> {announcement}
            </div>
            """,
            unsafe_allow_html=True
        )


# ==========================================================
# EVENTS
# ==========================================================

def events_page():

    st.markdown(
        '<div class="section-title">Community Events</div>',
        unsafe_allow_html=True
    )

    events = [
        ("Cleanliness Drive", "20 August 2026"),
        ("Tree Plantation", "25 August 2026"),
        ("Community Meeting", "30 August 2026"),
        ("Health Awareness Camp", "5 September 2026"),
        ("Sports Day", "10 September 2026")
    ]

    for event, date in events:
        st.markdown(
            f"""
            <div class="info-card">
                <b>{event}</b><br>
                📅 {date}
            </div>
            """,
            unsafe_allow_html=True
        )


# ==========================================================
# REQUESTS
# ==========================================================

def requests_page():

    st.markdown(
        '<div class="section-title">My Requests</div>',
        unsafe_allow_html=True
    )

    default_requests = [
        ("Water Supply Issue", "Pending"),
        ("Street Light Repair", "Completed"),
        ("Road Repair", "In Progress"),
        ("Waste Collection", "Completed")
    ]

    all_requests = default_requests + [
        (r["request"], r["status"])
        for r in st.session_state.requests
    ]

    for request, status in all_requests:

        st.markdown(
            f"""
            <div class="info-card">
                <b>{request}</b><br>
                <span style="color:#1565c0;font-weight:bold;">
                    {status}
                </span>
            </div>
            """,
            unsafe_allow_html=True
        )


# ==========================================================
# PROFILE
# ==========================================================

def profile_page():

    st.markdown(
        '<div class="section-title">My Profile</div>',
        unsafe_allow_html=True
    )

    profile = {
        "Name": "Admin",
        "Email": "admin@example.com",
        "Phone": "+91 9876543210",
        "Role": "Community Administrator"
    }

    for key, value in profile.items():

        st.markdown(
            f"""
            <div class="info-card">
                <b>{key}</b><br>
                {value}
            </div>
            """,
            unsafe_allow_html=True
        )

    if st.button("Edit Profile"):
        st.info(
            "Profile editing feature is ready to be connected."
        )


# ==========================================================
# DASHBOARD
# ==========================================================

def dashboard():

    dashboard_header()

    st.markdown(
        '<div class="dashboard-title">Community Dashboard</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="dashboard-subtitle">'
        'Manage and access smart community services'
        '</div>',
        unsafe_allow_html=True
    )

    # Navigation buttons
    nav = st.columns(6)

    modules = [
        ("🏠", "Dashboard"),
        ("📝", "Complaints"),
        ("🛠️", "Services"),
        ("📢", "Announcements"),
        ("📅", "Events"),
        ("👤", "Profile")
    ]

    for col, (icon, name) in zip(nav, modules):
        with col:
            if st.button(
                f"{icon} {name}",
                key=f"nav_{name}",
                use_container_width=True
            ):
                st.session_state.page = name
                st.rerun()

    st.divider()

    if st.session_state.page == "Dashboard":

        cards = [
            ("📝", "Complaints",
             "Submit community complaints"),
            ("🛠️", "Services",
             "View available services"),
            ("📢", "Announcements",
             "View latest notices"),
            ("📅", "Events",
             "Community events"),
            ("📋", "Requests",
             "Track your requests"),
            ("👤", "Profile",
             "Manage your profile")
        ]

        cols = st.columns(3)

        for col, (icon, title, description) in zip(
            cols * 2,
            cards
        ):
            with col:

                st.markdown(
                    f"""
                    <div class="module-card">
                        <div class="module-icon">{icon}</div>
                        <div class="module-title">{title}</div>
                        <div class="module-description">
                            {description}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                if st.button(
                    "Open",
                    key=f"open_{title}",
                    use_container_width=True
                ):
                    st.session_state.page = title
                    st.rerun()

    elif st.session_state.page == "Complaints":
        complaints_page()

    elif st.session_state.page == "Services":
        services_page()

    elif st.session_state.page == "Announcements":
        announcements_page()

    elif st.session_state.page == "Events":
        events_page()

    elif st.session_state.page == "Requests":
        requests_page()

    elif st.session_state.page == "Profile":
        profile_page()

    st.divider()

    if st.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.page = "Dashboard"
        st.rerun()


# ==========================================================
# RUN APPLICATION
# ==========================================================

if st.session_state.logged_in:
    dashboard()
else:
    login_page()
