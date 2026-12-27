'''
Default values with partial_variables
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
prompt_template=PromptTemplate.from_template("Explain {Topic} in {Style} style",
    #Partial Variables
    partial_variables={
    "Topic":"Python" ,
    "Style": "Beginner"
}
)



#Taking dynamic input from the user
#topic = input ("Enter the topic :")  # Default :Python
#style = input ("Enter the style:")  # Default :Begginner

#Filling the placeholders using invoke()
result = prompt_template.invoke({})
'''result = prompt_template.invoke({
    "Topic":topic ,
    "Style" : style

}) '''

##Sending  the prompt to the model
ai_message=llm.invoke(result)
print(ai_message.content[0]["text"])

#NOTE
''' Alternative: let the user override the default values.
 The active code above sets both values in partial_variables,# so invoke({}) works without asking for input.

 To try interactive input instead, remove the partial_variables
 argument from the template and uncomment the lines below.

 topic = input("Enter topic (default: Python): ").strip() or "Python"
 style = input("Enter style (default: Beginner): ").strip() or "Beginner"

 Replace result = prompt_template.invoke({}) with:
 result = prompt_template.invoke({
     "Topic": topic,
     "Style": style
 }) '''