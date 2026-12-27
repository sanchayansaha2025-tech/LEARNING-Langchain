'''
Multiple Dynamic Inputs
'''

import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage , HumanMessage ,AIMessage
from langchain_core.prompts import PromptTemplate

load_dotenv()

api_key= os.getenv("GOOGLE_API_KEY")
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", google_api_key=api_key)

#Taking dynamic input from the user
topic = input("Enter topic :")
style = input ("Enter the Level:")

'''
# Method 1: String concatenation
prompt = "Explain" + topic + "in" + style +"style"
                 '''

# Method 2: F-string
prompt = f"Explain {topic} in {style} style"

##Sending  the prompt to the model
ai_message=llm.invoke(prompt)
print (ai_message.content[0]["text"])