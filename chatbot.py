from dotenv import load_dotenv
import streamlit as st
from langchain_groq import ChatGroq

#loading the env variables
load_dotenv()

#streamlit page UI setup
st.set_page_config(
    page_title = "Chatbot",
    page_icon = "🤖",
    layout = "centered",
)
st.title("💬GenAI chatbot")

#initiate chat history
   #chat_history = []  # -->  entire code rerun and resets it
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

#show chat history
for message in st.session_state.chat_history:   #st.session_state.chat_history ensure previous chat doesnt disappear
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

#llm initiate
llm = ChatGroq(
    model = "llama-3.1-8b-instant",
    temperature = 0.0,
)

#input box
user_prompt = st.chat_input("Ask Chatbot ....")

if user_prompt:
    st.chat_message('user').markdown(user_prompt)  #markdownn convert text into simple and readable way
    st.session_state.chat_history.append({"role": "user", "content": user_prompt})

    response = llm.invoke(   #invoke expects a single  list i.e * is used if not used it will confuse the AI bot
        input = [{"role": "system", "content": "you are helpful"}, *st.session_state.chat_history]
    )
    assistant_response = response.content
    st.session_state.chat_history.append({"role": "assistant", "content": assistant_response})

    with st.chat_message("assistant"):
        st.markdown(assistant_response)