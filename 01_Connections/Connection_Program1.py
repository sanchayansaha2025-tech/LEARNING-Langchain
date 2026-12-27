'''
PROGRAM 1 ---
AI BASED CHATBOT THAT ACCEPTS QUESTION FROM USER PROCESSES THEM THROUGH AI MODEL
& DISPLAYS GENERATED RESPONSE

                                 '''

import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

api_key= os.getenv("GOOGLE_API_KEY")
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", google_api_key=api_key)

question=input('Enter the question :')
response=llm.invoke(question)
print(response.content[0]['text'])