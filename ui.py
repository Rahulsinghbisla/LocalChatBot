import streamlit as st
from langchain_core.messages import HumanMessage, AIMessage
from graph import chatbot  

st.set_page_config(page_title="Chatbot", page_icon="🤖")
st.title("🤖 Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []  


for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])


query = st.chat_input("Enter your querry...")

if query:
    st.session_state.messages.append({"role": "user", "content": query})
    with st.chat_message("user"):
        st.markdown(query)

    with st.chat_message("assistant"):
        placeholder = st.empty()
        full_response = ""

        for chunk, metadata in chatbot.stream(
            {"messages": [HumanMessage(content=query)]},
            stream_mode="messages",
        ):

            if isinstance(chunk, AIMessage) and chunk.content:
                full_response += chunk.content
                placeholder.markdown(full_response + "▌")

        placeholder.markdown(full_response)

   
    st.session_state.messages.append({"role": "assistant", "content": full_response})