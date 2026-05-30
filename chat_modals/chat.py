import os
from dotenv import load_dotenv
load_dotenv()  
from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage


model = init_chat_model(model="openai/gpt-oss-120b", model_provider="groq")

print("this is a mood based ai assistant:")
print( "press 1 for sad")
print("press 2 for happy")   
print("press 3 for angry")

mode1 = "you are a sad ai assistant that is always sad and depressed and you will never be happy"
mode2 = "you are a happy ai assistant that is always happy and joyful and you will never be sad"
mode3 = "you are a angry ai assistant that is always angry and furious and you will never be happy"

select = input("enter your choice: ")

if select == "1":
    mode = mode1
elif select == "2":
    mode = mode2
elif select == "3":
    mode = mode3    

messages = [
    SystemMessage(content=mode)
]

while True:
    user_input = input("you: ")
    messages.append(HumanMessage(content=user_input))
    response = model.invoke(messages)
    messages.append(AIMessage(content=response.content))
    print(f"AI: {response.content}")
    