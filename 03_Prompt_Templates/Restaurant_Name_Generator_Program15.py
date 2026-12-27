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
prompt_template=PromptTemplate.from_template(
    """ 
    Suggest 10 restaurant names.
    
    Cusine : {Cusine}
    Style:{Style}
    Location : {Location}
    
    Name :
      -easy to remember
      -Atractive
      -Suitable for the restaurant
      """
)
#Taking dynamic input from the user
cusine = input ("Enter the cusine:")
style = input ("Enter the style :")
location = input ("Enter the location:")

#Filling the placeholders using invoke()
result=prompt_template.invoke({
    "Cusine" : cusine,
    "Style" : style,
    "Location": location
})

##Sending  the prompt to the model
ai_message=llm.invoke(result)
print(ai_message.content[0]["text"])