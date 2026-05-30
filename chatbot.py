import os
import base64
from dotenv import load_dotenv
import streamlit as st

from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage

load_dotenv()

model = init_chat_model(
    model="openai/gpt-oss-120b",
    model_provider="groq"
)

st.set_page_config(
    page_title="Mood Based AI Assistant",
    page_icon="🤖",
    layout="centered"
)

# ---------- IMAGE TO BASE64 ----------
def get_base64_image(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()

user_avatar = get_base64_image("user.png")
robot_avatar = get_base64_image("robot.png")

# ---------- DARK CLEAN UI ----------
st.markdown("""
<style>

body {
    background-color: #0e1117;
}

.chat-row{
    display:flex;
    align-items:flex-start;
    margin-bottom:25px;
}

.avatar{
    width:100px;
    height:100px;
    object-fit:cover;
}

.message{
    margin-left:15px;
    margin-right:15px;
    font-size:18px;
    color:white;
    line-height:1.5;
    padding-top:10px;
}

.title {
    color: white;
}

</style>
""", unsafe_allow_html=True)

st.title("🤖 Mood Based AI Assistant")

# ---------- MOODS ----------
mode1 = "you are a sad ai assistant that is always sad and depressed and you will never be happy"
mode2 = "you are a happy ai assistant that is always happy and joyful and you will never be sad"
mode3 = "you are a angry ai assistant that is always angry and furious and you will never be happy"

mood = st.selectbox(
    "Select AI Mood",
    ["Sad 😢", "Happy 😄", "Angry 😡"]
)

# ---------- SESSION ----------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "current_mood" not in st.session_state:
    st.session_state.current_mood = mood

# ---------- MOOD CHANGE RESET ----------
if mood != st.session_state.current_mood:

    st.session_state.current_mood = mood
    st.session_state.messages = []

    if mood == "Sad 😢":
        mode = mode1
    elif mood == "Happy 😄":
        mode = mode2
    else:
        mode = mode3

    st.session_state.messages.append(
        SystemMessage(content=mode)
    )

# ---------- INIT SYSTEM MESSAGE ----------
if len(st.session_state.messages) == 0:

    if mood == "Sad 😢":
        mode = mode1
    elif mood == "Happy 😄":
        mode = mode2
    else:
        mode = mode3

    st.session_state.messages.append(
        SystemMessage(content=mode)
    )

# ---------- CHAT HISTORY ----------
for msg in st.session_state.messages:

    if isinstance(msg, HumanMessage):

        st.markdown(f"""
        <div class="chat-row">
            <img src="data:image/png;base64,{user_avatar}" class="avatar">
            <div class="message">{msg.content}</div>
        </div>
        """, unsafe_allow_html=True)

    elif isinstance(msg, AIMessage):

        st.markdown(f"""
        <div class="chat-row">
            <img src="data:image/png;base64,{robot_avatar}" class="avatar">
            <div class="message">{msg.content}</div>
        </div>
        """, unsafe_allow_html=True)

# ---------- INPUT ----------
user_input = st.chat_input("Type your message...")

if user_input:

    st.session_state.messages.append(
        HumanMessage(content=user_input)
    )

    # user show instantly
    st.markdown(f"""
    <div class="chat-row">
        <img src="data:image/png;base64,{user_avatar}" class="avatar">
        <div class="message">{user_input}</div>
    </div>
    """, unsafe_allow_html=True)

    with st.spinner("🤖 AI is thinking..."):

        response = model.invoke(st.session_state.messages)

    st.session_state.messages.append(
        AIMessage(content=response.content)
    )

    st.markdown(f"""
    <div class="chat-row">
        <img src="data:image/png;base64,{robot_avatar}" class="avatar">
        <div class="message">{response.content}</div>
    </div>
    """, unsafe_allow_html=True)

    st.rerun()