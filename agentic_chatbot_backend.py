from langgraph.graph import StateGraph , START , END
from typing import TypedDict , Annotated
from langchain_core.messages import BaseMessage , HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langgraph.checkpoint.memory import MemorySaver

load_dotenv()
llm = ChatGoogleGenerativeAI()

from langgraph.graph.message import add_message

class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_message]


def chat_node(state : ChatState):
    message = state['messages']
    response = llm.invoke(message)
    return {'messages' : [response]}


checkpoint = MemorySaver()
graph = StateGraph(ChatState)

graph.add_node('chat_node' , chat_node)

graph.add_edge(START , 'chat_node')
graph.add_edge('chat_node' , END)

chatbot = graph.compile(checkpointer = checkpoint)
