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
    """Create a simple travel planner {Place}
     Duration : {Days} days
     budget : {Budget}
       
    Include:
    -Place to visit
    -suggested daily plan
    -food suggestion
    -simple travel tips 
    """
)
#Taking dynamic input from the user
place=input ("Enter the place:")
days = input ("Enter the number of days:")
budget = input("Enter the budget:")

#Filling the placeholders using invoke()
result = prompt_template.invoke({
"Place":place,
"Days":days,
"Budget":budget})

##Sending  the prompt to the model
ai_message=llm.invoke(result)
print(ai_message.content[0]["text"])