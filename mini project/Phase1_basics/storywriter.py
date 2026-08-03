from langchain_ollama import ChatOllama

llm=ChatOllama(model='llama3.2:3b')

response=llm.invoke(
    "write me a science fiction story about saturn moons"
)
print(response.content)