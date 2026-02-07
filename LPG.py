# learning_path_generator.py

import streamlit as st
import google.generativeai as genai

# ====== 🔑 Step 1: Paste your Gemini API key here ======
GEMINI_API_KEY = "AIzaSyAkNHIJ9ZSXrvBP2HGTTlDSSEf0jt1Y978"  # ← Replace with your key
genai.configure(api_key=GEMINI_API_KEY)

# ====== 🧠 Load Gemini Model ======
model = genai.GenerativeModel("gemini-2.0-flash")

# ====== 🎨 Streamlit UI ======
st.set_page_config(page_title="Learning Path Generator", page_icon="🧠")
st.title("🧠 AI-Powered Learning Path Generator")
st.write("Get a personalized step-by-step roadmap to learn any skill or topic.")

# ====== 📝 Input Section ======
topic = st.text_input("🔍 Enter a topic (e.g., Data Science, UI/UX, Web Dev)")

if st.button("🚀 Generate Plan") and topic:
    with st.spinner("Thinking... Generating your learning path..."):
        prompt = f"""
        I am a beginner who wants to learn about {topic}.
        Create a detailed learning path with the following:
        - Step-by-step topics to learn
        - Best online resources (free or paid)
        - 1 project idea for each step
        - Estimated time needed for each step
        - Format output with clear sections and bullet points
        """
        try:
            response = model.generate_content(prompt)
            st.success("✅ Learning Path Generated!")
            st.markdown(response.text)
        except Exception as e:
            st.error(f"❌ Error: {e}")
