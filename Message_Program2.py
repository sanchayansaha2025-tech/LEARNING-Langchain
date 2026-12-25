'''
TO UNDERSTAND HOW LANGCHAIN UNDERSTAND 3 TYPES OF MESSAGE
                
                '''
import os
from langchain_core.messages import SystemMessage , HumanMessage , AIMessage

system_message=SystemMessage(content="You are a experienced Python Teacher")
human_message=HumanMessage(content="What is Python?")
ai_message=AIMessage(content="Python is a wonderful programming language")
print(system_message)
print(system_message.content)
print(human_message)
print(human_message.content)
print(ai_message)
print(ai_message.content)