'''
Multiline PromptTemplate
'''

import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage , HumanMessage ,AIMessage
from langchain_core.prompts import PromptTemplate

load_dotenv()

api_key= os.getenv("GOOGLE_API_KEY")
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", google_api_key=api_key)

#Creating  MultiLine PromtTemplate Object
prompt_template=PromptTemplate.from_template(
    """ Teach me {Topic}
Student Level :{Level}
Language : {Language}
Explanation Style : {Style}
                
Requirements:
1. Explain in easy language
2.Give 5 important points
3.Give 2 real life examples
4.Mention one common mistake
5.End with one line conclusion
    """
)

#Taking dynamic input from the user
topic = input ("Enter the topic:")
level= input(" Enter your Level:")
language = input ("Enter Language:")
style = input("Enter Explanation Style:")

#Filling the placeholders using invoke()
result=prompt_template.invoke({
    "Topic":topic,
    "Level":level,
    "Language":language,
    "Style":style
    }
)

##Sending  the prompt to the model
ai_message=llm.invoke(result)
print(ai_message.content[0]["text"])