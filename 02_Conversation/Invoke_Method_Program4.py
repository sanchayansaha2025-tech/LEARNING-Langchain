'''
Sending messages to an LLM in two different ways using invoke().
'''

import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import  HumanMessage

load_dotenv()

api_key= os.getenv("GOOGLE_API_KEY")
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", google_api_key=api_key)

human_message=HumanMessage(content="Hello LLM , I am Sanchayan")
ai_msg=llm.invoke([human_message])
print(ai_msg.content[0]["text"])

ai_message=llm.invoke("Who am i?")
print(ai_message.content[0]["text"])
