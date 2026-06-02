from pymongo import MongoClient
from langchain_mongodb import MongoDBAtlasVectorSearch
from dotenv import load_dotenv
from src.Dataloader import download_embeddings
from langchain_classic.chains.retrieval import create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from src.prompt import prompt
from langchain_openai import ChatOpenAI
load_dotenv()
import os
mongo_uri = os.getenv("MONGO_DB_URI")

llm = ChatOpenAI(model="gpt-4o")

# 1. This step only READS your existing index setup. It does not upload data.
vector_store = MongoDBAtlasVectorSearch.from_connection_string(
    connection_string=mongo_uri,
    namespace="langchain_db.test",
    embedding=download_embeddings(),
    index_name="vector_index"
)


# 2. This step only QUERIES your database to look for matches.
retriever = vector_store.as_retriever(search_kwargs={"k": 3})

question_answer_chain = create_stuff_documents_chain(llm, prompt)

rag_chain = create_retrieval_chain(retriever, question_answer_chain)



