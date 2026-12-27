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

#Creating PromtTemplate Object
prompt_template = PromptTemplate.from_template (
    """ 
Generate {Count} interview questions on {Technology} for a {Level} candidate.

For every question:
    -Give the question
    -Give a Simple answer
"""
)
#Taking dynamic input from the user
technology = input ("Enter the technology:")
level = input ("Enter the Level:")
count = input ("How many Questions?")

#Filling the placeholders using invoke()
result = prompt_template.invoke({
    "Technology":technology,
    "Level":level,
    "Count":count

})

##Sending  the prompt to the model
ai_message = llm.invoke(result)
print (ai_message.content[0]["text"])