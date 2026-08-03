from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama

llm = ChatOllama(model="llama3.2:3b")


response=llm.invoke("What is langchain & Langgraph?")

print(response.content)
