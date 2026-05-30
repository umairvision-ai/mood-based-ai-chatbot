import os
from dotenv import load_dotenv
load_dotenv()  
from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage


model = init_chat_model(model="openai/gpt-oss-120b", model_provider="groq")

messages = [
    SystemMessage(content="You are a helpful assistant.")]

while True:
    user_input = input("User: ")
    if user_input.lower() == "exit":
        break
    messages.append(HumanMessage(content=user_input))
    response = model.invoke(messages)
    print(f"Assistant: {response.content}")
    messages.append(AIMessage(content=response.content))