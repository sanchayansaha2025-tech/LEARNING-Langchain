'''
Default values for dynamic prompts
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
prompt_template=PromptTemplate.from_template("Explain {Topic} in {Style} style")

#Taking dynamic input from the user
topic = input ("Enter the topic :") or "Python" # Default :Python
style = input ("Enter the style:") or "Begginer" # Default :Begginner

#Filling the placeholders using invoke()
result = prompt_template.invoke({
    "Topic":topic ,
    "Style" : style

})

##Sending  the prompt to the model
ai_message=llm.invoke(result)
print(ai_message.content[0]["text"])