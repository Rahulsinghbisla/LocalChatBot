from state import llm_cls
from prompt import CHAT_NODE_PROMPT
from langchain_core.messages import SystemMessage, HumanMessage,AIMessage
from model import llm

def chat_node(state:llm_cls):
    querry = [SystemMessage(content=CHAT_NODE_PROMPT)] + state["messages"]
    res=llm.invoke(querry)

    return {"messages":[AIMessage(content=res.content)]}
