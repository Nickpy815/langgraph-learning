from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import (
    HumanMessage, AIMessage, SystemMessage, ToolMessage
)
from langchain_core.tools import tool

model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)

# Your code below