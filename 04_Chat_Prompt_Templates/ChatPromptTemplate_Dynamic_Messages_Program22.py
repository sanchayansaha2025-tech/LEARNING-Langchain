'''
Dynamic messages with ChatPromptTemplate
'''

import os         # to read the API key from environment variables
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage , HumanMessage ,AIMessage
from langchain_core.prompts import PromptTemplate , ChatPromptTemplate

load_dotenv()         # Load environment variables from the .env file

# 1. Create the chat model
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=os.getenv("GOOGLE_API_KEY"))   

# Create a chat Prompt  template with two dynamic placeholders : {subject} and {topic} are variables
template=ChatPromptTemplate.from_messages([
    ('system','You are a helpful {Subject} teacher , explain everything in simple english'
                "Explain everything in simple English."),
    ('human','Explain {Topic}  with an example '),
])

# Taking values from the user
topic = input ("Enter the Topic:")
subject = input ("Enter the Subject:")

print(type(template))

# Fill the placeholders using a dictionary (this does NOT call the LLM)
result = template.invoke({
    "Topic":topic,
    "Subject":subject
    }
)

# 5. Show the generated messages
for message in result.messages: 
       print(type(message).__name__, ":", message.content)

# Send the formatted conversation to the model (ChatPromptValue is a child class of PromptValue)
ai_message = llm.invoke(result)
print (ai_message.content[0]["text"])