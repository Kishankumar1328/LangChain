from langchain_ollama import ChatOllama


llm=ChatOllama(model="llama3.2:3b")
topic=input("Enter the topic:")

prompt=f"""
        Explain {topic} in simple words
        Also provide
        1.Definition
        2.Important Points
        3.RealTime Example
        4.Five Interview qns with clear answer
        5.Short quiz with answer
        """
response=llm.invoke(prompt)
print(response.content)