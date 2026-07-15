from graph import chatbot
from langchain_core.messages import HumanMessage

while True:
    querry = input("Enter your Querry : ")
    result = chatbot.invoke({"messages":[HumanMessage(content=querry)]})
    print("Response is : ",result["messages"][-1].content)