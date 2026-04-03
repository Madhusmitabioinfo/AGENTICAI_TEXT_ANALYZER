# app/main.py

import streamlit as st
from controller import controller, decide_algorithm

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="AgenticAI Text Analyzer",
    layout="centered"
)

st.title("🧠 Agentic AI Text Analysis App")
st.caption("This app not only analyzes text but also explains the Language, Algorithm, Modules, and Code used.")

# -----------------------------
# User Input
# -----------------------------
text_input = st.text_area(
    "Enter your text below:",
    height=150,
    placeholder="Example: I love AI. AI is amazing!"
)

# -----------------------------
# Agent Selection
# -----------------------------
task_options = ["Auto (Agent decides)", "Sentiment", "Keywords", "Stats"]
task_choice = st.selectbox("Select Analysis Type:", task_options)

# -----------------------------
# Analyze Button
# -----------------------------
if st.button("Analyze"):

    if text_input.strip() == "":
        st.warning("⚠ Please enter some text to analyze.")
    else:
        # Decide agents
        agent_choice = decide_algorithm(text_input, task_choice)

        # Run controller
        result = controller(text_input, agent_choice)

        # -----------------------------
        # Analysis Output Section
        # -----------------------------
        st.subheader("📊 Analysis Output")
        st.json(result["analysis"])

        # -----------------------------
        # Agentic AI Explanation Section
        # -----------------------------
        st.subheader("🧠 Agentic AI Explanation")

        for agent_name, details in result["explanation"].items():

            st.markdown(f"## 🔹 {agent_name}")

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("**Language Used:**")
                st.code(details["language"])

                st.markdown("**Algorithm Used:**")
                st.code(details["algorithm"])

            with col2:
                st.markdown("**Modules Used:**")
                st.code(", ".join(details["modules"]))

            st.markdown("**Code Implementation:**")
            st.code(details["code"], language="python")

            st.markdown("---")

else:
    st.info("👆 Enter text and click Analyze to see Agentic AI in action.")