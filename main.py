from src.rag_pipeline import rag_chain

question = input("input your question?")
# Run this loop as many times as you want
response = rag_chain.invoke({"input":question})

print(response["answer"])