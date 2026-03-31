import streamlit as st
from parser import extract_food_items
from main import calculate_from_ai
from data_loader import load_food_data

st.set_page_config(page_title="Calorie Tracker", page_icon="🔥")

st.title("🍽️ AI Calorie Tracker")
st.write("Enter your meal and press Enter")

food_db = load_food_data()

# Input box
user_input = st.text_input("Enter your meal:")

# 👉 Trigger automatically when user presses Enter
if user_input:
    with st.spinner("Calculating..."):
        ai_output = extract_food_items(user_input)

    st.subheader("🤖 AI Parsed Output")
    st.code(ai_output, language="json")

    breakdown, total = calculate_from_ai(ai_output, food_db)

    st.subheader("📊 Breakdown")

    for item in breakdown:
        if "error" in item:
            st.warning(f"{item['food']} → Not found")
        else:
            st.write(
                f"{item['food'].capitalize()} × {item['quantity']} → {item['calories']:.2f} kcal"
            )

    st.subheader("🔥 Total Calories")
    st.success(f"{total:.2f} kcal")