import streamlit as st

import google.generativeai as genai
from main import get_api_key

if "key" not in st.session_state:
    st.session_state.key = True
if "number" not in st.session_state:
    st.session_state.number = 0

st.header("CV Builder - Your Results")

system_prompt = (
    "You are a helpful assistant that provides job title suggestions based on skills and experience. "
    "Your task is to suggest job titles that match the user's skills and retrieved information."
    "You are allowed to suggest more than one job title."
)

if "skills" not in st.session_state or not st.session_state.skills:
    st.warning("No skills added yet. Please go back to the CV Builder page to add skills.")
    st.page_link("pages/cv.py", label="Go to CV Builder", icon="🔙")
elif st.session_state.key:
    st.markdown("### Your Skills")
    st.table(st.session_state.skills)
    st.markdown("### Summary")
    query = " ".join([f"{skill['Skill']} ({skill['Experience']})" for skill in st.session_state.skills])
    results = st.session_state.vectordb.similarity_search(query, k=5)
    genai.configure(api_key=get_api_key())
    model = genai.GenerativeModel("models/gemini-1.5-flash")
    seen = []
    if results:
        with st.spinner("🤖 Assistant is fitting a profession for you!"):
            st.markdown("#### Similar Job Titles")
            for result in results:
                if result.metadata.get("job_title") in seen:
                    continue
                seen.append(result.metadata.get("job_title"))

            combined_prompt = (
                f"{system_prompt}\n\n"
                f"Use the following context to answer:\n\n{seen}\n\nUser's question: What job titles are similar to the skills I have? Skills: {st.session_state.skills}\n\n"
            )

            messages = [{"role": "user", "parts": [combined_prompt]}]

            response = model.generate_content(messages)

            st.markdown(response.text)

            if not st.session_state.number:
                st.write("You can take some courses to improve your skills in these areas. I can suggest you some:")
                st.markdown("**1. Agentic AI and AI Agents for Leaders Specialization from**")
                st.markdown("This specialization will help you to understand how to use AI agents effectively in your work and leadership roles from VANDERBILT UNIVERSITY. It covers the basics of AI agents, their applications, and how to lead teams that utilize AI agents.")
                st.markdown('<a href="https://www.coursera.org/specializations/ai-agents-for-leaders" target="_blank">Link to a course</a>', unsafe_allow_html=True)
                st.markdown("**Also, I can suggest you a project:**")
                st.markdown("The course teaches you how to build an LLM-based agent from scratch using Python and then rebuild it using LangGraph from DeepLearning.AI, gaining insight into its components for creating flow-based applications. You’ll learn about agentic search, which provides multiple structured answers to enhance an agent’s knowledge beyond traditional search engines. The course also covers implementing persistence to manage agent states across conversations and threads, incorporating human-in-the-loop for better control, and developing an essay-writing agent that mimics a researcher’s workflow. Overall, it guides you to build more controllable and advanced agents using LangGraph.")
                st.markdown('<a href="https://www.coursera.org/projects/ai-agents-in-langgraph" target="_blank">Link to a project</a>', unsafe_allow_html=True)
                st.session_state.number = 1
        
        if st.session_state.keyword and st.button("Save"):
            st.session_state.histories.append(response.text)
            st.session_state.keyword = False
        elif not st.session_state.keyword:
            st.warning("It is already saved!")

    else:
        st.info("No similar job titles found.")

    if st.button("Recreate CV"):
        st.session_state.key = False
        del st.session_state.skills
        st.rerun()
