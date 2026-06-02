from pymongo import MongoClient
from langchain_mongodb import MongoDBAtlasVectorSearch
from src.Dataloader import download_embeddings, load_pdf_files,text_split
from dotenv import load_dotenv
import os
load_dotenv()

mongo_uri = os.getenv("MONGO_DB_URI")

client = MongoClient(mongo_uri)


documents = load_pdf_files("../data")
chunks = text_split(documents)

# Instantiate the vector store using your MongoDB connection string
vector_store = MongoDBAtlasVectorSearch.from_connection_string(
  connection_string = mongo_uri,
  namespace = "langchain_db.test",
  embedding = download_embeddings() ,
  index_name = "vector_index"
)

collection = client["langchain_db"]["test"]
collection.delete_many({})

# Add documents to the vector store
vector_store.add_documents(documents=chunks)

# Use helper method to create the vector search index
vector_store.create_vector_search_index(
   dimensions = 3072, # The number of vector dimensions to  index
   filters = [ "page_label" ]
)
