import streamlit as st
from fitness_logic import generate_plan, calculate_bmi

st.title("🤖 AI-Based Personal Fitness Coach")

st.sidebar.header("Enter Your Details")
name = st.sidebar.text_input("Name")
age = st.sidebar.number_input("Age", 10, 80)
gender = st.sidebar.selectbox("Gender", ["Male", "Female", "Other"])
height = st.sidebar.number_input("Height (cm)", 100, 250)
weight = st.sidebar.number_input("Weight (kg)", 30, 200)
goal = st.sidebar.selectbox("Fitness Goal", ["Weight Loss", "Muscle Gain", "Maintain Fitness"])

if st.sidebar.button("Generate Plan"):
    bmi, category = calculate_bmi(height, weight)
    plan = generate_plan(goal)
    st.success(f"Hi {name}! Your BMI is {bmi:.2f} ({category}).")
    st.subheader("🏋️ Workout Plan")
    st.write(plan["workout"])
    st.subheader("🥗 Diet Plan")
    st.write(plan["diet"])
