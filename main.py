import streamlit as st
import json
from langchain.docstore.document import Document as LCDocument
from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings
import os
from dotenv import load_dotenv

if "signup" not in st.session_state:
    st.session_state.signup = False
if "name" not in st.session_state:
    st.session_state.name = None
if "histories" not in st.session_state:
    st.session_state.histories = []
if "keyword" not in st.session_state:
    st.session_state.keyword = True

def get_api_key():
    load_dotenv()
    api_key = os.getenv("API_KEY")
    return api_key

if "vectordb" not in st.session_state:
    persist_path = "./database"

    if os.path.exists(persist_path):
        vectordb = Chroma(
            persist_directory=persist_path,
            embedding_function=GoogleGenerativeAIEmbeddings(
                model="models/embedding-001",
                task_type="SEMANTIC_SIMILARITY",
                google_api_key=get_api_key()
            )
        )
    else:
        with open("onet_alternate_titles.json", "r", encoding="utf-8") as f:
            data = json.load(f)

        lc_docs = [
            LCDocument(
                page_content=f"{job_title}: " + ", ".join(alt_titles),
                metadata={"job_title": job_title}
            )
            for job_title, alt_titles in data.items()
        ]

        embedding_model = GoogleGenerativeAIEmbeddings(
            model="models/embedding-001",
            task_type="SEMANTIC_SIMILARITY",
            google_api_key=get_api_key()
        )

        vectordb = Chroma.from_documents(
            documents=lc_docs,
            embedding=embedding_model,
            persist_directory=persist_path
        )

    st.session_state.vectordb = vectordb

col1, col2, col3 = st.columns([6, 2, 2])

with col3:
    col_btn1, col_btn2 = st.columns([1, 1])
    with col_btn1:
        st.page_link("pages/signup.py")
    with col_btn2:
        st.page_link("pages/login.py")

st.markdown("""
### Welcome to **SkillPath**

SkillPath is a platform designed to help students uncover their professional direction by reflecting on the skills they already have.  
If you're studying in a technical or analytical field and feel unsure how your knowledge translates into real-world careers, you're not alone.

We analyze your current skill set, match it to relevant professions, and show you exactly what additional skills or experience you need to grow.  
Whether you're exploring career options or looking to regain motivation in your studies, SkillPath gives you personalized insights to guide your next steps — turning uncertainty into a clear path forward.
""")

st.markdown("###")

st.page_link("pages/cv.py", label="Start to CV", icon="🔥")
