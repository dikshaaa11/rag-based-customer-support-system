from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

vectorstore = Chroma(
    persist_directory="chroma_db",
    embedding_function=embeddings
) #this loads the existing db

retriever = vectorstore.as_retriever(
    search_kwargs={
        "k": 3
    }
) #loads top 3 relavant chunks

