from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parser import StrOutputParser 

llm=ChatOllama(model="llama3.2:3b")
template=PromptTemplate.from_template("""
        you are a Ai interviewer ask me job related questions
        


""")