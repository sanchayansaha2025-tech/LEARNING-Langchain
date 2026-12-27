'''
Building a Conversational Chatbot with LangChain using while loop, invoke(), and conversation history.
'''

import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage , HumanMessage ,AIMessage

load_dotenv()

api_key= os.getenv("GOOGLE_API_KEY")
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", google_api_key=api_key)

msgs=[]
system_message=SystemMessage(content ="You are a helpful assistant and answer in simple english ")
msgs.append(system_message)

while True:
    question=input('YOU:')
    if question.lower()=='exit':
        break

    msgs.append(HumanMessage(content=question))

    print('The number of messages sending:',len(msgs))
    ai_message=llm.invoke(msgs)
    msgs.append(ai_message)
    print(ai_message.content[0]['text'])
