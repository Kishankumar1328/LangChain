from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate


age=int(input("Enter the age:"))
symptoms=input("Enter the symptoms:")
llm=ChatOllama(model="llama3.2:3b")
template=PromptTemplate.from_template("""
 patient age{age}
 list out the symptoms {symptoms}
 Give possible causes.
 """
 )

chain=template|llm
response=chain.invoke(
    {
        "age":age,
        "symptoms":symptoms

    }
)
print(response.content)