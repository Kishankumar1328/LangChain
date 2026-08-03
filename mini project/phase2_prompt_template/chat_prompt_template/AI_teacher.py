from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

llm = ChatOllama(model="llama3.2:3b")

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are an AI teacher."),
        ("human", "{question}")
    ]
)

parser = StrOutputParser()

chain = prompt | llm | parser

question = input("Enter your question: ")

response = chain.invoke({
    "question": question
})

print(response)