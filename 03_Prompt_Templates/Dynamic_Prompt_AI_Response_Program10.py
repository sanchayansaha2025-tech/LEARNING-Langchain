'''
 Dynamic Prompt with an AI Response
'''

import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage , HumanMessage ,AIMessage
from langchain_core.prompts import PromptTemplate

load_dotenv()

api_key= os.getenv("GOOGLE_API_KEY")
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", google_api_key=api_key)

#Creating PromptTemplate Object
prompt_template=PromptTemplate.from_template('Explain {Topic} in simple english')

# Taking  input and fill the placeholder
topic =input('Enter The Topic :')
result=prompt_template.invoke({"Topic":topic})

#Sending  the prompt to the model
ai_message=llm.invoke(result)
print(ai_message.content[0]["text"])