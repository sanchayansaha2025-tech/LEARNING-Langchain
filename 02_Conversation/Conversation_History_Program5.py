'''
Maintaining conversation history by manually passing previous messages..
'''

import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import  HumanMessage

load_dotenv()

api_key= os.getenv("GOOGLE_API_KEY")
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", google_api_key=api_key)

human_message1=HumanMessage(content="Hello LLM , I am Sanchayan ")
ai_msg=llm.invoke([human_message1])
print (ai_msg.content[0]["text"])

human_message2=HumanMessage("Who am I? Just Tell my name in one word")
ai_message=llm.invoke([human_message1,ai_msg,human_message2])
print(ai_message.content[0]["text"])