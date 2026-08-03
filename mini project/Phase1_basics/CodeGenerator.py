from langchain_ollama import ChatOllama

llm=ChatOllama(model='llama3.2:3b')

response=llm.invoke(
    'Write A code for finding sum of first n natural'
)
print(response.content)