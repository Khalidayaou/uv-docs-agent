import asyncio

import streamlit as st

import ingest
import logs
import search_agent

REPO_OWNER = "astral-sh"
REPO_NAME = "uv"

st.set_page_config(page_title="uv Docs Agent", page_icon="📦")
st.title("uv Docs Agent")
st.caption("Ask a question about uv in English. Each question is answered on its own.")


@st.cache_resource(show_spinner="Reading the uv documentation...")
def load_index():
    return ingest.index_data(REPO_OWNER, REPO_NAME)


index = load_index()

if "messages" not in st.session_state:
    st.session_state.messages = []

examples = [
    "How do I add a development dependency?",
    "How do I pin a Python version?",
    "How do I run a script?",
]
clicked = None
if not st.session_state.messages:
    for example in examples:
        if st.button(example):
            clicked = example

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Ask about uv") or clicked

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            with st.spinner("Searching the docs..."):
                agent = search_agent.init_agent(index, REPO_OWNER, REPO_NAME)
                result = asyncio.run(agent.run(prompt))
        except Exception as e:
            if "429" in str(e):
                st.error("The free usage limit is reached. Try again later.")
            else:
                st.error("The answer could not be generated. Try asking again.")
            print(e)
        else:
            st.markdown(result.output)
            st.session_state.messages.append(
                {"role": "assistant", "content": result.output}
            )
            logs.record_interaction(prompt, result.output, result.new_messages())
