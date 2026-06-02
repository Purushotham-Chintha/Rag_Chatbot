from dotenv import load_dotenv
from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_voyageai import VoyageAIEmbeddings
from typing import List
from langchain_core.documents import Document
import os
import dotenv
load_dotenv()




# Extract text from PDF files
def load_pdf_files(data):
    loader = DirectoryLoader(
        data,
        glob="*.pdf",
        loader_cls=PyPDFLoader
    )

    documents = loader.load()
    return documents



# split documents into chunk
def text_split(minimal_docs):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
    )
    texts_chunk = text_splitter.split_documents(minimal_docs)
    return texts_chunk


# convert those chunks of text into vector or embeddings
def download_embeddings():

    model_name = "text-embedding-3-large"
    embeddings = OpenAIEmbeddings(
        model=model_name
    )
    return embeddings


if __name__ == "__main__":
    docs = load_pdf_files("../data")
    print(docs)

    # filter_docs = filter_to_minimal_docs(docs)
    # print(filter_docs)

    split_docs = text_split(docs)
    print(len(split_docs))

    embed = download_embeddings()
    print(len(embed.embed_query("hello")))