# app.py
import streamlit as st
from agent_utils import get_search_results

st.set_page_config(
    page_title="Ask GenAI Search Agent",
    page_icon="🔍",
    layout="wide",
)

st.markdown(
    """
    <style>
        :root {
            color-scheme: dark;
        }

        #MainMenu, footer, header { visibility: hidden; }

        .stApp,
        [data-testid="stAppViewContainer"] {
            background: #0b0f14;
            color: #e7edf5;
        }

        .block-container {
            max-width: 720px;
            padding-top: 112px;
            padding-left: 24px;
            padding-right: 24px;
        }

        h1 {
            color: #f1f5fb;
            font-family: Arial, "Segoe UI", sans-serif;
            font-size: 38px !important;
            font-weight: 700;
            letter-spacing: -0.7px;
            text-align: center;
            margin: 0 0 18px 0 !important;
        }

        [data-testid="stTextInput"] {
            max-width: 380px;
            margin: 0 auto;
        }

        [data-testid="stTextInput"] label {
            color: #a7b3c5;
            font-family: Arial, "Segoe UI", sans-serif;
            font-size: 12px;
            font-weight: 400;
            margin-bottom: 3px;
        }

        [data-testid="stTextInput"] input {
            height: 40px;
            border: 1px solid #293447;
            border-radius: 11px;
            background: #151d28;
            color: #e7edf5;
            font-size: 13px;
            padding: 0 12px;
            box-shadow: 0 2px 12px rgba(0, 0, 0, 0.18);
        }

        [data-testid="stTextInput"] input::placeholder {
            color: #7d8ba0;
        }

        [data-testid="stTextInput"] input:focus {
            border-color: #6385ff;
            box-shadow: 0 0 0 1px #6385ff;
        }

        [data-testid="stButton"] {
            max-width: 380px;
            margin: 8px auto 0 auto;
        }

        [data-testid="stButton"] button {
            height: 38px;
            min-width: 64px;
            border: 1px solid #5275f5;
            border-radius: 8px;
            background: #5275f5;
            color: #ffffff;
            font-family: Arial, "Segoe UI", sans-serif;
            font-size: 13px;
            box-shadow: none;
        }

        [data-testid="stButton"] button:hover,
        [data-testid="stButton"] button:focus {
            border: 1px solid #7893ff;
            background: #3e61e0;
            color: #ffffff;
        }

        [data-testid="stMarkdownContainer"],
        [data-testid="stAlert"] {
            color: #d7e0ed;
        }

        [data-testid="stAlert"] {
            max-width: 380px;
            margin: 12px auto 0 auto;
            background: #151d28;
            border-color: #293447;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown("<h1>🔍 Ask GenAI Search Agent</h1>", unsafe_allow_html=True)

query = st.text_input(
    "Enter your query:",
    placeholder="e.g. What are the latest trends in Generative AI?",
)

if st.button("Search"):
    if not query.strip():
        st.warning("Please enter a query before searching.")
    else:
        try:
            with st.spinner("Searching..."):
                response = get_search_results(query)
            st.success("Here's what I found:")
            st.write(response)
        except Exception as exc:
            st.error(str(exc))
