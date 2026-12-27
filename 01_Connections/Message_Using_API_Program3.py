'''
TO UNDERSTAND HOW LANGCHAIN UNDERSTAND 3 TYPES OF MESSAGE
USING API                
                '''

import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage , HumanMessage

load_dotenv()

api_key= os.getenv("GOOGLE_API_KEY")
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", google_api_key=api_key)

system_message=SystemMessage(content = "You are a experienced python Teacher")
human_message=HumanMessage(content="Explain about Python in one line")

ai_msg=llm.invoke([system_message,human_message])
#print(type(ai_msg))

print(ai_msg)
print(ai_msg.content)
print(ai_msg.content[0]["text"])