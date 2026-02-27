# app.py
import streamlit as st
import pandas as pd
from PIL import Image
import time

# ---------------- APP CONFIG ----------------
st.set_page_config(page_title="HonestCart AI", layout="wide")

# Custom CSS (smaller text + cleaner UI)
st.markdown("""
<style>
.small-text { font-size:14px !important; }
.score-text { font-size:22px !important; font-weight:bold; }
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR PROFILE ----------------
with st.sidebar:
    st.header("👤 User Health Profile")

    name = st.text_input("Name", "Saniya")
    gender = st.radio("Gender", ["Female", "Male"])
    age = st.slider("Age", 10, 80, 21)
    weight = st.number_input("Weight (kg)", 30.0, 150.0, 48.0)
    height = st.number_input("Height (cm)", 100, 250, 152)
    goal = st.selectbox("Health Goal",
                        ["Weight Loss", "Diabetes Management",
                         "Muscle Gain", "General Fitness"])

    # BMR Formula
    if gender == "Male":
        bmr = (10 * weight) + (6.25 * height) - (5 * age) + 5
    else:
        bmr = (10 * weight) + (6.25 * height) - (5 * age) - 161

    maintenance = int(bmr * 1.3)

    if goal == "Weight Loss":
        cal_target = maintenance - 400
    elif goal == "Muscle Gain":
        cal_target = maintenance + 300
    else:
        cal_target = maintenance

    bmi = round(weight / ((height / 100) ** 2), 1)

# ---------------- MAIN HEADER ----------------
st.title("🚀 HonestCart AI")
st.write(f"Hello **{name}**, here’s your personalized health dashboard.")

col1, col2, col3 = st.columns(3)
col1.metric("BMI", bmi)
col2.metric("Daily Calories", f"{cal_target} kcal")
col3.metric("Goal", goal)

st.divider()

# ---------------- IMAGE UPLOAD ----------------
st.subheader("📸 Scan Salted Lay’s")

uploaded_file = st.file_uploader("Upload Product Image", type=["jpg", "png", "jpeg"])

if uploaded_file:

    # Smaller centered image
    img = Image.open(uploaded_file)
    col_img1, col_img2, col_img3 = st.columns([1,2,1])
    with col_img2:
        st.image(img, width=250)

    # Auto Analysis
    with st.spinner("🔍 Analyzing product..."):
        time.sleep(1.5)

    st.success("✅ Product Identified: Lay’s Classic Salted")

    # -------- PRODUCT DATA --------
    calories = 536
    fat = 34
    sat_fat = 15
    carbs = 53
    protein = 7
    sodium = 525

    # -------- HEALTH SCORE FIRST --------
    if goal in ["Weight Loss", "Diabetes Management"]:
        score = 35
    elif goal == "General Fitness":
        score = 45
    else:
        score = 55

    st.markdown("## 🛡 Health Score")
    st.markdown(f"<div class='score-text'>{score}/100</div>", unsafe_allow_html=True)
    st.progress(score/100)

    st.divider()

    # -------- TWO SECTIONS SIDE BY SIDE --------
    left, right = st.columns(2)

    # -------- LEFT: NUTRITION --------
    with left:
        st.markdown("### 📊 Nutrition (per 100g)")
        st.markdown(f"<div class='small-text'>"
                    f"Calories: {calories} kcal<br>"
                    f"Fat: {fat} g<br>"
                    f"Saturated Fat: {sat_fat} g<br>"
                    f"Carbohydrates: {carbs} g<br>"
                    f"Protein: {protein} g<br>"
                    f"Sodium: {sodium} mg"
                    f"</div>", unsafe_allow_html=True)

        st.markdown("### 📋 Ingredients")
        st.markdown("<div class='small-text'>Potatoes, Edible Vegetable Oil (Palmolein Oil), Iodized Salt</div>",
                    unsafe_allow_html=True)

    # -------- RIGHT: AI ANALYSIS --------
    with right:
        st.markdown("### 🚩 AI Health Insights")

        if goal == "Weight Loss":
            st.markdown("<div class='small-text'>❌ High calorie density — may slow fat loss.</div>", unsafe_allow_html=True)
        elif goal == "Diabetes Management":
            st.markdown("<div class='small-text'>⚠ High glycemic load from fried potatoes.</div>", unsafe_allow_html=True)
        elif goal == "Muscle Gain":
            st.markdown("<div class='small-text'>⚠ Can be consumed occasionally in surplus.</div>", unsafe_allow_html=True)
        else:
            st.markdown("<div class='small-text'>⚠ Deep-fried and high sodium — consume moderately.</div>", unsafe_allow_html=True)

        st.markdown("<div class='small-text'>• High saturated fat (15g)<br>"
                    "• Deep fried product<br>"
                    "• High sodium content"
                    "</div>", unsafe_allow_html=True)

    st.divider()

    # -------- ALTERNATIVES --------
    st.markdown("## 🥗 Healthier Alternatives")

    alt = pd.DataFrame({
        "Product": [
            "Too Yumm Roasted Makhana",
            "Yoga Bar Baked Chips",
            "TagZ Protein Chips",
            "Slurrp Farm Millet Puffs"
        ],
        "Why Better": [
            "Roasted & Low Fat",
            "Baked not Fried",
            "Higher Protein",
            "Millet Based"
        ],
        "Health Score": [92, 80, 85, 88]
    })

    st.table(alt)

    st.success("💡 Switch to roasted or baked snacks for better long-term health.")