'''
Chat model integration with direct messages
'''

import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage , HumanMessage ,AIMessage
from langchain_core.prompts import PromptTemplate

load_dotenv()         # Load environment variables from the .env file

api_key= os.getenv("GOOGLE_API_KEY")
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", google_api_key=api_key)          

# Create a list of messages with different roles
messages = [
    SystemMessage("You are a helpful Python Teacher"),
    HumanMessage("Explain loops")
]

# Send both messages to the chat model
ai_message=llm.invoke(messages)
print (ai_message.content[0]["text"])