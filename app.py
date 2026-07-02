import streamlit as st

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="Daily Protocol Workspace", layout="centered")

# Custom Purple and White Styling
st.markdown("""
    <style>
    .stApp { background-color: #FFFFFF; }
    h1, h2, h3 { color: #4A154B !important; font-family: 'Helvetica Neue', sans-serif; }
    div.stButton > button:first-child {
        background-color: #6C5CE7; color: white; border-radius: 8px; border: none;
    }
    div.stButton > button:first-child:hover {
        background-color: #5542D0; color: white;
    }
    .metric-box {
        background-color: #F3E8FF; padding: 15px; border-radius: 10px; 
        border-left: 5px solid #6C5CE7; margin-bottom: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# --- GLOBAL STATE MANAGEMENT ---
if "checklist" not in st.session_state:
    st.session_state.checklist = [
        {"task": "Morning Mindset Alignment", "done": False},
        {"task": "Hourly Protocol Check", "done": False},
        {"task": "Evening Wind-Down", "done": False}
    ]
if "meals" not in st.session_state:
    st.session_state.meals = [False] * 6

# --- NAVIGATION SIDEBAR ---
st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Go to section:",
    ["Hourly Protocols", "Meal Tracker", "Daily Checklist", "Performance & Reflection"]
)

st.sidebar.write("---")
st.sidebar.write("Daily Protocol Workspace")

# --- ROUTING LOGIC TO SECTIONS ---
if page == "Hourly Protocols":
    import datetime
    st.title("Hourly Protocols and Reminders")
    st.write("---")
    with st.container():
        st.markdown("<div class='metric-box'><strong>Current Active Protocol Rule:</strong> Stand in your authority, execute with high status, and check your posture.</div>", unsafe_allow_html=True)
        
        current_hour = datetime.datetime.now().hour
        next_hour = (current_hour + 1) % 24
        st.info(f"Next hourly alert sequence triggers at {next_hour}:00. Be ready to execute.")

elif page == "Meal Tracker":
    st.title("Six Meals Daily Tracking")
    st.write("---")
    st.write("Click each milestone as you fuel your body to hit your physical target:")

    meal_cols = st.columns(6)
    for i in range(6):
        with meal_cols[i]:
            st.session_state.meals[i] = st.checkbox(f"Meal {i+1}", value=st.session_state.meals[i])

    completed_meals = sum(st.session_state.meals)
    st.progress(completed_meals / 6)
    st.write(f"Completed: {completed_meals} out of 6 meals.")

elif page == "Daily Checklist":
    st.title("Daily High-Status Checklist")
    st.write("---")

    with st.form("add_task_form", clear_on_submit=True):
        new_task = st.text_input("Add a custom protocol item to your list:")
        submit_task = st.form_submit_button("Add to Checklist")
        if submit_task and new_task:
            st.session_state.checklist.append({"task": new_task, "done": False})
            st.rerun()

    st.write("### Your Tasks For Today:")
    for idx, item in enumerate(st.session_state.checklist):
        is_checked = st.checkbox(item["task"], value=item["done"], key=f"todo_{idx}")
        st.session_state.checklist[idx]["done"] = is_checked

elif page == "Performance & Reflection":
    st.title("Daily Performance and Reflection")
    st.write("---")

    # Metrics Calculation
    total_tasks = len(st.session_state.checklist)
    done_tasks = sum(1 for item in st.session_state.checklist if item["done"])
    task_score = int((done_tasks / total_tasks) * 100) if total_tasks > 0 else 0
    completed_meals = sum(st.session_state.meals)
    meal_score = int((completed_meals / 6) * 100)

    col1, col2 = st.columns(2)
    with col1:
        st.metric(label="Checklist Completed", value=f"{task_score}%", delta=f"{done_tasks}/{total_tasks} Tasks")
    with col2:
        st.metric(label="Nutrition Target Achieved", value=f"{meal_score}%", delta=f"{completed_meals}/6 Meals")

    st.write("---")
    st.subheader("Evening Reflection Review")

    q1 = st.text_area("1. How do I truly feel about this day?", placeholder="Tune into your emotional state and write honestly...")
    q2 = st.text_area("2. What could I do differently next time to protect my standard?", placeholder="Identify the exact adjustments you want to make...")

    if st.button("Save Daily Review", type="primary"):
        if q1 and q2:
            st.success("Review logged successfully. Your growth mindset is your greatest asset.")
        else:
            st.warning("Please quickly fill out both reflection prompts to finalize your day.")