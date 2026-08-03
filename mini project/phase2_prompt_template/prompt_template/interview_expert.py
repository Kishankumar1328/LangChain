from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate

llm=ChatOllama(model="llama3.2:3b")
skill=input("Enter the skill:")
template=PromptTemplate.from_template("""
        You are a interview expect
        candidate skill:{skill}
        Ask 5 Interview questions based on the skill
         
        """)

chain=template|llm

response=chain.invoke({
    "skill":skill
})
print(response.content)