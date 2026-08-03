from langchain_ollama import ChatOllama 

llm=ChatOllama(model="llama3.2:3b")

response=llm.invoke(
    "translate 'Welcome to to langchain & langgraph tutorial' to Tamil."
)
print(response.content)