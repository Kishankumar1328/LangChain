from langchain_ollama import ChatOllama
llm=ChatOllama(model='llama3.2:3b')

response=llm.invoke(
    "solve: (13*29+(16+42))/4"
)
print(response.content)