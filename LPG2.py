# learning_path_generator_with_webhook.py

import streamlit as st
import google.generativeai as genai
import requests  # For webhook integration

# ====== 🔑 Gemini API Key ======
try:
    GEMINI_API_KEY = st.secrets["GEMINI_API_KEY"]
except FileNotFoundError:
    try:
        import os
        GEMINI_API_KEY = os.environ["GEMINI_API_KEY"]
    except KeyError:
        st.error("No API key found. Please set GEMINI_API_KEY in .streamlit/secrets.toml or as an environment variable.")
        st.stop()

genai.configure(api_key=GEMINI_API_KEY)

# ====== 🌐 n8n Webhook URL ======
WEBHOOK_URL = "https://sreevarshasj.app.n8n.cloud/webhook-test/957821c7-398a-4779-ad78-b8c092b9fe02"

# ====== Load Gemini Model ======
model = genai.GenerativeModel("gemini-2.0-flash")

# ====== Streamlit App ======
st.set_page_config(page_title="Learning Path Generator", page_icon="🧠")
st.title("🧠 AI-Powered Learning Path Generator")
st.write("Get a personalized roadmap to learn any topic using AI + Automation.")

# ====== User Input ======
topic = st.text_input("🔍 Enter a topic (e.g., Data Science, UI/UX, Web Dev)")

if st.button("🚀 Generate Plan") and topic:
    with st.spinner("Generating your learning plan using Gemini..."):
        prompt = f"""
        I am a beginner who wants to learn about {topic}.
        Create a detailed learning path that includes:
        - Step-by-step learning stages
        - Resources (free or paid)
        - 1 project idea per step
        - Estimated time for each step
        Format clearly in sections and bullet points.
        """

        try:
            response = model.generate_content(prompt)
            learning_plan = response.text

            # ✅ Show result in Streamlit
            st.success("✅ Learning Path Generated Successfully!")
            st.markdown(learning_plan)

            # ✅ Send to n8n webhook
            payload = {
                "topic": topic,
                "learning_path": learning_plan
            }

            webhook_response = requests.post(WEBHOOK_URL, json=payload)

            if webhook_response.status_code == 200:
                st.info("📤 Sent to n8n webhook successfully!")
            else:
                st.warning(f"⚠️ Webhook responded with status {webhook_response.status_code}")

        except Exception as e:
            st.error(f"❌ Error: {e}")
