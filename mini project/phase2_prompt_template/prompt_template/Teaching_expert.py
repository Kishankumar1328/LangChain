from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate \

llm=ChatOllama(model="llama3.2:3b")

role=input("Enter the role:")
topic=input("Enter the topic:")
level=input("Enter the Level(Beginner-advanced):")

template=PromptTemplate.from_template("""
            You are a {role}
            Explain the {topic}
            for a {level} student.
            """)

chain=template|llm

response=chain.invoke({
    "role":role,
    "topic":topic,
    "level":level

})

print(response.content)

