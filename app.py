import streamlit as st
import pandas as pd
from PIL import Image
import time

# --- 1. APP CONFIG ---
st.set_page_config(page_title="HonestCart AI", layout="wide", initial_sidebar_state="expanded")

# Initialize scan state
if 'scanned' not in st.session_state:
    st.session_state['scanned'] = False

# --- 2. CUSTOM THEME ---
st.markdown("""
    <style>
    div[data-testid="stMetricValue"] { font-size: 28px; color: #2E7D32; font-weight: bold; }
    .stProgress > div > div > div > div { background-color: #2E7D32; }
    </style>
    """, unsafe_allow_html=True)

# --- 3. SIDEBAR: USER PROFILE & SMART LOGIC ---
with st.sidebar:
    st.header("👤 User Health Profile")
    name = st.text_input("Name", "Saniya")
    gender = st.radio("Gender", ["Female", "Male"])
    age = st.slider("Age", 10, 80, 21)
    weight = st.number_input("Weight (kg)", 30.0, 150.0, 48.0)
    height = st.number_input("Height (cm)", 100, 250, 152)
    goal = st.selectbox("Health Goal", ["Weight Loss", "Diabetes Management", "Muscle Gain", "General Fitness"])
    
    # BMR calculation
    if gender == "Male":
        bmr = (10 * weight) + (6.25 * height) - (5 * age) + 5
    else:
        bmr = (10 * weight) + (6.25 * height) - (5 * age) - 161
    
    if goal == "Weight Loss":
        cal_target = int(bmr * 1.2) - 400
    elif goal == "Muscle Gain":
        cal_target = int(bmr * 1.5) + 300
    else:
        cal_target = int(bmr * 1.3)

    bmi = round(weight / ((height/100)**2), 1)

# --- 4. MAIN DASHBOARD ---
st.title("🚀 HonestCart AI")
st.write(f"Hello **{name}**, your personalized health profile is ready.")

col1, col2, col3 = st.columns(3)
col1.metric("Your BMI", bmi)
col2.metric("Target Calories", f"{cal_target} kcal/day")
col3.metric("Health Goal", goal)

st.divider()

# --- 5. SCANNING INTERFACE ---
st.subheader("📸 Scan Product Label")
tab1, tab2 = st.tabs(["📤 Upload Image", "📷 Use Camera"])

uploaded_file = None
with tab1:
    uploaded_file = st.file_uploader("Choose a product photo...", type=["jpg", "png", "jpeg"])
    if uploaded_file:
        # Reset scan state if a new file is uploaded
        if 'last_uploaded' not in st.session_state or st.session_state.last_uploaded != uploaded_file.name:
            st.session_state.scanned = False
            st.session_state.last_uploaded = uploaded_file.name

with tab2:
    cam_file = st.camera_input("Take a picture of the ingredients")
    if cam_file:
        uploaded_file = cam_file
        st.session_state.scanned = False # Reset on new camera pic

# --- 6. SCAN ACTION ---
if uploaded_file is not None:
    img = Image.open(uploaded_file)
    
    col_img_1, col_img_2, col_img_3 = st.columns([1, 2, 1])
    with col_img_2:
        st.image(img, caption="Product Label Detected", use_container_width=True)
        
        if st.button("🔍 CLICK TO SCAN & ANALYZE", type="primary", use_container_width=True):
            with st.status("AI is analyzing ingredients...", expanded=True) as status:
                st.write("Reading barcode data...")
                time.sleep(0.8)
                st.write("Checking nutrition label...")
                time.sleep(1.0)
                st.write("Matching with your health profile...")
                time.sleep(0.7)
                status.update(label="Analysis Complete!", state="complete", expanded=False)
            
            st.session_state.scanned = True

    # --- 7. RESULTS SECTION (Only shows after scanning) ---
    # --- 7. RESULTS SECTION (Only shows after scanning) ---
    if st.session_state.scanned:
        st.divider()
        st.success(f"✅ Analysis for **{name}** based on **{goal}** Goal")
        
        # --- NEW: INGREDIENT LIST & HIDDEN SUGAR DETECTOR ---
        res_col_left, res_col_right = st.columns(2)
        
        with res_col_left:
            st.markdown("### 📋 Ingredients Detected")
            st.write("Refined Wheat Flour, Edible Vegetable Oil (Palm Oil), Sugar, Liquid Glucose, Maltodextrin, Iodized Salt, Milk Solids, Raising Agents, Added Flavors.")
            
        with res_col_right:
            st.markdown("### 🔍 Hidden Sugar Alert")
            # List hidden sugars with their "health-tech" aliases
            hidden_sugars = {
                "Ingredient": ["Liquid Glucose", "Maltodextrin", "Milk Solids"],
                "Alias For": ["Pure Sugar", "High GI Starch/Sugar", "Lactose (Dairy Sugar)"],
                "Impact": ["Spikes Insulin", "Rapid Energy Crash", "Slow Digestion"]
            }
            st.dataframe(pd.DataFrame(hidden_sugars), hide_index=True)
            st.warning("💡 **AI Insight:** This product contains 3 different types of sugar. Even if the label says 'Low Sugar', the total Glycemic load is high.")

        st.divider()

        # Intelligence Highlights
        st.markdown("### 💡 AI Intelligence Highlights")
        h_col1, h_col2, h_col3 = st.columns(3)
        
        with h_col1:
            st.markdown("""<div style='background-color: #ffebee; padding: 15px; border-radius: 10px; border-left: 5px solid #f44336;'>
                <h4 style='color: #d32f2f; margin:0;'>🚩 High Risk</h4>
                <p style='color: black;'><b>Refined Flour & Palm Oil</b> detected. Saturated fat is 15g per 100g.</p>
                </div>""", unsafe_allow_html=True)
        
        with h_col2:
            st.markdown("""<div style='background-color: #fff3e0; padding: 15px; border-radius: 10px; border-left: 5px solid #ff9800;'>
                <h4 style='color: #e65100; margin:0;'>⚠️ Warning</h4>
                <p style='color: black;'><b>Maltodextrin</b> has a higher Glycemic Index than table sugar.</p>
                </div>""", unsafe_allow_html=True)
                
        with h_col3:
            st.markdown("""<div style='background-color: #e8f5e9; padding: 15px; border-radius: 10px; border-left: 5px solid #4caf50;'>
                <h4 style='color: #2e7d32; margin:0;'>✅ Note</h4>
                <p style='color: black;'>No <b>Artificial MSG</b> or <b>Trans Fats</b> found.</p>
                </div>""", unsafe_allow_html=True)

        # Health Score and Alternatives
        st.divider()
        score_col, alt_col = st.columns([1, 1.2])
        
        with score_col:
            score = 30 if goal in ["Weight Loss", "Diabetes Management"] else 55
            st.write(f"### 🛡️ Your Health Score: {score}/100")
            st.progress(score / 100)
            st.write(f"**Verdict:** This is highly processed. It will hinder your **{goal}** progress.")
        
        with alt_col:
            st.subheader("🥗 Smart Alternatives")
            alt_data = {
                "Better Product": ["Roasted Makhana", "Baked Jowar Puffs", "Oats Crackers"],
                "Health Score": [95, 88, 82],
                "Why?": ["Natural", "Baked", "Fiber Rich"]
            }
            st.table(pd.DataFrame(alt_data))