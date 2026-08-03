from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser 

llm=ChatOllama(model="llama3.2:3b")

template=ChatPromptTemplate.from_messages(
    [
        ("system","You are an experienced technical interviwer working at Google."),
        ("human","ask one {difficulty} interview question on {skill}.")
    ]
)

parser=StrOutputParser()

chain=template|llm|parser

difficulty=input("enter difficulty level:")
skill=input("enter skill:")
result=chain.invoke({
    "difficulty":difficulty,
    "skill":skill
})

print("\n Interview Question")
print(result)