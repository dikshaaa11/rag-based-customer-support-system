from langchain_community.document_loaders import TextLoader

from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_ollama import OllamaEmbeddings

from langchain_chroma import Chroma

import os

documents = []

folder = "knowledge_base"

for file in os.listdir(folder):

    if file.endswith(".txt"):

        loader = TextLoader(
            os.path.join(folder, file)
        )

        documents.extend(loader.load())


splitter = RecursiveCharacterTextSplitter(

    chunk_size=500,

    chunk_overlap=100

)

chunks = splitter.split_documents(documents)

embeddings = OllamaEmbeddings(

    model="nomic-embed-text"

)

vectorstore = Chroma.from_documents(

    documents=chunks,

    embedding=embeddings,

    persist_directory="chroma_db"

)