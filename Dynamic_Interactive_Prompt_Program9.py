'''
 Dynamic Prompt Using PromptTemplate.invoke()
'''

import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage , HumanMessage ,AIMessage
from langchain_core.prompts import PromptTemplate

load_dotenv()

api_key= os.getenv("GOOGLE_API_KEY")
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", google_api_key=api_key)

#Create PromptTemplate Object
prompt_template = PromptTemplate.from_template('Explain {Topic} in simple english')

print(type (prompt_template))
print(prompt_template)
print(prompt_template.input_variables)
print(prompt_template.template)

print ("------------------------")

#Taking input and fill the placeholder
Topic = input('Enter Topic:')
result = prompt_template.invoke({"Topic":Topic})

print(result)
print(result.text)
print(result.to_string())