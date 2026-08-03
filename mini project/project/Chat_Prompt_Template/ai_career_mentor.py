from  langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate 
from langchain_core.output_parsers import StrOutputParser

llm=ChatOllama(model="qwen2.5-coder:7b")

template=ChatPromptTemplate.from_messages(
    [
        ("system","You are a senior Carrer Advisor for {status}"),
        ("human","""
        Name:{Name}
        Education:{Education}
        skill:{skill}
        Target Job:{job}
        country:{country}
        Expected Slary:{salary}
        

        Genereate a detailed carrer report with the following sections:
        1.carrer Summary
        2.strengths
        3.Missing skills
        4.Technologies to learn
        5.certification
        6.Recommended Project
        7.Top 5 Interview question
        8.Salary Analysis
        9.30-Day Learning Roadmap
        10.Final Carrer Advice
        """)

    ]
    )

parser=StrOutputParser()

chain=template|llm|parser

name=input("Enter Name:")
education=input("Enter the education qualification:")
status =input("Enter the Current Status(student/working/fresher):")
experienced =input("Enter number of year experience:")
skills =input("Enter your key skills:")
job =input("Prefered Job:")
country =input("Country you are targetting:")
salary=input("Expected Salary:")

result=chain.invoke({
    "status":status,
    "Name":name,
    "Education":education,
    "skill":skills,
    "job":job,
    "country":country,
    "salary":salary
})

print("\n AI Carrer REport")
print("="*60)
print(result.content)