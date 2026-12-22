from agentic_chatbot_backend import chatbot
from langchain_core.messages import BaseMessage , HumanMessage

import streamlit as st

thread_id = '1'
config = {'configurable' : {'thread_id' : thread_id}}
response = chatbot.invoke({'messages' : [HumanMessage(content = "Why is Django so popular?")]} , config = config)

st.title('Agentic Chatbot')
